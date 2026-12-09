"""Add prepared category tabs without clearing, deleting or editing source cells."""
from __future__ import annotations

import copy
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.organize_cp_sheet import CATEGORIES, HEADERS, canonical, sort_key, table_row


def get_session():
    from config.config import get_service_account_dict
    from google.auth.transport.requests import AuthorizedSession
    from google.oauth2 import service_account
    import google.auth

    scopes = ["https://www.googleapis.com/auth/spreadsheets"]
    # This organizer uses a separate account from the learning website.
    organizer_key = ROOT / "service_account.json"
    info = None if organizer_key.is_file() else get_service_account_dict()
    if organizer_key.is_file():
        creds = service_account.Credentials.from_service_account_file(str(organizer_key), scopes=scopes)
    elif info:
        creds = service_account.Credentials.from_service_account_info(info, scopes=scopes)
    else:
        try:
            creds, _ = google.auth.default(scopes=scopes)
        except google.auth.exceptions.DefaultCredentialsError:
            raise RuntimeError("Chưa có kết nối ghi. Cấu hình tài khoản dịch vụ có quyền sửa sheet trước khi publish.") from None
    return AuthorizedSession(creds)


def read_sheet(session, sid):
    response = session.get(f"https://sheets.googleapis.com/v4/spreadsheets/{sid}",
                           params={"includeGridData": "true"}, timeout=90)
    response.raise_for_status()
    return response.json()


def source_cells(snapshot):
    cells = {}
    for sheet in snapshot["sheets"]:
        title = sheet["properties"]["title"]
        for block in sheet.get("data", []):
            start_r, start_c = block.get("startRow", 0), block.get("startColumn", 0)
            for r, row in enumerate(block.get("rowData", []), start_r + 1):
                for c, cell in enumerate(row.get("values", []), start_c + 1):
                    if cell.get("userEnteredValue") or cell.get("note") or cell.get("textFormatRuns"):
                        cells[(title, r, c)] = cell
    return cells


def cell_value(cell):
    entered = cell.get("userEnteredValue", {})
    return next(iter(entered.values()), "")


def cell_urls(cell):
    urls = [cell.get("hyperlink", ""), cell.get("userEnteredFormat", {}).get("textFormat", {}).get("link", {}).get("uri", "")]
    urls.extend(run.get("format", {}).get("link", {}).get("uri", "") for run in cell.get("textFormatRuns", []))
    value = cell_value(cell)
    if isinstance(value, str):
        urls.extend(re.findall(r'https?://[^\s\"<>]+', value))
    return list(dict.fromkeys(url for url in urls if url))


def refresh_personal_fields(records, cells):
    """Validate problem anchors and reread live annotations just before publishing."""
    from openpyxl.utils import get_column_letter
    for record in records:
        if not record["origins"]:
            continue
        # Retain local workbook annotations; replace only the Google snapshot annotations.
        locations = [o["sheet"] + "!" for o in record["origins"]]
        for field in ("notes", "solutions", "status"):
            record[field] = [v for v in record[field] if not any(v.startswith(loc) for loc in locations)]
        for origin in record["origins"]:
            key = (origin["sheet"], origin["row"], origin["col"])
            actual = cells.get(key, {})
            if origin["url"]:
                expected = canonical(origin["url"])
                if expected not in {canonical(u) for u in cell_urls(actual)}:
                    raise ValueError(f"Bài tại {key} đã đổi vị trí/link. Hãy tải lại bản nguồn và prepare lại.")
            elif str(cell_value(actual)) != str(origin["anchor"]):
                raise ValueError(f"Nội dung tại {key} đã đổi. Hãy prepare lại để tránh gắn nhầm nhận xét.")
            for col in range(origin["start"], origin["end"] + 1):
                cell = cells.get((origin["sheet"], origin["row"], col), {})
                value = cell_value(cell)
                loc = f"{origin['sheet']}!{get_column_letter(col)}{origin['row']}"
                if isinstance(value, bool):
                    text = f"{loc}: {str(value).lower()}"
                    if text not in record["status"]:
                        record["status"].append(text)
                elif col != origin["col"] and value not in ("", None):
                    if not (isinstance(value, str) and value.startswith("=")):
                        text = f"{loc}: {value}"
                        if text not in record["notes"]:
                            record["notes"].append(text)
                if col != origin["col"]:
                    for url in cell_urls(cell):
                        text = f"{loc}: {value or ''}\n{url}"
                        if text not in record["solutions"]:
                            record["solutions"].append(text)
                if cell.get("note"):
                    text = f"{loc} [note]: {cell['note']}"
                    if text not in record["notes"]:
                        record["notes"].append(text)


