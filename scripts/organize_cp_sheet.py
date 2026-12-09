"""Prepare nine CP categories and publish additively, preserving source sheets.

python scripts/organize_cp_sheet.py prepare
python scripts/organize_cp_sheet.py publish
Publishing needs configured Google credentials with edit access to the target.
"""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import re
import shutil
import sys
import unicodedata
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
SID = "1YFx9kPEHf_OJk3snWNTh-OHWhbZpWEXorI7rlCzEm_o"
OUT = ROOT / "data/sheet_reorganization"
CATEGORIES = ["Brute Force", "DP - Greedy", "Data Structure", "Graph - Tree",
              "Adhoc - Mathematic", "String", "Geometry",
              "Interactive - Output-only - Communicative", "Thể loại khác"]
EXCEL_TITLES = {c: c for c in CATEGORIES}
EXCEL_TITLES[CATEGORIES[7]] = "Interactive - Output - Comm"
HEADERS = ["Loại", "Tên bài / kiến thức", "Link", "Chuyên đề / kỹ thuật", "Mức học gợi ý",
           "CF rating (snapshot)", "Độ khó ghi ở nguồn", "Trạng thái của bạn",
           "Nhận xét / ghi chú của bạn", "Solution / link kèm theo của bạn",
           "Gợi ý luyện / mô tả", "Nguồn và ô gốc", "Nhóm liên quan", "Cần xem lại", "ID"]


def plain(value):
    text = unicodedata.normalize("NFD", str(value)).lower().replace("đ", "d")
    return "".join(c for c in text if not unicodedata.combining(c))


def canonical(url):
    url = str(url or "").strip()
    if not url.startswith(("https://", "http://")):
        return ""
    p = urlparse(url)
    host = p.netloc.lower().removeprefix("www.")
    path = p.path.rstrip("/")
    if host.endswith("codeforces.com"):
        m = re.fullmatch(r"/(?:problemset/problem|contest)/(\d+)/(?:problem/)?([A-Za-z]\d*)", path)
        if m:
            return f"https://codeforces.com/problemset/problem/{m[1]}/{m[2].upper()}"
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
             if not k.startswith("utm_") and k not in {"fbclid", "lang", "locale", "isFullScreen"}]
    return urlunparse(("https", host, path, "", urlencode(sorted(query)), ""))


def is_problem(url):
    p = urlparse(canonical(url))
    return bool(re.search(r"/(?:problemset/problem|problem|problems|tasks|task|challenges)/", p.path)
                or (p.netloc.endswith("usaco.org") and "cpid=" in p.query)
                or (p.netloc in {"onlinejudge.org", "lightoj.com"} and "problem" in url))


def cf_key(url):
    m = re.fullmatch(r"https://codeforces.com/problemset/problem/(\d+)/([A-Z]\d*)", canonical(url))
    return f"CF-{m[1]}{m[2]}" if m else ""




