"""Reclassify 54 unclassified exercises and 1 D&C knowledge row from 'Thể loại khác'
into their proper CP category tabs in Google Sheets.

Additive and non-destructive:
- Preserves all 6 original source tabs completely untouched.
- Moves the 54 exercises to their respective CP categories (DP - Greedy, Graph - Tree,
  Data Structure, Adhoc - Mathematic, Brute Force, String).
- Moves row 5 ("D&C") to Brute Force.
- Updates summary counts in '00_Mục lục'.
- Updates basic filters and row dimensions cleanly.

python scripts/reclassify_the_loai_khac.py prepare
python scripts/reclassify_the_loai_khac.py publish
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.organize_cp_sheet import (
    CATEGORIES, SID, HEADERS, canonical,
    PROBLEM_EXPLICIT_CATEGORIES, KNOWLEDGE_EXPLICIT_CATEGORIES
)
from scripts.publish_cp_sheet import (
    get_session, read_sheet, source_cells, cell_value, cell_urls, api_cell
)
from scripts.dedupe_knowledge_and_hide_old_tabs import OLD_SOURCE_TABS

OUT = ROOT / "data/reclassify_the_loai_khac"
SOURCE_CAT = "Thể loại khác"


def extract_row_cells(cells, title, row, width=15):
    """Extract cell values and original cell dicts for row."""
    row_data = []
    for c in range(1, width + 1):
        cell = cells.get((title, row, c), {})
        val = cell_value(cell)
        urls = cell_urls(cell)
        row_data.append({"col": c, "val": val, "urls": urls, "raw": cell})
    return row_data


def prepare():
    OUT.mkdir(parents=True, exist_ok=True)
    session = get_session()
    snapshot = read_sheet(session, SID)
    cells = source_cells(snapshot)
    titles = {s["properties"]["title"]: s["properties"] for s in snapshot["sheets"]}

    # Verify expected tabs exist
    for tab in OLD_SOURCE_TABS + ["00_Mục lục"] + CATEGORIES:
        if tab not in titles:
            raise ValueError(f"Expected tab not found: {tab}")

    other_props = titles[SOURCE_CAT]
    row_count = other_props["gridProperties"]["rowCount"]

    items_to_move = []
    # Identify row 5 (D&C) and rows 50-103 (54 exercises) in Thể loại khác
    for r in range(2, row_count + 1):
        kind = cell_value(cells.get((SOURCE_CAT, r, 1), {}))
        name = str(cell_value(cells.get((SOURCE_CAT, r, 2), {})) or "").strip()
        link_cell = cells.get((SOURCE_CAT, r, 3), {})
        url = canonical(cell_value(link_cell)) or canonical(next(iter(cell_urls(link_cell)), ""))

        if kind == "Bài tập":
            mapping = PROBLEM_EXPLICIT_CATEGORIES.get(url)
            if not mapping:
                raise ValueError(f"Unmapped exercise in Thể loại khác at row {r}: {name} ({url})")
            target_cat, related = mapping
            row_cells = extract_row_cells(cells, SOURCE_CAT, r)
            items_to_move.append({
                "row": r,
                "kind": kind,
                "name": name,
                "url": url,
                "target_cat": target_cat,
                "related": related,
                "cells": row_cells
            })
        elif kind == "Kiến thức" and name == "D&C":
            target_cat, related = KNOWLEDGE_EXPLICIT_CATEGORIES.get("d&c", (CATEGORIES[0], []))
            row_cells = extract_row_cells(cells, SOURCE_CAT, r)
            items_to_move.append({
                "row": r,
                "kind": kind,
                "name": name,
                "url": url,
                "target_cat": target_cat,
                "related": related,
                "cells": row_cells
            })

    if len(items_to_move) != 55:
        raise ValueError(f"Expected 55 items to move (54 exercises + 1 D&C), found {len(items_to_move)}")

    # Group items by destination category
    by_target = {cat: [] for cat in CATEGORIES}
    for item in items_to_move:
        by_target[item["target_cat"]].append(item)

    # Determine current used rows in destination categories
    appends = {}
    for cat in CATEGORIES:
        if not by_target[cat]:
            continue
        props = titles[cat]
        rc = props["gridProperties"]["rowCount"]
        used = max((r for r in range(1, rc + 1) if any(cells.get((cat, r, c)) for c in range(1, 16))), default=1)
        
        # Build new rows to append
        new_rows = []
        for item in by_target[cat]:
            # Convert extracted cells into 15 values
            vals = [c["val"] for c in item["cells"]]
            # Clear column 14 ("Cần xem lại")
            vals[13] = ""
            # Set column 13 ("Nhóm liên quan") if specified
            if item["related"]:
                existing_rel = [x for x in str(vals[12] or "").split(" | ") if x]
                for r_cat in item["related"]:
                    if r_cat not in existing_rel:
                        existing_rel.append(r_cat)
                vals[12] = " | ".join(existing_rel)
            
            # Format as api_cells
            api_row = []
            for col_idx, v in enumerate(vals, 1):
                cell_dict = api_cell(v)
                # Keep link formatting on URL column (col 3)
                if col_idx == 3 and item["url"]:
                    cell_dict["userEnteredFormat"] = {"textFormat": {"link": {"uri": item["url"]}}}
                api_row.append(cell_dict)
            new_rows.append({"name": item["name"], "url": item["url"], "values": api_row})

        appends[cat] = {
            "sheet_id": props["sheetId"],
            "current_used_rows": used,
            "grid_row_count": rc,
            "new_rows_count": len(new_rows),
            "rows": new_rows
        }

    # Drop rows in Thể loại khác
    drop_rows = [item["row"] for item in items_to_move]

    # Pre-calculate updated 00_Mục lục rows
    index_props = titles["00_Mục lục"]
    index_updates = []
    # Read current index rows
    for r in range(2, 11):
        cat_name = cell_value(cells.get(("00_Mục lục", r, 1), {}))
        k_count = int(cell_value(cells.get(("00_Mục lục", r, 2), {})) or 0)
        p_count = int(cell_value(cells.get(("00_Mục lục", r, 3), {})) or 0)
        old_count = int(cell_value(cells.get(("00_Mục lục", r, 4), {})) or 0)
        add_count = int(cell_value(cells.get(("00_Mục lục", r, 5), {})) or 0)
        note = cell_value(cells.get(("00_Mục lục", r, 6), {}))

        # Adjust counts
        if cat_name == SOURCE_CAT:
            # 54 exercises removed (50 old, 4 added), 1 knowledge removed
            k_count = 4
            p_count = 0
            old_count = 0
            add_count = 0
        elif cat_name in by_target:
            added_ex = [it for it in by_target[cat_name] if it["kind"] == "Bài tập"]
            added_k = [it for it in by_target[cat_name] if it["kind"] == "Kiến thức"]
            p_count += len(added_ex)
            # All 54 exercises in Thể loại khác had origins from original sheet (50 old, 4 added)
            # Let's count by whether they have origins
            for it in added_ex:
                origin_val = it["cells"][11]["val"]  # col 12: Nguồn và ô gốc
                if origin_val:
                    old_count += 1
                else:
                    add_count += 1
            if added_k:
                k_count += len(added_k)

        index_updates.append({
            "row": r,
            "values": [cat_name, k_count, p_count, old_count, add_count, note]
        })

    plan = {
        "spreadsheet_id": SID,
        "prepared": datetime.now(timezone.utc).isoformat(),
        "source_category": SOURCE_CAT,
        "source_sheet_id": other_props["sheetId"],
        "drop_rows": sorted(drop_rows, reverse=True),
        "appends": appends,
        "index_sheet_id": index_props["sheetId"],
        "index_updates": index_updates,
        "items_summary": {
            cat: [{"name": it["name"], "url": it["url"], "kind": it["kind"]} for it in items]
            for cat, items in by_target.items() if items
        }
    }

    (OUT / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "live_before.json").write_text(json.dumps(snapshot, ensure_ascii=False), encoding="utf-8")

    summary = {
        "source_dropped_rows": len(drop_rows),
        "reclassified_by_destination": {cat: len(items) for cat, items in by_target.items() if items},
        "destination_append_details": {
            cat: {
                "before_rows": data["current_used_rows"],
                "added_rows": data["new_rows_count"],
                "after_rows": data["current_used_rows"] + data["new_rows_count"]
            }
            for cat, data in appends.items()
        }
    }
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


def build_requests(plan, snapshot):
    titles = {s["properties"]["title"]: s["properties"] for s in snapshot["sheets"]}
    requests = []

    # 1. Update destination categories: append rows and expand dimensions if needed
    for cat, data in plan["appends"].items():
        sheet_id = data["sheet_id"]
        start_row = data["current_used_rows"]
        new_count = data["new_rows_count"]
        total_rows = start_row + new_count
        grid_rc = data["grid_row_count"]

        # Ensure grid has enough rows
        if total_rows + 10 > grid_rc:
            requests.append({
                "updateSheetProperties": {
                    "properties": {
                        "sheetId": sheet_id,
                        "gridProperties": {
                            "rowCount": total_rows + 20,
                            "columnCount": 15,
                            "frozenRowCount": 1
                        }
                    },
                    "fields": "gridProperties"
                }
            })

        # Append new cells
        rows_to_insert = [r["values"] for r in data["rows"]]
        requests.append({
            "updateCells": {
                "start": {"sheetId": sheet_id, "rowIndex": start_row, "columnIndex": 0},
                "rows": [{"values": row} for row in rows_to_insert],
                "fields": "userEnteredValue,textFormatRuns,userEnteredFormat.textFormat.link"
            }
        })

        # Update basic filter to cover all used rows
        requests.append({
            "setBasicFilter": {
                "filter": {
                    "range": {
                        "sheetId": sheet_id,
                        "startRowIndex": 0,
                        "endRowIndex": total_rows,
                        "startColumnIndex": 0,
                        "endColumnIndex": 15
                    }
                }
            }
        })

    # 2. Delete dropped rows from Thể loại khác in strictly descending order
    other_sheet_id = plan["source_sheet_id"]
    for drop_row in plan["drop_rows"]:
        requests.append({
            "deleteDimension": {
                "range": {
                    "sheetId": other_sheet_id,
                    "dimension": "ROWS",
                    "startIndex": drop_row - 1,
                    "endIndex": drop_row
                }
            }
        })

    # Update basic filter on Thể loại khác to cover its remaining rows
    other_initial_rc = titles[SOURCE_CAT]["gridProperties"]["rowCount"]
    remaining_rows = max(other_initial_rc - len(plan["drop_rows"]), 20)
    requests.append({
        "setBasicFilter": {
            "filter": {
                "range": {
                    "sheetId": other_sheet_id,
                    "startRowIndex": 0,
                    "endRowIndex": remaining_rows,
                    "startColumnIndex": 0,
                    "endColumnIndex": 15
                }
            }
        }
    })

    # 3. Update 00_Mục lục summary table
    idx_sheet_id = plan["index_sheet_id"]
    for upd in plan["index_updates"]:
        row0 = upd["row"] - 1
        row_cells = [api_cell(v) for v in upd["values"]]
        requests.append({
            "updateCells": {
                "start": {"sheetId": idx_sheet_id, "rowIndex": row0, "columnIndex": 0},
                "rows": [{"values": row_cells}],
                "fields": "userEnteredValue"
            }
        })

    return requests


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

    response = session.post(
        f"https://sheets.googleapis.com/v4/spreadsheets/{SID}:batchUpdate",
        json={"requests": requests},
        timeout=120
    )
    if not response.ok:
        raise RuntimeError(f"Google Sheets HTTP {response.status_code}: {response.text}")
    (OUT / "response.json").write_text(json.dumps(response.json(), ensure_ascii=False), encoding="utf-8")

    after = read_sheet(session, SID)
    (OUT / "live_after.json").write_text(json.dumps(after, ensure_ascii=False), encoding="utf-8")

    old_cells, new_cells = source_cells(before), source_cells(after)
    authored = lambda c: {k: c[k] for k in ("userEnteredValue", "userEnteredFormat", "dataValidation", "note", "textFormatRuns") if k in c}

    # Verify that NONE of the 6 original source tabs were modified
    changed_original = [
        key for key, val in old_cells.items()
        if key[0] in OLD_SOURCE_TABS and authored(val) != authored(new_cells.get(key, {}))
    ]

    # Verify that Thể loại khác has 0 exercises
    other_ex_count = 0
    props = next(s["properties"] for s in after["sheets"] if s["properties"]["title"] == SOURCE_CAT)
    rc = props["gridProperties"]["rowCount"]
    for r in range(2, rc + 1):
        if cell_value(new_cells.get((SOURCE_CAT, r, 1), {})) == "Bài tập":
            other_ex_count += 1

    # Verify all 54 exercises exist in their target categories
    verification_errors = []
    for cat, items in plan["items_summary"].items():
        found_urls = set()
        c_props = next(s["properties"] for s in after["sheets"] if s["properties"]["title"] == cat)
        c_rc = c_props["gridProperties"]["rowCount"]
        for r in range(2, c_rc + 1):
            link_c = new_cells.get((cat, r, 3), {})
            u = canonical(cell_value(link_c)) or canonical(next(iter(cell_urls(link_c)), ""))
            if u:
                found_urls.add(u)
        for it in items:
            if it["url"] and it["url"] not in found_urls:
                verification_errors.append(f"Missing in {cat}: {it['name']} ({it['url']})")

    report = {
        "spreadsheet_id": SID,
        "source_category": SOURCE_CAT,
        "exercises_remaining_in_source": other_ex_count,
        "changed_original_cells": changed_original,
        "verification_errors": verification_errors,
        "reclassified_counts": {cat: len(items) for cat, items in plan["items_summary"].items()}
    }
    (OUT / "published.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    if changed_original:
        raise RuntimeError(f"Original tabs were modified: {changed_original}")
    if other_ex_count > 0:
        raise RuntimeError(f"Exercises still remain in Thể loại khác: {other_ex_count}")
    if verification_errors:
        raise RuntimeError(f"Verification errors found: {verification_errors}")

    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    action = sys.argv[1] if len(sys.argv) > 1 else "prepare"
    if action == "prepare":
        prepare()
    elif action == "publish":
        publish()
    else:
        print(__doc__)

