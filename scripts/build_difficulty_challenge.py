"""Build one challenge tab with 5 side-by-side difficulty columns
(<2100, 2100-2299, 2300-2499, 2500-2699, 2700+) using official Codeforces
ratings. Problems already present in the 9 category tabs are reused first;
columns short of MIN_PER_COLUMN are filled from the cached CF problemset
snapshot (data/blind_challenge/codeforces_snapshot.json), preferring
well-solved problems not already anywhere in the sheet.

Additive-safe: does not touch the 9 category tabs or any other existing tab.

python scripts/build_difficulty_challenge.py prepare
python scripts/build_difficulty_challenge.py publish
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.organize_cp_sheet import CATEGORIES, SID, canonical
from scripts.publish_cp_sheet import get_session, read_sheet, source_cells, cell_value, cell_urls, api_cell

OUT = ROOT / "data/difficulty_challenge"
TITLE = "Thử thách - 5 mức độ khó"
BINS = [(0, 2100), (2100, 2300), (2300, 2500), (2500, 2700), (2700, 99999)]
LABELS = ["< 2100", "2100 - 2299", "2300 - 2499", "2500 - 2699", "2700+"]
MIN_PER_COLUMN = 15
BLOCK_HEADERS = ["Mã", "Đề bài", "Đã AC", "Thời gian (phút)", "Số lần nộp"]
COLS_PER_BLOCK = len(BLOCK_HEADERS)


def rating_bin(rating):
    for i, (lo, hi) in enumerate(BINS):
        if lo <= rating < hi:
            return i
    return None


def collect_existing(snapshot):
    """Problems already organized into the 9 category tabs, with official rating."""
    cells = source_cells(snapshot)
    found = {}
    for sheet in snapshot["sheets"]:
        title = sheet["properties"]["title"]
        if title not in CATEGORIES:
            continue
        row_count = sheet["properties"]["gridProperties"]["rowCount"]
        for row in range(2, row_count + 1):
            if cell_value(cells.get((title, row, 1), {})) != "Bài tập":
                continue
            link_cell = cells.get((title, row, 3), {})
            url = canonical(cell_value(link_cell)) or canonical(next(iter(cell_urls(link_cell)), ""))
            if not url:
                continue
            rating_raw = cell_value(cells.get((title, row, 6), {}))
            if rating_raw in ("", None):
                continue
            try:
                rating = float(rating_raw)
            except (TypeError, ValueError):
                continue
            name = cell_value(cells.get((title, row, 2), {})) or url
            found[url] = {"url": url, "name": name, "rating": rating, "source": f"{title}!{row}"}
    return found


def fill_gaps(by_bin, existing_urls):
    snapshot = json.loads((ROOT / "data/blind_challenge/codeforces_snapshot.json").read_text(encoding="utf-8"))
    if snapshot.get("status") != "OK":
        raise ValueError("Cached Codeforces snapshot missing a successful response")
    problems = snapshot["result"]["problems"]
    stats = snapshot["result"]["problemStatistics"]
    solved = {(s["contestId"], s["index"]): s.get("solvedCount", 0) for s in stats}
    candidates_by_bin = [[] for _ in BINS]
    for p in problems:
        rating = p.get("rating")
        if rating is None or "contestId" not in p:
            continue
        url = f"https://codeforces.com/problemset/problem/{p['contestId']}/{p['index']}"
        if url in existing_urls:
            continue
        idx = rating_bin(rating)
        if idx is None:
            continue
        candidates_by_bin[idx].append({
            "url": url, "name": p["name"], "rating": float(rating),
            "source": "Codeforces problemset (bổ sung)",
            "solved": solved.get((p["contestId"], p["index"]), 0),
        })
    added_report = {}
    for idx, label in enumerate(LABELS):
        need = MIN_PER_COLUMN - len(by_bin[idx])
        if need <= 0:
            continue
        pool = sorted(candidates_by_bin[idx], key=lambda c: -c["solved"])
        added = pool[:need]
        for a in added:
            a.pop("solved", None)
        by_bin[idx].extend(added)
        added_report[label] = {"needed": need, "added": len(added), "names": [a["name"] for a in added]}
    return added_report


def prepare(min_per_column=30, allow_update=True):
    global MIN_PER_COLUMN
    MIN_PER_COLUMN = min_per_column
    OUT.mkdir(parents=True, exist_ok=True)
    session = get_session()
    snapshot = read_sheet(session, SID)
    existing_tab = next((s for s in snapshot["sheets"] if s["properties"]["title"] == TITLE), None)
    if existing_tab and not allow_update:
        raise ValueError(f"Tab '{TITLE}' already exists; refusing to overwrite without allow_update=True")

    existing = collect_existing(snapshot)
    by_bin = [[] for _ in BINS]
    for item in existing.values():
        idx = rating_bin(item["rating"])
        if idx is not None:
            by_bin[idx].append(item)
    for col in by_bin:
        col.sort(key=lambda c: c["rating"])

    added_report = fill_gaps(by_bin, set(existing.keys()))

    plan = {
        "spreadsheet_id": SID, "title": TITLE,
        "sheet_id": existing_tab["properties"]["sheetId"] if existing_tab else None,
        "is_update": bool(existing_tab),
        "prepared": datetime.now(timezone.utc).isoformat(),
        "labels": LABELS, "min_per_column": MIN_PER_COLUMN,
        "columns": [[{"url": c["url"], "name": c["name"], "rating": c["rating"], "source": c["source"]} for c in col]
                    for col in by_bin],
        "gap_fill_report": added_report,
    }
    (OUT / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "live_before.json").write_text(json.dumps(snapshot, ensure_ascii=False), encoding="utf-8")
    summary = {label: len(col) for label, col in zip(LABELS, by_bin)}
    summary["gap_fill"] = added_report
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


def build_requests(plan, snapshot):
    existing_sheet = next((s for s in snapshot["sheets"] if s["properties"]["title"] == plan["title"]), None)
    if existing_sheet:
        sheet_id = existing_sheet["properties"]["sheetId"]
    else:
        sheet_id = max(s["properties"]["sheetId"] for s in snapshot["sheets"]) + 1
    columns = plan["columns"]
    max_rows = max(len(c) for c in columns)
    total_cols = COLS_PER_BLOCK * len(columns)

    title_row = [api_cell(plan["title"])] + [api_cell("") for _ in range(total_cols - 1)]
    instructions = [api_cell("5 cột theo CF rating chính thức, trái sang phải từ dễ đến khó. "
                              "Tự thử trước khi xem gợi ý; chỉ đánh dấu khi đã AC.")]
    instructions += [api_cell("") for _ in range(total_cols - 1)]

    label_row, header_row = [], []
    for label in plan["labels"]:
        label_row.append(api_cell(label))
        label_row += [api_cell("") for _ in range(COLS_PER_BLOCK - 1)]
        header_row += [api_cell(h) for h in BLOCK_HEADERS]

    rows = [title_row, instructions, label_row, header_row]
    for r in range(max_rows):
        row = []
        for col in columns:
            if r < len(col):
                item = col[r]
                link = api_cell("Mở đề")
                link["userEnteredFormat"] = {"textFormat": {"link": {"uri": item["url"]}}}
                code = f"BT-{round(item['rating']):04d}-{r+1:02d}"
                row += [api_cell(code), link, api_cell(False), api_cell(""), api_cell("")]
            else:
                row += [api_cell("") for _ in range(COLS_PER_BLOCK)]
        rows.append(row)

    whole = {"sheetId": sheet_id}
    requests = []
    if not existing_sheet:
        requests.append({"addSheet": {"properties": {"sheetId": sheet_id, "title": plan["title"], "index": 0,
                                                      "gridProperties": {"rowCount": max_rows + 24, "columnCount": total_cols,
                                                                          "frozenRowCount": 4}}}})
    else:
        requests.append({"updateSheetProperties": {
            "properties": {"sheetId": sheet_id, "gridProperties": {"rowCount": max_rows + 24, "columnCount": total_cols, "frozenRowCount": 4}},
            "fields": "gridProperties"
        }})
    requests.append({"updateCells": {"start": {"sheetId": sheet_id, "rowIndex": 0, "columnIndex": 0},
                     "rows": [{"values": row} for row in rows],
                     "fields": "userEnteredValue,userEnteredFormat.textFormat.link"}})
    for block in range(len(columns)):
        base = block * COLS_PER_BLOCK
        requests.append({"setDataValidation": {"range": {**whole, "startRowIndex": 4, "endRowIndex": max_rows + 4,
                                                           "startColumnIndex": base + 2, "endColumnIndex": base + 3},
                                                "rule": {"condition": {"type": "BOOLEAN"}, "strict": True, "showCustomUi": True}}})
        requests.append({"addConditionalFormatRule": {"index": block, "rule": {
            "ranges": [{**whole, "startRowIndex": 4, "endRowIndex": max_rows + 4,
                        "startColumnIndex": base, "endColumnIndex": base + COLS_PER_BLOCK}],
            "booleanRule": {"condition": {"type": "CUSTOM_FORMULA",
                             "values": [{"userEnteredValue": f"=${chr(ord('A') + base + 2)}5=TRUE"}]},
                            "format": {"backgroundColor": {"red": .85, "green": .95, "blue": .86}}}}}})
    requests.append({"repeatCell": {"range": whole, "cell": {"userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "MIDDLE"}},
                                     "fields": "userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})
    requests.append({"repeatCell": {"range": {**whole, "startRowIndex": 2, "endRowIndex": 4},
                                     "cell": {"userEnteredFormat": {"backgroundColor": {"red": .09, "green": .19, "blue": .33},
                                                                     "textFormat": {"bold": True, "foregroundColor": {"red": 1, "green": 1, "blue": 1}}}},
                                     "fields": "userEnteredFormat"}})
    requests.append({"setBasicFilter": {"filter": {"range": {**whole, "startRowIndex": 3, "endRowIndex": max_rows + 4,
                                                              "startColumnIndex": 0, "endColumnIndex": total_cols}}}})
    for row in (0, 1):
        requests.append({"mergeCells": {"range": {**whole, "startRowIndex": row, "endRowIndex": row + 1,
                                                    "startColumnIndex": 0, "endColumnIndex": total_cols}, "mergeType": "MERGE_ALL"}})
    for block in range(len(columns)):
        base = block * COLS_PER_BLOCK
        requests.append({"mergeCells": {"range": {**whole, "startRowIndex": 2, "endRowIndex": 3,
                                                    "startColumnIndex": base, "endColumnIndex": base + COLS_PER_BLOCK}, "mergeType": "MERGE_ALL"}})
    widths = [95, 115, 70, 130, 100]
    for block in range(len(columns)):
        for i, w in enumerate(widths):
            col = block * COLS_PER_BLOCK + i
            requests.append({"updateDimensionProperties": {"range": {**whole, "dimension": "COLUMNS", "startIndex": col, "endIndex": col + 1},
                                                             "properties": {"pixelSize": w}, "fields": "pixelSize"}})
    requests.append({"updateDimensionProperties": {"range": {**whole, "dimension": "ROWS", "startIndex": 4, "endIndex": max_rows + 4},
                                                     "properties": {"pixelSize": 36}, "fields": "pixelSize"}})
    return requests, sheet_id


def publish():
    plan = json.loads((OUT / "plan.json").read_text(encoding="utf-8"))
    if plan["spreadsheet_id"] != SID:
        raise ValueError("Unexpected target spreadsheet")
    session = get_session()
    before = read_sheet(session, SID)
    prepared = json.loads((OUT / "live_before.json").read_text(encoding="utf-8"))
    if source_cells(prepared) != source_cells(before):
        raise ValueError("Sheet changed after preparation; refresh and prepare again")

    requests, sheet_id = build_requests(plan, before)
    (OUT / "submitted_requests.json").write_text(json.dumps({"requests": requests}, ensure_ascii=False), encoding="utf-8")
    response = session.post(f"https://sheets.googleapis.com/v4/spreadsheets/{SID}:batchUpdate",
                            json={"requests": requests}, timeout=120)
    if not response.ok:
        raise RuntimeError(f"Google Sheets HTTP {response.status_code}: {response.text}")
    (OUT / "response.json").write_text(json.dumps(response.json(), ensure_ascii=False), encoding="utf-8")

    after = read_sheet(session, SID)
    (OUT / "live_after.json").write_text(json.dumps(after, ensure_ascii=False), encoding="utf-8")
    old_cells, new_cells = source_cells(before), source_cells(after)
    authored = lambda c: {k: c[k] for k in ("userEnteredValue", "userEnteredFormat", "dataValidation", "note", "textFormatRuns") if k in c}
    changed = [key for key, value in old_cells.items() if authored(value) != authored(new_cells.get(key, {}))]

    errors = []
    for block, col in enumerate(plan["columns"]):
        base = block * COLS_PER_BLOCK
        for r, item in enumerate(col, 5):
            link = new_cells.get((plan["title"], r, base + 2), {})
            if cell_value(link) != "Mở đề" or item["url"] not in cell_urls(link):
                errors.append([block, r, "link"])
            check = new_cells.get((plan["title"], r, base + 3), {})
            if cell_value(check) is not False or check.get("dataValidation", {}).get("condition", {}).get("type") != "BOOLEAN":
                errors.append([block, r, "checkbox"])

    report = {"spreadsheet_id": SID, "title": plan["title"], "sheet_id": sheet_id,
              "columns": {label: len(col) for label, col in zip(plan["labels"], plan["columns"])},
              "changed_original_cells": changed, "verification_errors": errors,
              "url": f"https://docs.google.com/spreadsheets/d/{SID}/edit#gid={sheet_id}"}
    (OUT / "published.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if changed or errors:
        raise RuntimeError("Published; verification needs review. Do not blindly retry publication.")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "publish"], nargs="?", default="prepare")
    parser.add_argument("--min-per-column", type=int, default=30)
    args = parser.parse_args()
    if args.action == "prepare":
        prepare(min_per_column=args.min_per_column, allow_update=True)
    elif args.action == "publish":
        publish()
    else:
        print(__doc__)