PROBLEM_EXPLICIT_CATEGORIES = {
    # 54 previously unclassified exercises from 'Thể loại khác'
    "https://codeforces.com/problemset/problem/158/A": (CATEGORIES[0], ["Adhoc - Mathematic"]),
    "https://cses.fi/problemset/task/1083": (CATEGORIES[4], ["Brute Force"]),
    "https://cses.fi/problemset/task/1069": (CATEGORIES[5], ["Brute Force"]),
    "https://cses.fi/problemset/task/1068": (CATEGORIES[4], ["Brute Force"]),
    "https://codeforces.com/group/nmC9tLKKuf/contest/565524/problem/C": (CATEGORIES[0], ["DP - Greedy"]),
    "https://oj.vnoi.info/problem/vopig": (CATEGORIES[1], ["Adhoc - Mathematic"]),
    "https://marisaoj.com/problem/591": (CATEGORIES[1], []),
    "https://oj.vnoi.info/problem/coci1920_r1_dzumbus": (CATEGORIES[1], ["Graph - Tree"]),
    "https://atcoder.jp/contests/abc172/tasks/abc172_e": (CATEGORIES[4], []),
    "https://codeforces.com/group/nmC9tLKKuf/contest/555960/problem/B": (CATEGORIES[1], []),
    "https://codeforces.com/group/qBfLcCMfjQ/contest/543794/problem/C": (CATEGORIES[2], []),
    "https://codeforces.com/gym/105262/problem/G": (CATEGORIES[5], []),
    "https://codeforces.com/gym/487590/problem/I": (CATEGORIES[2], []),
    "https://lqdoj.edu.vn/problem/23pttabgame": (CATEGORIES[1], ["Adhoc - Mathematic"]),
    "https://lqdoj.edu.vn/problem/boat": (CATEGORIES[1], ["Adhoc - Mathematic"]),
    "https://lqdoj.edu.vn/problem/olp4ck1c2b": (CATEGORIES[1], ["Data Structure"]),
    "https://lqdoj.edu.vn/problem/olp4ck1d2c": (CATEGORIES[1], ["Adhoc - Mathematic"]),
    "https://marisaoj.com/problem/118": (CATEGORIES[1], []),
    "https://marisaoj.com/problem/177": (CATEGORIES[3], []),
    "https://oj.chuyentin.pro/problem/q_chand": (CATEGORIES[4], []),
    "https://oj.chuyentin.pro/problem/q_pertree": (CATEGORIES[2], ["Graph - Tree"]),
    "https://oj.chuyentin.pro/problem/q_smgame": (CATEGORIES[4], []),
    "https://oj.vnoi.info/problem/backtrack_g": (CATEGORIES[0], []),
    "https://oj.vnoi.info/problem/bedao_oi6_b": (CATEGORIES[4], ["Data Structure"]),
    "https://oj.vnoi.info/problem/cf_edu1f": (CATEGORIES[5], []),
    "https://oj.vnoi.info/problem/coci2021_r6_index": (CATEGORIES[2], []),
    "https://oj.vnoi.info/problem/cutseg": (CATEGORIES[1], []),
    "https://oj.vnoi.info/problem/fc085_growing": (CATEGORIES[1], ["Data Structure"]),
    "https://oj.vnoi.info/problem/jupi": (CATEGORIES[2], ["String"]),
    "https://oj.vnoi.info/problem/lehoi": (CATEGORIES[3], []),
    "https://oj.vnoi.info/problem/mtele": (CATEGORIES[1], ["Graph - Tree"]),
    "https://oj.vnoi.info/problem/nktrio": (CATEGORIES[3], []),
    "https://oj.vnoi.info/problem/olp_ct21_detectf12": (CATEGORIES[3], []),
    "https://oj.vnoi.info/problem/pvh5_e": (CATEGORIES[1], ["Data Structure"]),
    "https://oj.vnoi.info/problem/safenet2": (CATEGORIES[3], []),
    "https://oj.vnoi.info/problem/segtree_itds2": (CATEGORIES[2], []),
    "https://oj.vnoi.info/problem/sqrt_b": (CATEGORIES[2], []),
    "https://oj.vnoi.info/problem/sqrt_e": (CATEGORIES[2], []),
    "https://oj.vnoi.info/problem/vmtree": (CATEGORIES[3], []),
    "https://oj.vnoi.info/problem/vmunch": (CATEGORIES[3], ["Brute Force"]),
    "https://oj.vnoi.info/problem/vodoncay": (CATEGORIES[1], ["Data Structure"]),
    "https://oj.vnoi.info/problem/voi21_bonus": (CATEGORIES[1], []),
    "https://oj.vnoi.info/problem/voi21_teamup": (CATEGORIES[3], []),
    "https://oj.vnoi.info/problem/zabava": (CATEGORIES[1], []),
    "https://sqrtoj.edu.vn/problem/006a": (CATEGORIES[1], []),
    "https://usaco.org/index.php?cpid=972&page=viewproblem2": (CATEGORIES[1], ["Graph - Tree"]),
    "https://marisaoj.com/problem/603": (CATEGORIES[1], []),
    "https://oj.vnoi.info/problem/match2": (CATEGORIES[3], []),
    "https://codeforces.com/group/qBfLcCMfjQ/contest/539345/problem/E": (CATEGORIES[2], []),
    "https://lqdoj.edu.vn/problem/pvhoi4i": (CATEGORIES[4], []),
    "https://lqdoj.edu.vn/problem/pvhoi4ii": (CATEGORIES[1], ["String"]),
    "https://oj.vnoi.info/problem/pvh5_c": (CATEGORIES[1], []),
    "https://cses.fi/problemset/task/1669": (CATEGORIES[3], []),
    "https://oj.vnoi.info/problem/vmwtree": (CATEGORIES[3], []),
}

KNOWLEDGE_EXPLICIT_CATEGORIES = {
    "D&C": (CATEGORIES[0], ["DP - Greedy"]),
}

