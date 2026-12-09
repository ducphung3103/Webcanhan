"""Append researched hard problems while preserving every existing training row."""
from __future__ import annotations

import argparse
import copy
import json
import random
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.organize_cp_sheet import SID, canonical, cf_key
from scripts.publish_cp_sheet import get_session, read_sheet, source_cells, cell_urls, cell_value, api_cell
from scripts.build_blind_challenge import TITLE, HEADERS, collect_problems, select_hard

OUT = ROOT / "data/blind_challenge/expansion_2026-10-21"
API_URL = "https://codeforces.com/api/problemset.problems"
SQRT_SOURCES = {
    "https://codeforces.com/blog/entry/96713": "398D 220B 86D 13E 455D 1580C",
    "https://codeforces.com/blog/entry/83248": "522D 617E 677D 1093E",
    "https://usaco.guide/plat/sqrt": "877F 375D 1254D 1017G 1178G",
    "https://usaco.guide/adv/offline-del": "891C 1140F 1217F 601E 1386C",
    "https://cp-algorithms.com/data_structures/deleting_in_log_n.html": "981E 1140F",
}
OLYMPIADS = [
    ("Bridges", "https://oj.uz/problem/view/APIO19_bridges", "https://usaco.guide/plat/sqrt"),
    ("Dancing Elephants", "https://oj.uz/problem/view/IOI11_elephants", "https://usaco.guide/plat/sqrt"),
    ("Teams", "https://oj.uz/problem/view/IOI15_teams", "https://usaco.guide/plat/sqrt"),
    ("Snake Escaping", "https://oj.uz/problem/view/JOI18_snake_escaping", "https://usaco.guide/plat/sqrt"),
    ("DMOPC '19 Contest 7 P7 - Fluid Dynamics", "https://dmoj.ca/problem/dmopc19c7p7", "https://usaco.guide/plat/sqrt"),
    ("Werewolf", "https://oj.uz/problem/view/IOI18_werewolf", "https://oj.uz/problem/view/IOI18_werewolf"),
    ("Game", "https://oj.uz/problem/view/IOI13_game", "https://oj.uz/problem/view/IOI13_game"),
    ("Meetings", "https://oj.uz/problem/view/IOI18_meetings", "https://oj.uz/problem/view/IOI18_meetings"),
]


def authored(cell):
    return {key: cell[key] for key in ("userEnteredValue", "userEnteredFormat", "dataValidation", "note", "textFormatRuns") if key in cell}


def existing_challenge(snapshot):
    sheet = next(s for s in snapshot["sheets"] if s["properties"]["title"] == TITLE)
    cells = source_cells(snapshot)
    if [cell_value(cells.get((TITLE, 4, c), {})) for c in range(1, 7)] != HEADERS:
        raise ValueError("Training headers changed; refusing to guess the progress columns")
    problems, max_code = {}, 0
    for (title, row, col), cell in cells.items():
        if title != TITLE or row < 5:
            continue
        if col == 2:
            urls = {canonical(url) for url in cell_urls(cell)}
            if len(urls) != 1:
                raise ValueError(f"Ambiguous challenge link at row {row}")
            url = next(iter(urls))
            if url in problems:
                raise ValueError("Duplicate problem already present in training tab")
            problems[url] = row
        if col == 1:
            match = re.fullmatch(r"BT-(\d+)", str(cell_value(cell)))
            if match:
                max_code = max(max_code, int(match[1]))
    last_row = max(r for title, r, _ in cells if title == TITLE)
    return sheet, problems, last_row, max_code


def name_key(name):
    return " ".join(str(name).casefold().split())


