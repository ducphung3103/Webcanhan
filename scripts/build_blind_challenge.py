"""Create one shuffled practice tab using only hard problems already in the sheet."""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.organize_cp_sheet import CATEGORIES, SID, canonical, cf_key, is_problem
from scripts.publish_cp_sheet import get_session, read_sheet, source_cells, cell_value, cell_urls, api_cell

OUT = ROOT / "data/blind_challenge"
TITLE = "Thử thách - Giấu tag"
HEADERS = ["Mã thử thách", "Đề bài", "Đã AC", "Thời gian (phút)", "Số lần nộp", "Nhật ký tự giải"]
# These entries were placed in advanced technique chapters as introductions.
# Chapter level alone is insufficient evidence that an introductory task is hard.
FOUNDATIONS = {
    "https://cses.fi/problemset/task/1722": "Fibonacci: introductory exponentiation exercise",
    "https://cses.fi/problemset/task/1098": "Introductory bounded Nim game",
    "https://cses.fi/problemset/task/1099": "Introductory game invariant exercise",
    "https://cses.fi/problemset/task/1725": "Introductory probability DP",
    "https://cses.fi/problemset/task/1723": "Introductory matrix path counting",
    "https://cses.fi/problemset/task/2079": "Prerequisite: finding one centroid",
    "https://cses.fi/problemset/task/1696": "Introductory bipartite matching",
    "https://cses.fi/problemset/task/1694": "Introductory maximum flow",
    "https://cses.fi/problemset/task/1684": "Introductory 2-SAT",
    "https://cses.fi/problemset/task/1731": "Explicit prerequisite exercise before multiple-pattern matching",
    "https://cses.fi/problemset/task/2195": "Introductory convex hull construction",
    "https://cses.fi/problemset/task/1734": "Introductory offline distinct counting",
}


def collect_problems(snapshot):
    """Read current organized rows, then check original tabs for additional links."""
    cells = source_cells(snapshot)
    result = {}
    for sheet in snapshot["sheets"]:
        title = sheet["properties"]["title"]
        if title not in CATEGORIES:
            continue
        for row in range(2, sheet["properties"]["gridProperties"]["rowCount"] + 1):
            values = [cell_value(cells.get((title, row, col), {})) for col in range(1, 16)]
            if values[0] != "Bài tập":
                continue
            url = canonical(values[2])
            if not url:
                continue
            item = dict(url=url, name=values[1], levels=[values[4]], native=[values[6]],
                        locations=[f"{title}!{row}"], category=title)
            if url in result:
                for field in ("levels", "native", "locations"):
                    result[url][field].extend(item[field])
            else:
                result[url] = item
    for (title, row, col), cell in cells.items():
        if title in CATEGORIES or title.startswith("00_") or title == TITLE:
            continue
        for value in cell_urls(cell):
            url = canonical(value)
            if url not in result and is_problem(url):
                result[url] = dict(url=url, name=str(cell_value(cell)), levels=[], native=[],
                                   locations=[f"{title}!R{row}C{col}"], category="")
    return list(result.values())


def select_hard(problems, official, minimum=2300):
    ratings = {f"CF-{p['contestId']}{p['index']}": p.get("rating")
               for p in official if "contestId" in p}
    selected, excluded = [], []
    for item in problems:
        key = cf_key(item["url"])
        reason = ""
        if key:
            rating = ratings.get(key)
            # Official rating always takes precedence over chapter and native labels.
            if isinstance(rating, (int, float)) and rating >= minimum:
                reason = f"Official Codeforces rating >= {minimum}"
                item = dict(item, rating=rating)
        else:
            native = "\n".join(map(str, item["native"]))
            values = [float(n) for n in re.findall(r"(?<![\w.])\d+(?:\.\d+)?(?![\w.])", native)]
            hard_label = bool(re.search(r"\b(?:hard|expert|advanced)\b|rất khó|siêu khó", native, re.I))
            native_hard = hard_label or any(4 <= n <= 5 or n >= minimum for n in values)
            advanced = any(re.search(r"(?:Phần\s*)?[45]$", str(level)) for level in item["levels"])
            if native_hard:
                reason = "Hard / 4+ difficulty explicitly recorded in source"
            elif advanced and item["url"] not in FOUNDATIONS:
                reason = "Existing roadmap level 4-5; qualitative, not a Codeforces rating conversion"
        if reason:
            selected.append(dict(item, selection_reason=reason))
        else:
            excluded.append(dict(item, exclusion_reason=FOUNDATIONS.get(item["url"], "Below threshold or difficulty not established")))
    return selected, excluded