def classify(text):
    """Prefer specific techniques; never infer a topic from an entire URL."""
    t = plain(re.sub(r"https?://\S+", "", text))
    rules = [
        (CATEGORIES[7], r"\binteractive\b|output.only|communicativ|tuong tac|giao tiep voi judge"),
        (CATEGORIES[1], r"\bdp\b|qhd|quy hoach dong|knapsack|balo|\blis\b|\blcs\b|\blics\b|kadane|fibo.*trace|edit distance|sos|digit|cht|convex hull trick|li.?chao|slope trick|alien|knuth|divide.and.conquer optimization|monge|smawk|de quy co nho|greedy|tham lam"),
        (CATEGORIES[5], r"chuoi|\bxau\b|\bstring|kmp|suffix|aho|manacher|eertree|palindrom|z.function|z-algo|hashing|hash chuoi|trie chu|tien to.*chu"),
        (CATEGORIES[6], r"geometry|hinh hoc|hinh chu nhat|tam giac|da giac|hinh binh hanh|hinh tron|hinh hop|vector|toa do|luong giac|dien tich|chu vi|the tich|bao loi|convex hull|rotating|sweep.?line|duong quet|minkowski|delaunay|voronoi|simpson|half.plane|closest.*pair|xoay hinh|ccw"),
        (CATEGORIES[3], r"\bbfs\b|\bdfs\b|lca|hld|heavy.light|centroid|sack|reroot|khop|tim cau|bridge|tarjan|scc|dijkstra|shortest path|floyd|bellman|kruskal|boruvka|prim\b|mst\b|topo|dag\b|matching|cap ghep|luong|flow|min.cut|mcmf|circulation|hungarian|blossom|hamilton|dinic|dinitz|euler.*(?:tour|chu trinh)|chu trinh euler|eulerian|2.?sat|mo tren cay|nang nhe|thanh phan lien thong|lien thong dong|flood|cactus|dominator|matroid"),
        (CATEGORIES[2], r"data structure|cau truc du lieu|ctdl|segment|segtree|\bst\b|\bit\b|\bbit\b|bitset|fenwick|sparse|rmq|chia can|sqrt|\bmo\b|dsu|disjoint|rollback|persistent|trie|treap|splay|wavelet|stack|queue|deque|heap|set\b|map\b|hash table|bang bam|prefix|tien to|mang hieu|mang cong don|block|nhay|jump|nhe/nang|nang/nhe|buffer|rebuild|nen toa do|roi rac|cung thuong|chia chuoi ngan/dai|chia tham so|chia doi tuong|chia theo thoi gian|cdq|overall binary search|parallel binary search|offline bang sap xep|dai so cua truy van|dem tan suat"),
        (CATEGORIES[3], r"graph|\bcay\b|\btree\b|do thi"),
        (CATEGORIES[0], r"brute|vet can|quay lui|backtrack|meet.in.the.middle|chia doi tap|branch.and.bound|sinh tap con|sinh hoan vi|ki thuat duyet|ky thuat duyet|\bduyet\b|mo phong"),
        (CATEGORIES[4], r"math|toan|so hoc|adhoc|ad.hoc|nhan xet|observation|constructive|game|tro choi|nim\b|grundy|so tu nhien|so nguyen|so thuc|so huu|so doi|am va duong|gia tri tuyet doi|bien,|hang so|phep tinh|cong, tru|phan so|thap phan|ti so|phan tram|don vi do|uoc|boi|chia het|nguyen to|gcd|lcm|euclid|luy thua|can bac|can nguyen|chinh phuong|da thuc|hang dang|phuong trinh|bat dang|bat phuong|ti le|ham so|tap hop|menh de|logic|logarit|day so|cap so|giai thua|quy tac cong|hoan vi|chinh hop|to hop|newton|xac suat|xac xuat|ky vong|thong ke|dao ham|gioi han|tich phan|floor|ceil|chia nguyen|chia co du|modulo|dong du|nhi phan va|phep toan bit|tong thuong|chung minh|bat bien|dirichlet|ma tran|matrix|gauss|xor basis|mobius|miller|pollard|discrete|bsgs|fft|ntt|fwht|ham sinh|fps|lagrange|berlekamp|kitamasa|burnside|polya|numtheo"),
    ]
    hits = [c for c, pattern in rules if re.search(pattern, t)]
    if re.search(r"number theory|combinatoric|probabilit|expected value|inclusion|bao ham|sang |eratosthenes|euler phi|dai so tuyen tinh|convolution|tich chap|fourier|stirling|dem co ban", t):
        hits.append(CATEGORIES[4])
    if re.search(r"binary search|ternary search|tim kiem nhi phan|two pointers|sliding window|hai con tro|cua so truot|sap xep|sorting", t):
        hits.append(CATEGORIES[2])
    return (hits[0], list(dict.fromkeys(hits[1:]))) if hits else (CATEGORIES[8], [])


def serial(value):
    return value.isoformat() if isinstance(value, (datetime, date)) else value