def api_cell(value):
    if isinstance(value, bool):
        return {"userEnteredValue": {"boolValue": value}}
    if isinstance(value, (int, float)):
        return {"userEnteredValue": {"numberValue": value}}
    # Strings, including a leading '=', are deliberately literal user data.
    text = str(value or "")
    out = {"userEnteredValue": {"stringValue": text}}
    runs = []
    for match in re.finditer(r'https?://[^\s<>\"]+', text):
        start = len(text[:match.start()].encode("utf-16-le")) // 2
        end = len(text[:match.end()].encode("utf-16-le")) // 2
        runs.append({"startIndex": start, "format": {"link": {"uri": match[0]}}})
        if match.end() < len(text):
            runs.append({"startIndex": end, "format": {}})
    if runs:
        # Adjacent URLs can share a boundary; the later run defines that position.
        out["textFormatRuns"] = list({r["startIndex"]: r for r in runs}.values())
    return out


def live_records(payload, snapshot):
    """Resolve Excel's sanitized tab titles, then validate every live anchor."""
    records = copy.deepcopy(payload["records"])
    titles = {s["properties"]["title"] for s in snapshot["sheets"]}
    aliases = {}
    for record in records:
        for origin in record["origins"]:
            title = origin["sheet"]
            if title in titles or title in aliases:
                continue
            matches = [t for t in titles if re.sub(r'[\\/*?:\[\]]', '', t)[:31] == title]
            if len(matches) != 1:
                raise ValueError(f"Cannot uniquely resolve exported sheet title: {title}")
            aliases[title] = matches[0]
    for record in records:
        for field in ("sources", "notes", "solutions", "status"):
            record[field] = [next((actual + text[len(old):] for old, actual in aliases.items()
                                  if text.startswith(old + "!")), text) for text in record[field]]
        for origin in record["origins"]:
            origin["sheet"] = aliases.get(origin["sheet"], origin["sheet"])
    refresh_personal_fields(records, source_cells(snapshot))
    return records