def prepare(target=300):
    snapshot = json.loads((OUT / "live_before.json").read_text(encoding="utf-8"))
    if snapshot.get("spreadsheetId") != SID:
        raise ValueError("Unexpected source spreadsheet")
    result = json.loads((OUT / "codeforces_snapshot.json").read_text(encoding="utf-8"))["result"]
    official = result["problems"]
    stats = {(p["contestId"], p["index"]): p["solvedCount"] for p in result["problemStatistics"]}
    lookup = {f"{p['contestId']}{p['index']}": p for p in official if "contestId" in p}
    by_url = {f"https://codeforces.com/problemset/problem/{p['contestId']}/{p['index']}": p for p in official if "contestId" in p}
    _, old_urls, _, _ = existing_challenge(snapshot)
    used_urls = set(old_urls)
    used_names = {name_key(by_url[u]["name"]) for u in old_urls if u in by_url}
    selected = []
    def add(item, reason):
        url = canonical(item["url"])
        key = name_key(item["name"])
        if url in used_urls or (key and key in used_names):
            return False
        if cf_key(url) and by_url.get(url, {}).get("rating", 0) < 2300:
            return False
        used_urls.add(url)
        used_names.add(key)
        selected.append(dict(item, url=url, selection_reason=reason))
        return True
    def record(p):
        return dict(url=f"https://codeforces.com/problemset/problem/{p['contestId']}/{p['index']}",
                    name=p["name"], rating=p.get("rating"), tags=p["tags"],
                    solved=stats.get((p["contestId"], p["index"]), 0), source=API_URL)

    # Reread every source tab, including valid bare CF identifiers not hyperlinked.
    sheet_candidates = collect_problems(snapshot)
    known = {p["url"] for p in sheet_candidates}
    for (title, row, col), cell in source_cells(snapshot).items():
        if title == TITLE:
            continue
        match = re.match(r"^(?:CF[- ]?)?(\d{1,5}[A-Z]\d*)\b", str(cell_value(cell)).strip())
        p = lookup.get(match[1]) if match else None
        if p:
            item = record(p)
            if item["url"] not in known:
                sheet_candidates.append(dict(item, levels=[], native=[], locations=[f"{title}!R{row}C{col}"]))
                known.add(item["url"])
    sheet_hard, _ = select_hard(sheet_candidates, official)
    for item in sheet_hard:
        if item["url"] in by_url:
            add(record(by_url[item["url"]]), "Existing sheet: hard problem not yet in challenge")
        else:
            add(item, "Existing sheet: recorded hard difficulty")

    # Account for every earlier recommendation, rather than adding duplicates.
    prior = []
    for (title, row, col), cell in source_cells(snapshot).items():
        if title != "TODOLIST" or col != 2 or not 10 <= row <= 50:
            continue
        match = re.match(r"^(\d{1,5}[A-Z]\d*)\b", str(cell_value(cell)))
        p = lookup.get(match[1]) if match else None
        if p:
            item = record(p)
            added = add(item, "Earlier DSU/sqrt recommendation") if item["rating"] and item["rating"] >= 2300 else False
            prior.append(dict(id=match[1], url=item["url"], rating=item["rating"],
                              status="already included" if item["url"] in old_urls else "added" if added else "below 2300"))
    for source, identifiers in SQRT_SOURCES.items():
        for identifier in identifiers.split():
            if identifier in lookup:
                add(dict(record(lookup[identifier]), reference=source), "Web tutorial practice list; official CF rating >= 2300")
    for name, url, source in OLYMPIADS:
        add(dict(name=name, url=url, reference=source, source=url, native="Hard / full-score olympiad task", rating=None),
            "Hard/Very Hard tutorial list or full-score IOI final task; qualitative assessment, no CF conversion")

    pool = [record(p) for p in official if p.get("rating", 0) >= 2300 and not any(t.startswith("*") for t in p["tags"])
            and stats.get((p.get("contestId"), p["index"]), 0) >= 100 and "contestId" in p]

    def take_group(label, tags, quota, exclude=()):
        # Spread ratings; alternate popular exercises and recent archive entries.
        available = [p for p in pool if set(p["tags"]).intersection(tags) and not set(p["tags"]).intersection(exclude)]
        bands = [lambda r: 2300 <= r <= 2500, lambda r: 2600 <= r <= 2800,
                 lambda r: 2900 <= r <= 3100, lambda r: r >= 3200]
        remaining = quota
        for i, predicate in enumerate(bands):
            wanted = remaining if i == 3 else min(remaining, round(quota * (.50, .34, .13)[i]))
            band = [p for p in available if predicate(p["rating"])]
            popular = sorted(band, key=lambda p: -p["solved"])
            recent = sorted(band, key=lambda p: -int(re.search(r"/problem/(\d+)/", p["url"])[1]))
            added = 0
            for a, b in zip(popular, recent):
                for p in (a, b):
                    if added >= wanted or len(selected) >= target:
                        break
                    if add(p, f"Official CF archive, diversified selection: {label}"):
                        added += 1
                if added >= wanted or len(selected) >= target:
                    break
            remaining -= added
        if remaining:
            for p in sorted(available, key=lambda p: (p["rating"], -p["solved"])):
                if remaining <= 0 or len(selected) >= target:
                    break
                if add(p, f"Official CF archive, diversified selection: {label}"):
                    remaining -= 1

    take_group("DSU", {"dsu"}, 90)
    for label, tags, quota in [
        ("strings", {"strings", "string suffix structures"}, 24),
        ("geometry", {"geometry"}, 18),
        ("interactive", {"interactive", "communication"}, 8),
        ("graphs/trees", {"graphs", "trees", "flows", "graph matchings"}, 32),
        ("mathematics", {"number theory", "math", "combinatorics", "probabilities", "games"}, 36),
        ("DP", {"dp"}, 40),
        ("brute force/MITM", {"brute force", "meet-in-the-middle"}, 12),
        ("data structures", {"data structures"}, 40),
    ]:
        take_group(label, tags, min(quota, max(0, target - len(selected))), exclude={"dsu"})
    if len(selected) < target:
        take_group("additional techniques", {t for p in pool for t in p["tags"]}, target - len(selected))
    random.SystemRandom().shuffle(selected)
    assert len({p["url"] for p in selected}) == len(selected)
    assert not {p["url"] for p in selected}.intersection(old_urls)
    assert all(not cf_key(p["url"]) or p["rating"] >= 2300 for p in selected)
    plan = dict(spreadsheet_id=SID, title=TITLE, prepared=datetime.now(timezone.utc).isoformat(),
                selected=selected, prior_recommendations=prior, candidates_from_sheet=len(sheet_candidates),
                earlier_count=len(old_urls), references=list(SQRT_SOURCES), minimum_cf_rating=2300)
    (OUT / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    requests, info = make_append_requests(selected, snapshot)
    (OUT / "preview_requests.json").write_text(json.dumps({"requests": requests}, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({**info, "selected_by_reason": dict(Counter(p["selection_reason"] for p in selected)),
                      "new_with_dsu_tag": sum("dsu" in p.get("tags", []) for p in selected),
                      "prior_recommendations": dict(Counter(p["status"] for p in prior))}, ensure_ascii=False, indent=2))


def make_append_requests(selected, snapshot):
    sheet, old, last_row, max_code = existing_challenge(snapshot)
    if snapshot.get("spreadsheetId") != SID:
        raise ValueError("Unexpected target spreadsheet")
    new, seen = [], set(old)
    for item in selected:
        url = canonical(item["url"])
        if url not in seen:
            new.append(dict(item, url=url))
            seen.add(url)
    sheet_id = sheet["properties"]["sheetId"]
    total = len(old) + len(new)
    info = dict(sheet_id=sheet_id, old_count=len(old), added=len(new), total=total,
                first_new_row=last_row + 1, last_new_row=last_row + len(new), first_code=max_code + 1)
    if not new:
        return [], info
    end = last_row + len(new)
    area = {"sheetId": sheet_id, "startRowIndex": last_row, "endRowIndex": end, "startColumnIndex": 0, "endColumnIndex": 6}
    rows = []
    for n, item in enumerate(new, max_code + 1):
        link = api_cell("Mở đề")
        link["userEnteredFormat"] = {"textFormat": {"link": {"uri": item["url"]}}}
        rows.append({"values": [api_cell(f"BT-{n:03d}"), link, api_cell(False), api_cell(""), api_cell(""), api_cell("")]})
    requests = []
    required = end + 20 - sheet["properties"]["gridProperties"]["rowCount"]
    if required > 0:
        requests.append({"appendDimension": {"sheetId": sheet_id, "dimension": "ROWS", "length": required}})
    requests.extend([
        {"updateCells": {"start": {"sheetId": sheet_id, "rowIndex": last_row, "columnIndex": 0},
                         "rows": rows, "fields": "userEnteredValue,userEnteredFormat.textFormat.link"}},
        {"setDataValidation": {"range": {**area, "startColumnIndex": 2, "endColumnIndex": 3},
                               "rule": {"condition": {"type": "BOOLEAN"}, "strict": True, "showCustomUi": True}}},
        {"repeatCell": {"range": area, "cell": {"userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "MIDDLE"}},
                        "fields": "userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}},
        {"updateDimensionProperties": {"range": {"sheetId": sheet_id, "dimension": "ROWS", "startIndex": last_row, "endIndex": end},
                                       "properties": {"pixelSize": 36}, "fields": "pixelSize"}},
        {"updateCells": {"start": {"sheetId": sheet_id, "rowIndex": 2, "columnIndex": 1},
                         "rows": [{"values": [{"userEnteredValue": {"formulaValue": f'=SUMPRODUCT(--C5:C{end})&" / {total}"'}}]}],
                         "fields": "userEnteredValue"}},
    ])
    filter_value = copy.deepcopy(sheet.get("basicFilter", {"range": {"sheetId": sheet_id, "startRowIndex": 3,
                                                                                "startColumnIndex": 0, "endColumnIndex": 6}}))
    filter_value["range"]["endRowIndex"] = end
    requests.append({"setBasicFilter": {"filter": filter_value}})
    for index, rule in enumerate(sheet.get("conditionalFormats", [])):
        if any(v.get("userEnteredValue") == "=$C5=TRUE" for v in rule.get("booleanRule", {}).get("condition", {}).get("values", [])):
            extended = copy.deepcopy(rule)
            for value in extended["ranges"]:
                value["endRowIndex"] = end
            requests.append({"updateConditionalFormatRule": {"sheetId": sheet_id, "index": index, "rule": extended}})
    return requests, info


def publish():
    plan = json.loads((OUT / "plan.json").read_text(encoding="utf-8"))
    if plan["spreadsheet_id"] != SID:
        raise ValueError("Unexpected spreadsheet")
    session = get_session()
    before = read_sheet(session, SID)
    requests, info = make_append_requests(plan["selected"], before)
    if not requests:
        print(json.dumps(dict(info, status="All selected problems already present"), ensure_ascii=False))
        return
    (OUT / "publish_before.json").write_text(json.dumps(before, ensure_ascii=False), encoding="utf-8")
    (OUT / "submitted_requests.json").write_text(json.dumps({"requests": requests}, ensure_ascii=False), encoding="utf-8")
    response = session.post(f"https://sheets.googleapis.com/v4/spreadsheets/{SID}:batchUpdate", json={"requests": requests}, timeout=120)
    if not response.ok:
        raise RuntimeError(f"Google Sheets HTTP {response.status_code}: {response.text}")
    (OUT / "response.json").write_text(json.dumps(response.json(), ensure_ascii=False), encoding="utf-8")
    after = read_sheet(session, SID)
    (OUT / "live_after.json").write_text(json.dumps(after, ensure_ascii=False), encoding="utf-8")
    old_cells, after_cells = source_cells(before), source_cells(after)
    changed = [key for key, value in old_cells.items()
               if key != (TITLE, 3, 2) and authored(value) != authored(after_cells.get(key, {}))]
    mismatches = []
    for request in requests:
        update = request.get("updateCells")
        if not update:
            continue
        for row, data in enumerate(update["rows"], update["start"]["rowIndex"] + 1):
            for col, expected in enumerate(data["values"], update["start"]["columnIndex"] + 1):
                actual = after_cells.get((TITLE, row, col), {})
                if cell_value(expected) != cell_value(actual):
                    mismatches.append([row, col, "value"])
                if col == 2 and row >= info["first_new_row"] and cell_urls(expected) != cell_urls(actual):
                    mismatches.append([row, col, "link"])
                if col == 3 and row >= info["first_new_row"] and actual.get("dataValidation", {}).get("condition", {}).get("type") != "BOOLEAN":
                    mismatches.append([row, col, "checkbox"])
                if row >= info["first_new_row"] and (actual.get("note") or actual.get("textFormatRuns")):
                    mismatches.append([row, col, "unexpected metadata"])
    _, final_urls, _, _ = existing_challenge(after)
    _, before_urls, _, _ = existing_challenge(before)
    expected_urls = set(before_urls) | {canonical(p["url"]) for p in plan["selected"]}
    if set(final_urls) != expected_urls:
        mismatches.append("Problem URL set differs from prepared addition")
    ac_count = sum(cell_value(cell) is True for (title, row, col), cell in after_cells.items() if title == TITLE and row >= 5 and col == 3)
    progress = after_cells.get((TITLE, 3, 2), {}).get("effectiveValue", {}).get("stringValue")
    if progress != f"{ac_count} / {info['total']}":
        mismatches.append("Progress formula result differs")
    report = dict(info, original_cells_checked=len(old_cells) - 1, changed_original_cells=changed, verification_errors=mismatches,
                  url=f"https://docs.google.com/spreadsheets/d/{SID}/edit#gid={info['sheet_id']}")
    (OUT / "published.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if changed or mismatches:
        raise RuntimeError("Published, but verification needs review. Do not blindly retry.")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "publish"])
    parser.add_argument("--count", type=int, default=300)
    args = parser.parse_args()
    prepare(args.count) if args.action == "prepare" else publish()