def cell_url(cell):
    if cell.hyperlink:
        return cell.hyperlink.target or ""
    if isinstance(cell.value, str):
        if cell.value.startswith("=HYPERLINK("):
            m = re.search(r'"(https?://[^\"]+)"', cell.value)
            if m:
                return m[1]
        if cell.value.strip().startswith(("https://", "http://")):
            return cell.value.strip()
    return ""


def row_origin(sheet, row, anchor, start=1, end=6):
    cells = []
    for col in range(start, min(end, sheet.max_column) + 1):
        c = sheet.cell(row, col)
        if c.value is not None or c.hyperlink or c.comment:
            cells.append({"col": col, "v": serial(c.value), "url": cell_url(c),
                          "note": c.comment.text if c.comment else ""})
    a = sheet.cell(row, anchor)
    return {"sheet": sheet.title, "row": row, "col": anchor,
            "anchor": serial(a.value), "url": cell_url(a), "cells": cells,
            "start": start, "end": min(end, sheet.max_column)}


def blank_record(kind, name, url="", topic="", level=None, source=""):
    canon = canonical(url)
    if canon in PROBLEM_EXPLICIT_CATEGORIES:
        cat, related = PROBLEM_EXPLICIT_CATEGORIES[canon]
    elif name.strip() in KNOWLEDGE_EXPLICIT_CATEGORIES:
        cat, related = KNOWLEDGE_EXPLICIT_CATEGORIES[name.strip()]
    else:
        cat, related = classify(topic.strip() or name)
        if cat == CATEGORIES[8]:
            cat, related = classify(name)
    return dict(kind=kind, name=name.strip(), url=canonical(url), topic=topic,
                category=cat, related=related, level=level, rating=None,
                native=[], status=[], notes=[], solutions=[], description=[],
                sources=[source] if source else [], origins=[], review=[])


def unique_extend(a, values):
    a.extend(v for v in values if v and v not in a)


def merge(records):
    result = {}
    for r in records:
        # Preserve entries without a reliable URL, rather than guessing their identity.
        key = (r["kind"], r["url"] or (plain(r["name"]) + "|" + "|".join(r["sources"])))
        if key not in result:
            result[key] = copy.deepcopy(r)
            continue
        keep = result[key]
        if keep["name"] != r["name"] and not r["name"].startswith("http"):
            unique_extend(keep["description"], ["Tên khác ghi ở nguồn: " + r["name"]])
        for field in ("native", "status", "notes", "solutions", "description", "sources", "origins", "review", "related"):
            unique_extend(keep[field], r[field])
        if keep["category"] == CATEGORIES[8] and r["category"] != CATEGORIES[8]:
            keep["category"] = r["category"]
        elif r["category"] != keep["category"] and r["category"] != CATEGORIES[8]:
            unique_extend(keep["related"], [r["category"]])
        if r["topic"] and r["topic"] not in keep["topic"]:
            keep["topic"] = " | ".join(filter(None, [keep["topic"], r["topic"]]))
        if r["rating"] is not None:
            keep["rating"] = r["rating"]
        if keep["level"] is None:
            keep["level"] = r["level"]
        if keep["name"].startswith("http") or keep["name"] == keep["url"]:
            keep["name"] = r["name"]
    return list(result.values())


def enrich_origin(r, origin, anchor_col):
    r["origins"].append(origin)
    location = f"{origin['sheet']}!{get_column_letter(anchor_col)}{origin['row']}"
    r["sources"].append(location)
    for c in origin["cells"]:
        loc = f"{origin['sheet']}!{get_column_letter(c['col'])}{origin['row']}"
        v = c["v"]
        if isinstance(v, bool):
            r["status"].append(f"{loc}: {str(v).lower()}")
        elif c["col"] != anchor_col and v not in (None, ""):
            if not (isinstance(v, str) and v.startswith("=")):
                r["notes"].append(f"{loc}: {v}")
        if c["url"] and c["col"] != anchor_col:
            r["solutions"].append(f"{loc}: {v or ''}\n{c['url']}")
        if c["note"]:
            r["notes"].append(f"{loc} [note]: {c['note']}")