def make_requests(payload, snapshot):
    records = live_records(payload, snapshot)
    cells = source_cells(snapshot)
    titles = {s["properties"]["title"] for s in snapshot["sheets"]}
    desired = ["00_Mục lục"] + CATEGORIES
    if any(title in titles for title in desired):
        raise ValueError("Một tab đích đã tồn tại. Dừng để bảo vệ chỉnh sửa của bạn; không xóa/ghi đè tab cũ.")
    next_id = max(s["properties"]["sheetId"] for s in snapshot["sheets"]) + 1
    ids = {title: next_id + n for n, title in enumerate(desired)}
    requests = []
    index = [["Nhóm kiến thức", "Kiến thức", "Bài tập", "Bài cũ", "Bổ sung", "Ghi chú"]]
    for cat in CATEGORIES:
        group = [r for r in records if r["category"] == cat]
        problems = [r for r in group if r["kind"] == "Bài tập"]
        old = sum(bool(r["origins"]) for r in problems)
        index.append([cat, sum(r["kind"] == "Kiến thức" for r in group), len(problems), old, len(problems) - old,
                      "Kiến thức trước, bài tập sau; lọc cột Loại. Bài chưa rõ độ khó nằm cuối nhóm."])
    index.extend([["Các tab gốc được giữ nguyên nhận xét, solution, note, link và công thức."],
                  ["Phần 1–5 là mức học gợi ý; CF rating dùng snapshot chính thức, không quy đổi rating OJ khác."],
                  ["Bản chuẩn bị: " + payload["prepared"]]])
    for i, title in enumerate(desired):
        group = sorted([r for r in records if r["category"] == title], key=sort_key)
        values = index if i == 0 else [HEADERS] + [table_row(r) for r in group]
        width = len(index[0]) if i == 0 else len(HEADERS)
        requests.append({"addSheet": {"properties": {"sheetId": ids[title], "title": title, "index": i,
                         "gridProperties": {"rowCount": max(len(values) + 10, 100), "columnCount": width,
                                            "frozenRowCount": 1}}}})
        requests.append({"updateCells": {"start": {"sheetId": ids[title], "rowIndex": 0, "columnIndex": 0},
                         "rows": [{"values": [api_cell(v) for v in row]} for row in values],
                         "fields": "userEnteredValue,textFormatRuns"}})
        requests.append({"repeatCell": {"range": {"sheetId": ids[title], "startRowIndex": 0, "endRowIndex": 1},
                         "cell": {"userEnteredFormat": {"backgroundColor": {"red": .09, "green": .19, "blue": .33},
                                  "textFormat": {"bold": True, "foregroundColor": {"red": 1, "green": 1, "blue": 1}}}},
                         "fields": "userEnteredFormat"}})
        requests.append({"repeatCell": {"range": {"sheetId": ids[title]},
                         "cell": {"userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "TOP"}},
                         "fields": "userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})
        requests.append({"updateDimensionProperties": {"range": {"sheetId": ids[title], "dimension": "COLUMNS", "startIndex": 0, "endIndex": width},
                         "properties": {"pixelSize": 220}, "fields": "pixelSize"}})
        if i:
            requests.append({"setBasicFilter": {"filter": {"range": {"sheetId": ids[title], "startRowIndex": 0,
                             "endRowIndex": len(values), "startColumnIndex": 0, "endColumnIndex": width}}}})
        # Clickable source anchors lead to the untouched originals, including threaded comments.
        old_ids = {s["properties"]["title"]: s["properties"]["sheetId"] for s in snapshot["sheets"]}
        if i:
            source_col = HEADERS.index("Nguồn và ô gốc")
            for row_no, record in enumerate(group, 1):
                if record["origins"]:
                    o = record["origins"][0]
                    uri = f"https://docs.google.com/spreadsheets/d/{payload['spreadsheet_id']}/edit#gid={old_ids[o['sheet']]}&range={o['row']}:{o['row']}"
                    requests.append({"repeatCell": {"range": {"sheetId": ids[title], "startRowIndex": row_no,
                                     "endRowIndex": row_no + 1, "startColumnIndex": source_col, "endColumnIndex": source_col + 1},
                                     "cell": {"userEnteredFormat": {"textFormat": {"link": {"uri": uri}}}},
                                     "fields": "userEnteredFormat.textFormat.link"}})
    return requests, ids, cells


def publish_plan(path, out):
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if payload["spreadsheet_id"] != "1YFx9kPEHf_OJk3snWNTh-OHWhbZpWEXorI7rlCzEm_o":
        raise ValueError("Unexpected target spreadsheet")
    session = get_session()
    sid = payload["spreadsheet_id"]
    snapshot = read_sheet(session, sid)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup = Path(out) / ("live_before_" + stamp + ".json")
    backup.write_text(json.dumps(snapshot, ensure_ascii=False), encoding="utf-8")
    requests, ids, before = make_requests(payload, snapshot)
    # Retain the exact submitted cells to audit refreshed notes and source links.
    (Path(out) / "published_requests.json").write_text(json.dumps({"requests": requests}, ensure_ascii=False), encoding="utf-8")
    # One atomic batch. Never auto-retry an ambiguous write response.
    response = session.post(f"https://sheets.googleapis.com/v4/spreadsheets/{sid}:batchUpdate",
                            json={"requests": requests}, timeout=120)
    if not response.ok:
        raise RuntimeError(f"Google Sheets HTTP {response.status_code}: {response.text}")
    response.raise_for_status()
    (Path(out) / "published_response.json").write_text(json.dumps(response.json(), ensure_ascii=False), encoding="utf-8")
    after_snapshot = read_sheet(session, sid)
    (Path(out) / "live_after.json").write_text(json.dumps(after_snapshot, ensure_ascii=False), encoding="utf-8")
    after = source_cells(after_snapshot)
    authored = lambda c: {k: c[k] for k in ("userEnteredValue", "userEnteredFormat", "dataValidation", "note", "textFormatRuns") if k in c}
    changed = [key for key, value in before.items() if authored(after.get(key, {})) != authored(value)]
    created_titles = {s["properties"]["sheetId"]: s["properties"]["title"] for s in after_snapshot["sheets"]}
    mismatches = []
    checked = 0
    for request in requests:
        update = request.get("updateCells")
        if not update:
            continue
        title = created_titles[update["start"]["sheetId"]]
        for row, data in enumerate(update["rows"], 1):
            for col, expected in enumerate(data["values"], 1):
                checked += 1
                actual = after.get((title, row, col), {})
                if cell_value(actual) != cell_value(expected):
                    mismatches.append((title, row, col))
    report = {"spreadsheet_id": sid, "categories": ids, "original_cells_checked": len(before),
              "changed_original_cells": [list(key) for key in changed], "backup": str(backup),
              "published_cells_checked": checked, "published_cell_mismatches": mismatches}
    (Path(out) / "published.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if changed:
        raise RuntimeError("Các tab mới đã tạo; ô gốc thay đổi trong lúc chạy. Không có lệnh ghi vào tab gốc; cần đối chiếu thay đổi đồng thời.")
    if mismatches:
        raise RuntimeError("Published cells differ from the submitted data; inspect published.json before any retry.")
    print(json.dumps(report, ensure_ascii=False, indent=2))