def build_requests(selected, snapshot):
    if any(s["properties"]["title"] == TITLE for s in snapshot["sheets"]):
        raise ValueError("Challenge tab already exists; refusing to overwrite training progress")
    if not selected:
        raise ValueError("No hard problems selected")
    sheet_id = max(s["properties"]["sheetId"] for s in snapshot["sheets"]) + 1
    count = len(selected)
    rows = [
        [api_cell("THỬ THÁCH — TỰ TÌM HƯỚNG GIẢI")],
        [api_cell("Làm theo thứ tự đã trộn. Tự thử 60–90 phút trước khi xem gợi ý; chỉ đánh dấu khi đã AC.")],
        [api_cell("Tiến độ"), {"userEnteredValue": {"formulaValue": f'=SUMPRODUCT(--C5:C{count + 4})&" / {count}"'}}],
        [api_cell(v) for v in HEADERS],
    ]
    for n, item in enumerate(selected, 1):
        link = api_cell("Mở đề")
        link["userEnteredFormat"] = {"textFormat": {"link": {"uri": item["url"]}}}
        rows.append([api_cell(f"BT-{n:03d}"), link, api_cell(False), api_cell(""), api_cell(""), api_cell("")])
    whole = {"sheetId": sheet_id}
    requests = [
        {"addSheet": {"properties": {"sheetId": sheet_id, "title": TITLE, "index": 0,
                                      "gridProperties": {"rowCount": count + 24, "columnCount": 6, "frozenRowCount": 4}}}},
        {"updateCells": {"start": {"sheetId": sheet_id, "rowIndex": 0, "columnIndex": 0},
                         "rows": [{"values": row} for row in rows],
                         "fields": "userEnteredValue,userEnteredFormat.textFormat.link"}},
        {"setDataValidation": {"range": {**whole, "startRowIndex": 4, "endRowIndex": count + 4,
                                          "startColumnIndex": 2, "endColumnIndex": 3},
                               "rule": {"condition": {"type": "BOOLEAN"}, "strict": True, "showCustomUi": True}}},
        {"setBasicFilter": {"filter": {"range": {**whole, "startRowIndex": 3, "endRowIndex": count + 4,
                                                   "startColumnIndex": 0, "endColumnIndex": 6}}}},
        {"repeatCell": {"range": whole, "cell": {"userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "MIDDLE"}},
                        "fields": "userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}},
        {"repeatCell": {"range": {**whole, "startRowIndex": 3, "endRowIndex": 4},
                        "cell": {"userEnteredFormat": {"backgroundColor": {"red": .09, "green": .19, "blue": .33},
                                                         "textFormat": {"bold": True, "foregroundColor": {"red": 1, "green": 1, "blue": 1}}}},
                        "fields": "userEnteredFormat"}},
        {"addConditionalFormatRule": {"index": 0, "rule": {
            "ranges": [{**whole, "startRowIndex": 4, "endRowIndex": count + 4}],
            "booleanRule": {"condition": {"type": "CUSTOM_FORMULA", "values": [{"userEnteredValue": "=$C5=TRUE"}]},
                            "format": {"backgroundColor": {"red": .85, "green": .95, "blue": .86}}}}}},
        {"updateDimensionProperties": {"range": {**whole, "dimension": "ROWS", "startIndex": 4, "endIndex": count + 4},
                                       "properties": {"pixelSize": 36}, "fields": "pixelSize"}},
    ]
    for row in (0, 1):
        requests.append({"mergeCells": {"range": {**whole, "startRowIndex": row, "endRowIndex": row + 1,
                                                    "startColumnIndex": 0, "endColumnIndex": 6}, "mergeType": "MERGE_ALL"}})
    for col, width in enumerate((145, 125, 90, 165, 125, 470)):
        requests.append({"updateDimensionProperties": {"range": {**whole, "dimension": "COLUMNS", "startIndex": col, "endIndex": col + 1},
                                                       "properties": {"pixelSize": width}, "fields": "pixelSize"}})
    return requests, sheet_id


def prepare(snapshot_path):
    snapshot = json.loads(Path(snapshot_path).read_text(encoding="utf-8"))
    if snapshot.get("spreadsheetId") != SID:
        raise ValueError("Unexpected spreadsheet")
    official = json.loads((OUT / "codeforces_snapshot.json").read_text(encoding="utf-8"))
    if official.get("status") != "OK":
        raise ValueError("Missing successful official rating response")
    candidates = collect_problems(snapshot)
    selected, excluded = select_hard(candidates, official["result"]["problems"])
    random.SystemRandom().shuffle(selected)
    requests, sheet_id = build_requests(selected, snapshot)
    stamp = datetime.now(timezone.utc).isoformat()
    plan = dict(spreadsheet_id=SID, sheet_id=sheet_id, title=TITLE, prepared=stamp, minimum_cf_rating=2300,
                candidates=len(candidates), selected=selected, excluded=excluded)
    (OUT / "selection_audit.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "requests.json").write_text(json.dumps({"requests": requests}, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"candidates": len(candidates), "selected": len(selected),
                      "basis": dict(Counter(i["selection_reason"] for i in selected))}, ensure_ascii=False))


def publish():
    plan = json.loads((OUT / "selection_audit.json").read_text(encoding="utf-8"))
    if plan["spreadsheet_id"] != SID:
        raise ValueError("Unexpected target spreadsheet")
    session = get_session()
    before = read_sheet(session, SID)
    requests, sheet_id = build_requests(plan["selected"], before)
    # Refuse to use a stale selection after user edits to the source problems.
    prepared = json.loads((OUT / "live_before.json").read_text(encoding="utf-8"))
    if source_cells(prepared) != source_cells(before):
        raise ValueError("Source changed after preparation; refresh and prepare again")
    (OUT / "publish_before.json").write_text(json.dumps(before, ensure_ascii=False), encoding="utf-8")
    (OUT / "submitted_requests.json").write_text(json.dumps({"requests": requests}, ensure_ascii=False), encoding="utf-8")
    response = session.post(f"https://sheets.googleapis.com/v4/spreadsheets/{SID}:batchUpdate", json={"requests": requests}, timeout=120)
    if not response.ok:
        raise RuntimeError(f"Google Sheets HTTP {response.status_code}: {response.text}")
    (OUT / "response.json").write_text(json.dumps(response.json(), ensure_ascii=False), encoding="utf-8")
    after = read_sheet(session, SID)
    (OUT / "live_after.json").write_text(json.dumps(after, ensure_ascii=False), encoding="utf-8")
    old_cells, new_cells = source_cells(before), source_cells(after)
    authored = lambda cell: {k: cell[k] for k in ("userEnteredValue", "userEnteredFormat", "dataValidation", "note", "textFormatRuns") if k in cell}
    changed = [key for key, value in old_cells.items() if authored(value) != authored(new_cells.get(key, {}))]
    errors = []
    for n, item in enumerate(plan["selected"], 5):
        link = new_cells.get((TITLE, n, 2), {})
        if cell_value(link) != "Mở đề" or item["url"] not in cell_urls(link):
            errors.append([n, "link"])
        if cell_value(new_cells.get((TITLE, n, 1), {})) != f"BT-{n-4:03d}":
            errors.append([n, "id"])
        check = new_cells.get((TITLE, n, 3), {})
        if cell_value(check) is not False or check.get("dataValidation", {}).get("condition", {}).get("type") != "BOOLEAN":
            errors.append([n, "checkbox"])
    challenge_cells = [c for (title, _, _), c in new_cells.items() if title == TITLE]
    progress = new_cells.get((TITLE, 3, 2), {})
    if progress.get("effectiveValue", {}).get("stringValue") != f"0 / {len(plan['selected'])}":
        errors.append("Progress formula did not calculate correctly")
    forbidden = {"note", "textFormatRuns"}
    if any(forbidden.intersection(c) for c in challenge_cells):
        errors.append("Unexpected cell notes or rich text metadata")
    if any(title == TITLE and col > 6 for title, _, col in new_cells):
        errors.append("Unexpected hidden columns")
    report = dict(spreadsheet_id=SID, title=TITLE, sheet_id=sheet_id, problems=len(plan["selected"]),
                  original_cells_checked=len(old_cells), changed_original_cells=changed, verification_errors=errors,
                  url=f"https://docs.google.com/spreadsheets/d/{SID}/edit#gid={sheet_id}")
    (OUT / "published.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if changed or errors:
        raise RuntimeError("Published; verification needs review. Do not blindly retry publication.")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "publish"])
    args = parser.parse_args()
    if args.action == "prepare":
        prepare(OUT / "live_before.json")
    else:
        publish()