def original_records(path):
    w = openpyxl.load_workbook(path, data_only=False)
    records = []
    for sheet in w:
        inherited = ""
        for cells in sheet:
            row = cells[0].row
            if sheet.title == "Danh sách Thuật toán":
                if row <= 3:
                    continue
                title = str(sheet.cell(row, 2).value or "").strip()
                if title:
                    inherited = title
                    r = blank_record("Kiến thức", title, cell_url(sheet.cell(row, 5)), title,
                                     source="Google Sheet hiện có")
                    r["native"] = [str(sheet.cell(row, 4).value)] if sheet.cell(row, 4).value else []
                    enrich_origin(r, row_origin(sheet, row, 2, 1, 5), 2)
                    records.append(r)
                problem = sheet.cell(row, 3)
                if problem.value and str(problem.value).strip() not in {"Topic", "CSES + VNOJ", "DP contest + DP Anh Sơn", "Chia căn anh Sơn"}:
                    r = blank_record("Bài tập" if is_problem(cell_url(problem)) else "Tài liệu",
                                     str(problem.value), cell_url(problem), inherited, source="Google Sheet hiện có")
                    r["native"] = [str(sheet.cell(row, 4).value)] if sheet.cell(row, 4).value else []
                    enrich_origin(r, row_origin(sheet, row, 3, 1, 5), 3)
                    records.append(r)
            elif sheet.title == "Template  Contest" and row > 1:
                for col, end, kind in [(1, 2, "Tài liệu"), (4, 6, "Contest")]:
                    c = sheet.cell(row, col)
                    if c.value or c.hyperlink:
                        r = blank_record(kind, str(c.value or cell_url(c)), cell_url(c), str(c.value or ""),
                                         source="Google Sheet hiện có")
                        enrich_origin(r, row_origin(sheet, row, col, col, end), col)
                        records.append(r)
            elif sheet.title in {"TODOLIST", "Làm đề", "No Type"} and row > 1:
                columns = [2, 5] if sheet.title == "TODOLIST" else [1] if sheet.title == "Làm đề" else [2]
                found = False
                for col in columns:
                    c = sheet.cell(row, col)
                    v = str(c.value or "").strip()
                    if not v or plain(v) in {"problem", "prob", "date", "topic"}:
                        continue
                    url = cell_url(c)
                    if col == 5 and not is_problem(url):
                        continue
                    # A bare, exact CF code is enough to look up an official problem.
                    if not url and re.fullmatch(r"\d{1,4}[A-Fa-f]\d?", v):
                        m = re.fullmatch(r"(\d+)([A-Za-z]\d?)", v)
                        url = f"https://codeforces.com/problemset/problem/{m[1]}/{m[2].upper()}"
                    if sheet.title == "Làm đề":
                        topic = str(sheet.cell(row, 2).value or "")
                        origin = row_origin(sheet, row, col, 1, 3)
                    elif sheet.title == "TODOLIST":
                        topic = ""
                        origin = row_origin(sheet, row, col, 1 if col == 2 else 5, 4 if col == 2 else 6)
                    else:
                        topic = " ".join(str(sheet.cell(row, c2).value or "") for c2 in (3, 4)
                                         if not isinstance(sheet.cell(row, c2).value, bool))
                        origin = row_origin(sheet, row, col)
                    kind = "Bài tập" if is_problem(url) or not url else "Tài liệu"
                    r = blank_record(kind, v, url, topic, source="Google Sheet hiện có")
                    native = sheet.cell(row, 3).value if sheet.title == "No Type" else sheet.cell(row, 3).value if sheet.title == "Làm đề" else None
                    if native is not None and (isinstance(native, (int, float)) and not isinstance(native, bool)
                                               or plain(native).strip() in {"easy", "medium", "hard"}):
                        r["native"].append(str(native))
                    if not url and re.search(r"tarjan|lcs|knapsack|fibo", plain(v)):
                        r["kind"] = "Kiến thức"
                    enrich_origin(r, origin, col)
                    records.append(r)
                    found = True
                if sheet.title == "No Type" and not found:
                    for col in (4, 5):
                        d = sheet.cell(row, col)
                        if isinstance(d.value, str) and not d.value.startswith("=") and plain(d.value) not in {"note", "type", "topic"}:
                            r = blank_record("Kiến thức", d.value, cell_url(d), d.value, source="Google Sheet hiện có")
                            enrich_origin(r, row_origin(sheet, row, col), col)
                            records.append(r)
            elif sheet.title == "Note" and row > 1:
                # Columns A/B are the user's unlearned/not-yet-solid topic lists.
                # The unrelated goal/account statistics to the right stay in the original tab.
                for col in (1, 2):
                    c = sheet.cell(row, col)
                    if isinstance(c.value, str) and c.value.strip():
                        r = blank_record("Kiến thức", c.value.strip(), topic=c.value.strip(), source="Google Sheet hiện có")
                        r["status"] = [str(sheet.cell(1, col).value or "")]
                        enrich_origin(r, row_origin(sheet, row, col, col, col), col)
                        records.append(r)
    w.close()
    return records


