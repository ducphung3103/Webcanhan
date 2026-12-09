"""Merge duplicate 'Kiến thức' rows inside the 9 category tabs, then hide the
6 original source tabs (Danh sách Thuật toán, TODOLIST, Note, No Type,
Làm đề, Template  Contest) so they stop looking like duplicate content.

Additive-safe: no row is deleted from the original tabs, no cell in them is
edited. Only sheet-level 'hidden' flag is set on those 6 tabs, and rows are
merged within the 9 category tabs that this project already owns.

python scripts/dedupe_knowledge_and_hide_old_tabs.py prepare
python scripts/dedupe_knowledge_and_hide_old_tabs.py publish
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.organize_cp_sheet import CATEGORIES, SID, HEADERS
from scripts.publish_cp_sheet import get_session, read_sheet, source_cells, cell_value, cell_urls, api_cell

OUT = ROOT / "data/dedupe_knowledge"
OLD_SOURCE_TABS = ["Danh sách Thuật toán", "TODOLIST", "Note", "No Type", "Làm đề", "Template / Contest"]
COL_KIND, COL_NAME, COL_LINK, COL_TOPIC = 1, 2, 3, 4


def plain(value):
    text = unicodedata.normalize("NFD", str(value or "")).lower().replace("đ", "d")
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", text).strip()



ALIAS_MAP = {
    # DP - Greedy
    "aliens trick wqs": "alien trick",
    "alien trick": "alien trick",
    "lichaotree": "convex hull trick li chao tree",
    "qhd bao loi": "convex hull trick li chao tree",
    "convex hull trick li chao tree": "convex hull trick li chao tree",
    "qhd chia de tri": "divide and conquer optimization",
    "divide and conquer optimization": "divide and conquer optimization",
    "qhd knuth": "knuth optimization",
    "knuth optimization": "knuth optimization",
    "qhd chu so": "digit dp",
    "digit dp": "digit dp",
    "qhd bitmask": "bitmask dp va sos dp",
    "dp sos": "bitmask dp va sos dp",
    "bitmask dp va sos dp": "bitmask dp va sos dp",
    "qhd tren cay": "dp tren cay co ban",
    "dp tren cay co ban": "dp tren cay co ban",
    "qhd co ban": "dp nhap mon",
    "dp nhap mon": "dp nhap mon",
    "qhd tren dag": "topo sort dp tren dag",
    "topo sort dp tren dag": "topo sort dp tren dag",
    
    # Graph - Tree
    "2sat": "2 sat",
    "2 sat": "2 sat",
    "euler tour": "euler tour tren cay",
    "euler tour tren cay": "euler tour tren cay",
    "khop cau": "khop va cau",
    "khop va cau": "khop va cau",
    "lca": "binary lifting va lca",
    "binary lifting va lca": "binary lifting va lca",
    "heavy light decomposition": "hld phan tach nang nhe",
    "hld phan tach nang nhe": "hld phan tach nang nhe",
    "bridge tree": "bridge tree block cut tree",
    "bridge tree block cut tree": "bridge tree block cut tree",
    "centroid": "centroid decomposition phan tach trong tam",
    "centroid decomposition sack": "centroid decomposition phan tach trong tam",
    "centroid decomposition phan tach trong tam": "centroid decomposition phan tach trong tam",
    "chu trinh euler": "duong di chu trinh euler",
    "duong di chu trinh euler": "duong di chu trinh euler",
    "luong voi chi phi nho nhat": "min cost max flow",
    "min cost max flow": "min cost max flow",
    "dfs bfs": "dfs bfs flood fill",
    "dfs bfs flood fill": "dfs bfs flood fill",
    
    # Data Structure
    "chia can": "chia can sqrt decomposition",
    "chia can sqrt decomposition": "chia can sqrt decomposition",
    "sparse table": "sparse table rmq",
    "sparse table rmq": "sparse table rmq",
    
    # String
    "aho corasick": "aho corasick",
    "suffix array": "suffix array lcp",
    "suffix array lcp": "suffix array lcp",
    "suffix tree automaton": "suffix automaton suffix tree eertree",
    "suffix automaton suffix tree eertree": "suffix automaton suffix tree eertree",
    
    # Adhoc - Mathematic
    "sang eratosthenes": "sang nguyen to",
    "sang nguyen to": "sang nguyen to",
    "ma tran va luy thua ma tran": "nhan ma tran",
    "nhan ma tran": "nhan ma tran",
    "euclid tinh gcd tinh lcm": "uoc chung lon nhat boi chung nho nhat",
    "uoc chung lon nhat boi chung nho nhat": "uoc chung lon nhat boi chung nho nhat",
    
    # Geometry
    "bao loi convex hull": "convex hull rotating calipers",
    "convex hull rotating calipers": "convex hull rotating calipers",
}

def canonical_key(name):
    p = plain(name)
    return ALIAS_MAP.get(p, p)

def row_values(cells, title, row, width=15):
    return [cell_value(cells.get((title, row, col), {})) for col in range(1, width + 1)]


def merge_group(rows):
    """rows: list of (row_no, values list of len 15). Merge text-list columns, keep first row_no order."""
    base_no, base = rows[0]
    merged = list(base)
    text_cols = [6, 7, 8, 9, 10, 11, 13]  # native, status, notes, solutions, description, sources, review (0-indexed into 15-col row)
    for _, other in rows[1:]:
        for col in text_cols:
            a = str(merged[col] or "").strip()
            b = str(other[col] or "").strip()
            if b and b not in a.split("\n"):
                merged[col] = (a + "\n" + b).strip("\n") if a else b
        rel_a = [p for p in str(merged[12] or "").split(" | ") if p]
        rel_b = [p for p in str(other[12] or "").split(" | ") if p]
        merged[12] = " | ".join(dict.fromkeys(rel_a + rel_b))
        if not merged[5] and other[5]:
            merged[5] = other[5]
        if not merged[4] and other[4]:
            merged[4] = other[4]
    return base_no, merged


def find_duplicate_groups(cells, title, row_count):
    """Group 'Kiến thức' rows in one category tab by normalized name."""
    groups = {}
    order = []
    for row in range(2, row_count + 1):
        values = row_values(cells, title, row)
        if values[0] != "Kiến thức":
            continue
        key = canonical_key(values[1])
        if not key:
            continue
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append((row, values))
    return [groups[k] for k in order if len(groups[k]) > 1]


def prepare():
    OUT.mkdir(parents=True, exist_ok=True)
    session = get_session()
    snapshot = read_sheet(session, SID)
    cells = source_cells(snapshot)
    titles = {s["properties"]["title"]: s["properties"] for s in snapshot["sheets"]}

    missing = [t for t in OLD_SOURCE_TABS if t not in titles]
    if missing:
        raise ValueError(f"Expected old source tabs not found, refusing to guess: {missing}")
    missing_cat = [c for c in CATEGORIES if c not in titles]
    if missing_cat:
        raise ValueError(f"Expected category tabs not found: {missing_cat}")

    plan = {"spreadsheet_id": SID, "prepared": datetime.now(timezone.utc).isoformat(),
            "hide_tabs": [], "merges": {}}
    total_merged_rows = 0
    for cat in CATEGORIES:
        props = titles[cat]
        row_count = props["gridProperties"]["rowCount"]
        dup_groups = find_duplicate_groups(cells, cat, row_count)
        if not dup_groups:
            continue
        merges = []
        for group in dup_groups:
            keep_row, merged_values = merge_group(group)
            drop_rows = [r for r, _ in group if r != keep_row]
            merges.append({"keep_row": keep_row, "drop_rows": drop_rows,
                           "merged_values": merged_values,
                           "names": [v[1] for _, v in group]})
            total_merged_rows += len(drop_rows)
        plan["merges"][cat] = {"sheet_id": props["sheetId"], "row_count": row_count, "groups": merges}

    (OUT / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "live_before.json").write_text(json.dumps(snapshot, ensure_ascii=False), encoding="utf-8")
    summary = {cat: [g["names"] for g in data["groups"]] for cat, data in plan["merges"].items()}
    summary["_total_duplicate_rows_removed"] = total_merged_rows
    summary["_hide_tabs"] = plan["hide_tabs"]
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


def build_requests(plan, snapshot):
    titles = {s["properties"]["title"]: s["properties"] for s in snapshot["sheets"]}
    requests = []
    for cat, data in plan["merges"].items():
        sheet_id = titles[cat]["sheetId"]
        for group in data["groups"]:
            row0 = group["keep_row"] - 1
            requests.append({"updateCells": {
                "start": {"sheetId": sheet_id, "rowIndex": row0, "columnIndex": 0},
                "rows": [{"values": [api_cell(v) for v in group["merged_values"]]}],
                "fields": "userEnteredValue,textFormatRuns"}})
        all_drop_rows = []
        for group in data["groups"]:
            all_drop_rows.extend(group["drop_rows"])
        for drop_row in sorted(set(all_drop_rows), reverse=True):
            requests.append({"deleteDimension": {"range": {
                "sheetId": sheet_id, "dimension": "ROWS",
                "startIndex": drop_row - 1, "endIndex": drop_row}}})
    for title in plan["hide_tabs"]:
        sheet_id = titles[title]["sheetId"]
        requests.append({"updateSheetProperties": {
            "properties": {"sheetId": sheet_id, "hidden": True}, "fields": "hidden"}})
    return requests


def unhide():
    """Reveal the 6 original tabs again; leaves the merged knowledge rows and
    the new difficulty-challenge tab untouched."""
    session = get_session()
    before = read_sheet(session, SID)
    titles = {s["properties"]["title"]: s["properties"] for s in before["sheets"]}
    missing = [t for t in OLD_SOURCE_TABS if t not in titles]
    if missing:
        raise ValueError(f"Expected old source tabs not found, refusing to guess: {missing}")
    requests = [{"updateSheetProperties": {
        "properties": {"sheetId": titles[t]["sheetId"], "hidden": False}, "fields": "hidden"}}
        for t in OLD_SOURCE_TABS]
    response = session.post(f"https://sheets.googleapis.com/v4/spreadsheets/{SID}:batchUpdate",
                            json={"requests": requests}, timeout=120)
    if not response.ok:
        raise RuntimeError(f"Google Sheets HTTP {response.status_code}: {response.text}")
    after = read_sheet(session, SID)
    titles_after = {s["properties"]["title"]: s["properties"] for s in after["sheets"]}
    errors = [t for t in OLD_SOURCE_TABS if titles_after[t].get("hidden")]
    report = {"spreadsheet_id": SID, "unhidden_tabs": OLD_SOURCE_TABS, "errors": errors}
    (OUT / "unhide_published.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if errors:
        raise RuntimeError(f"Some tabs still hidden: {errors}")
    print(json.dumps(report, ensure_ascii=False, indent=2))


def publish():
    plan = json.loads((OUT / "plan.json").read_text(encoding="utf-8"))
    if plan["spreadsheet_id"] != SID:
        raise ValueError("Unexpected target spreadsheet")
    session = get_session()
    before = read_sheet(session, SID)
    prepared = json.loads((OUT / "live_before.json").read_text(encoding="utf-8"))
    if source_cells(prepared) != source_cells(before):
        raise ValueError("Sheet changed after preparation; refresh and prepare again")

    requests = build_requests(plan, before)
    (OUT / "submitted_requests.json").write_text(json.dumps({"requests": requests}, ensure_ascii=False), encoding="utf-8")
    response = session.post(f"https://sheets.googleapis.com/v4/spreadsheets/{SID}:batchUpdate",
                            json={"requests": requests}, timeout=120)
    if not response.ok:
        raise RuntimeError(f"Google Sheets HTTP {response.status_code}: {response.text}")
    (OUT / "response.json").write_text(json.dumps(response.json(), ensure_ascii=False), encoding="utf-8")

    after = read_sheet(session, SID)
    (OUT / "live_after.json").write_text(json.dumps(after, ensure_ascii=False), encoding="utf-8")
    titles_after = {s["properties"]["title"]: s["properties"] for s in after["sheets"]}
    errors = []
    for title in plan["hide_tabs"]:
        if not titles_after[title].get("hidden"):
            errors.append(f"{title} not hidden")
    cells_after = source_cells(after)
    for cat, data in plan["merges"].items():
        drops = [d for g in data["groups"] for d in g["drop_rows"]]
        for group in data["groups"]:
            original_keep = group["keep_row"]
            shift = sum(1 for d in drops if d < original_keep)
            row = original_keep - shift
            name_now = cell_value(cells_after.get((cat, row, COL_NAME), {}))
            if plain(name_now) != plain(group["merged_values"][1]):
                errors.append(f"{cat} row {original_keep} (shifted {row}) name mismatch after merge")
    report = {"spreadsheet_id": SID, "errors": errors,
              "merged_groups": sum(len(d["groups"]) for d in plan["merges"].values()),
              "hidden_tabs": plan["hide_tabs"]}
    (OUT / "published.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if errors:
        raise RuntimeError("Published; verification found issues, inspect published.json before retry.")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    action = sys.argv[1] if len(sys.argv) > 1 else ""
    if action == "prepare":
        prepare()
    elif action == "publish":
        publish()
    elif action == "unhide":
        unhide()
    else:
        print(__doc__)