def csv_records():
    records = []
    for filename in ("master_curated_problems.csv", "CP_Sample_Problems.csv"):
        with (ROOT / filename).open(encoding="utf-8-sig", newline="") as stream:
            for n, row in enumerate(csv.DictReader(stream), 2):
                name = row.get("Problem_Name", row.get("Tên bài", ""))
                topic = row.get("Topic", row.get("Chuyên đề", ""))
                tech = row.get("Key_Techniques", row.get("Trọng tâm áp dụng", ""))
                r = blank_record("Bài tập", name, row["URL"], topic + ": " + tech, source=f"{filename}:{n}")
                raw_rating = row.get("Difficulty_Rating", row.get("CF Rating", ""))
                if raw_rating:
                    r["rating"] = int(float(raw_rating))
                tier = re.search(r"Tier (\d)", row.get("Tier", ""))
                if tier:
                    r["level"] = int(tier[1]) + 1
                r["description"] = list(filter(None, [row.get("Pedagogical_Recommendation", tech)]))
                for field in ("Takeaway", "Ghi chú / bài học"):
                    if row.get(field):
                        r["notes"].append(f"{filename}:{n}: {row[field]}")
                if row.get("Editorial_URL"):
                    r["description"].append("Editorial đã đối chiếu: " + row["Editorial_URL"])
                status = row.get("Status", row.get("Trạng thái"))
                if status and status not in {"Not started", "Chưa làm"}:
                    r["status"].append(str(status))
                records.append(r)
    # Read the editable workbooks too; their notes can be newer than CSV exports.
    for filename in ("master_curated_problems.xlsx", "CP_Learning_Notes.xlsx"):
        w = openpyxl.load_workbook(ROOT / filename, read_only=True, data_only=False)
        sheet = w["Practice_Log"]
        rows = sheet.iter_rows(values_only=True)
        headers = next(rows)
        for n, values in enumerate(rows, 2):
            row = dict(zip(headers, values))
            url = row.get("URL")
            if not url:
                continue
            name = str(row.get("Problem Name", row.get("Tên bài", url)))
            topic = str(row.get("Chuyên đề", ""))
            r = blank_record("Bài tập", name, url, topic, source=f"{filename}/Practice_Log:{n}")
            for k, v in row.items():
                if v not in (None, "", "Not started", "Chưa làm") and k in {
                    "Takeaway", "Ghi chú / bài học", "Attempt_Date", "Minutes", "Hints_Used", "Next_Review",
                    "Ngày làm", "Ngày làm lại", "Phút làm", "Mức gợi ý"}:
                    r["notes"].append(f"{filename}/Practice_Log:{n} — {k}: {serial(v)}")
            status = row.get("Status", row.get("Trạng thái"))
            if status and status not in {"Not started", "Chưa làm"}:
                r["status"].append(str(status))
            records.append(r)
        if "Topic_Notes" in w.sheetnames:
            rows = w["Topic_Notes"].iter_rows(values_only=True)
            headers = next(rows)
            for n, values in enumerate(rows, 2):
                row = dict(zip(headers, values))
                notes = [f"{k}: {serial(v)}" for k, v in row.items()
                         if v not in (None, "", "Chưa học") and k not in {"Topic_ID", "Chuyên đề", "Mức", "Trạng thái"}]
                status = row.get("Trạng thái")
                if notes or status not in (None, "", "Chưa học"):
                    name = row.get("Chuyên đề", row.get("Topic", "Ghi chú kiến thức"))
                    r = blank_record("Kiến thức", str(name), topic=str(name), source=f"{filename}/Topic_Notes:{n}")
                    r["notes"] = notes
                    if status:
                        r["status"] = [str(status)]
                    records.append(r)
        w.close()
    return records


def knowledge_records():
    records = []
    part = 1
    section = ""
    for n, line in enumerate((ROOT / "CP_Knowledge_Roadmap.md").read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## Phần "):
            part = int(re.search(r"Phần (\d)", line)[1])
        if line.startswith("### "):
            section = line[4:]
        m = re.match(r"- \[([ xX])\] \*\*(.+?)\*\* — (.+)", line)
        if not m:
            continue
        r = blank_record("Kiến thức", m[2], topic=m[2], level=part,
                         source=f"CP_Knowledge_Roadmap.md:{n}")
        r["description"] = [m[3]]
        if part == 1:
            r["category"] = CATEGORIES[6] if re.search(r"hinh hoc|hinh tron|vector|toa do|luong giac|chu vi", plain(m[2])) else CATEGORIES[4]
        if m[1].lower() == "x":
            r["status"] = ["Đã đánh dấu học"]
        r["topic"] = section + " — " + m[2]
        records.append(r)
    for name, desc, cat in [
        ("Interactive", "Hỏi/đáp với judge; flush, giới hạn truy vấn và dừng khi judge báo lỗi.", 7),
        ("Output-only", "Tạo tệp đáp án cho bộ input cho sẵn; tối ưu chất lượng theo cách chấm của đề.", 7),
        ("Communicative", "Giao tiếp theo giao thức của đề, có thể qua grader hoặc thư viện được cung cấp.", 7),
        ("Constructive", "Xây dựng một cấu hình và chứng minh thỏa các yêu cầu.", 4),
        ("Đếm đóng góp", "Tính phần đóng góp của từng phần tử/cặp rồi cộng lại.", 4),
    ]:
        r = blank_record("Kiến thức", name, topic=name, source="Bổ sung theo nhóm kiến thức yêu cầu")
        r["category"], r["level"], r["description"] = CATEGORIES[cat], 3, [desc]
        records.append(r)
    return records


def load_catalog():
    path = ROOT / ".tmp/study_reference_catalog.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return json.loads((ROOT / "data/study_problem_sources.json").read_text(encoding="utf-8"))["problems"]


def apply_metadata(records, catalog):
    by_url = {canonical(v["url"]): v for v in catalog.values() if v.get("url")}
    for r in records:
        meta = by_url.get(r["url"], {})
        if meta:
            tags = meta.get("tags", [])
            if r["kind"] == "Bài tập" and cf_key(r["url"]):
                if "interactive" in tags:
                    r["category"] = CATEGORIES[7]
                elif r["category"] == CATEGORIES[7]:
                    # The older catalogue combined Interactive & Constructive.
                    # A constructive task is not an interactive task.
                    topic = re.sub(r"interactive|communication", "", r["topic"], flags=re.I)
                    r["category"], r["related"] = classify(topic + " " + r["name"])
                tag_cat, tag_related = classify(" ".join(tags))
                unique_extend(r["related"], [tag_cat] + tag_related if tag_cat != CATEGORIES[8] else [])
            if r["kind"] == "Bài tập":
                old_name = r["name"]
                r["name"] = meta.get("name", old_name)
                if old_name != r["name"] and not old_name.startswith("http"):
                    unique_extend(r["description"], ["Tên ghi ở nguồn: " + old_name])
            if cf_key(r["url"]) and meta.get("rating"):
                r["rating"] = meta["rating"]
            if r["url"] in PROBLEM_EXPLICIT_CATEGORIES:
                r["category"], r["related"] = PROBLEM_EXPLICIT_CATEGORIES[r["url"]]
            elif r["name"].strip() in KNOWLEDGE_EXPLICIT_CATEGORIES:
                r["category"], r["related"] = KNOWLEDGE_EXPLICIT_CATEGORIES[r["name"].strip()]
            elif r["category"] == CATEGORIES[8]:
                r["category"], r["related"] = classify(" ".join(meta.get("tags", [])))
            if meta.get("checked"):
                unique_extend(r["description"], ["Metadata đối chiếu: " + meta["checked"]])
        if r["rating"] is not None:
            r["level"] = 2 if r["rating"] <= 1500 else 3 if r["rating"] <= 1800 else 4 if r["rating"] <= 2300 else 5
        if r["category"] == CATEGORIES[8]:
            r["review"].append("Chưa đủ dữ liệu để chọn nhóm cụ thể")
        if r["kind"] == "Bài tập" and r["rating"] is None and r["level"] is None:
            r["review"].append("Chưa có mức khó đáng tin cậy; xếp cuối nhóm")
        if r["kind"] == "Bài tập" and not r["url"]:
            r["review"].append("Tên bài chưa có link; giữ nguyên để bổ sung")
        r["related"] = [c for c in dict.fromkeys(r["related"]) if c != r["category"]]
        r["id"] = hashlib.sha256((r["kind"] + "|" + (r["url"] or "|".join(r["sources"])) + "|" + r["name"]).encode()).hexdigest()[:16]


def sort_key(r):
    return ({"Kiến thức": 0, "Tài liệu": 1, "Bài tập": 2, "Contest": 3}.get(r["kind"], 4),
            r["level"] if r["level"] is not None else 99,
            r["rating"] if r["rating"] is not None else 99999, plain(r["name"]))


def table_row(r):
    return [r["kind"], r["name"], r["url"], r["topic"], f"Phần {r['level']}" if r["level"] else "",
            r["rating"] if r["rating"] is not None else "", "\n".join(r["native"]),
            "\n".join(r["status"]), "\n".join(r["notes"]), "\n".join(r["solutions"]),
            "\n".join(r["description"]), "\n".join(r["sources"]), " | ".join(r["related"]),
            "\n".join(r["review"]), r["id"]]


def write_workbook(source, records):
    w = openpyxl.load_workbook(source)
    original = list(w.worksheets)
    index = w.create_sheet("00_Mục lục", 0)
    index.append(["Nhóm kiến thức", "Kiến thức", "Bài tập", "Tài liệu / contest", "Bài cũ", "Bổ sung"])
    for i, cat in enumerate(CATEGORIES, 1):
        group = sorted([r for r in records if r["category"] == cat], key=sort_key)
        sheet = w.create_sheet(EXCEL_TITLES[cat], i)
        sheet.append(HEADERS)
        for r in group:
            sheet.append(table_row(r))
            cell = sheet.cell(sheet.max_row, 3)
            if r["url"]:
                cell.hyperlink = r["url"]
                cell.style = "Hyperlink"
        sheet.freeze_panes = "D2"
        sheet.auto_filter.ref = sheet.dimensions
        for c in sheet[1]:
            c.fill = PatternFill("solid", fgColor="183153")
            c.font = Font(color="FFFFFF", bold=True)
        for row in sheet.iter_rows(min_row=2):
            for cell in row:
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    cell.data_type = "s"
                cell.alignment = Alignment(vertical="top", wrap_text=True)
            sheet.row_dimensions[row[0].row].height = 60
        for col, width in enumerate([16, 43, 55, 55, 15, 16, 20, 30, 70, 70, 65, 65, 32, 46, 20], 1):
            sheet.column_dimensions[get_column_letter(col)].width = width
        counts = Counter(r["kind"] for r in group)
        existing = sum(r["kind"] == "Bài tập" and bool(r["origins"]) for r in group)
        index.append([cat, counts["Kiến thức"], counts["Bài tập"], counts["Tài liệu"] + counts["Contest"], existing, counts["Bài tập"] - existing])
        index.cell(i + 1, 1).hyperlink = f"#'{sheet.title}'!A1"
    index.append([])
    index.append(["Mỗi nhóm có kiến thức ở đầu và bài tập sau đó; dùng bộ lọc cột Loại."])
    index.append(["CF rating là số liệu chính thức theo snapshot; Phần 1–5 là mức học gợi ý."])
    index.append(["Các tab cũ được giữ nguyên phía sau để đối chiếu nhận xét, solution, công thức và link."])
    index.append(["Tab Interactive được rút ngắn tên trong Excel do giới hạn 31 ký tự; Google Sheets dùng đầy đủ tên."])
    for s in original:
        index.append(["Tab gốc: " + s.title])
        index.cell(index.max_row, 1).hyperlink = f"#'{s.title}'!A1"
    index.column_dimensions["A"].width = 100
    w.save(OUT / "CP_9_Nhom_Kien_Thuc.xlsx")
    w.close()


def prepare(source):
    OUT.mkdir(parents=True, exist_ok=True)
    backup = OUT / "Google_Sheet_Goc_2026-10-21.xlsx"
    if not backup.exists():
        shutil.copyfile(source, backup)
    old = original_records(source)
    records = merge(old + csv_records() + knowledge_records())
    apply_metadata(records, load_catalog())
    # Group context on the original knowledge sheet is stronger than an ambiguous
    # short tag; merging preserves that information and all source notes.
    records.sort(key=lambda r: (CATEGORIES.index(r["category"]), sort_key(r)))
    payload = dict(spreadsheet_id=SID, prepared="2026-10-21", categories=CATEGORIES,
                   headers=HEADERS, records=records,
                   source_sha256=hashlib.sha256(Path(source).read_bytes()).hexdigest())
    (OUT / "plan.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    write_workbook(source, records)
    with (OUT / "CP_9_Nhom_Kien_Thuc.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["Nhóm chính"] + HEADERS)
        writer.writerows([[r["category"]] + table_row(r) for r in records])
    summary = {c: dict(Counter(r["kind"] for r in records if r["category"] == c)) for c in CATEGORIES}
    summary["_totals"] = dict(original_occurrences=sum(r["kind"] == "Bài tập" for r in old),
                              original_unique=sum(r["kind"] == "Bài tập" and bool(r["origins"]) for r in records),
                              added_problems=sum(r["kind"] == "Bài tập" and not r["origins"] for r in records),
                              records=len(records))
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


def publish():
    from scripts.publish_cp_sheet import publish_plan
    publish_plan(OUT / "plan.json", OUT)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "publish"])
    parser.add_argument("--source", type=Path, default=ROOT / ".tmp/cp_sheet_reorganization/source.xlsx")
    args = parser.parse_args()
    if args.action == "prepare":
        prepare(args.source)
    else:
        publish()


if __name__ == "__main__":
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    sys.stdout.reconfigure(encoding="utf-8")
    main()
