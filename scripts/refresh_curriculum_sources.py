"""Refresh public source metadata. Generation itself works entirely offline.

Run from the repository root: python scripts/refresh_curriculum_sources.py
HTTP failures are recorded as unverified, never treated as broken problem URLs.
"""

import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "data/curated_problems.json"
SNAPSHOT = ROOT / "data/curriculum_sources.json"


def fetch(url):
    response = requests.get(url, timeout=35, headers={"User-Agent": "CP-Curriculum/1.0"})
    response.raise_for_status()
    return response


def refresh():
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    old = json.loads(SNAPSHOT.read_text(encoding="utf-8")) if SNAPSHOT.exists() else {}
    checked = datetime.now(ZoneInfo("Asia/Bangkok")).date().isoformat()
    entries = {}
    errors = []
    try:
        url = "https://cses.fi/problemset/"
        soup = BeautifulSoup(fetch(url).text, "html.parser")
        for item in soup.select("li.task"):
            link = item.find("a", href=True)
            if not link:
                continue
            pid = "CSES-" + link["href"].rstrip("/").split("/")[-1]
            detail = item.select_one(".detail")
            solved = detail.get_text(strip=True).split("/")[0].strip() if detail else ""
            entries[pid] = dict(name=link.get_text(strip=True), source=url,
                                status="official_index", checked=checked)
            if solved.isdigit():
                entries[pid]["solved_count"] = int(solved)
        if not entries:
            raise ValueError("CSES index did not contain task links")
    except (requests.RequestException, ValueError) as exc:
        errors.append(f"CSES: {exc}")
    try:
        url = "https://codeforces.com/api/problemset.problems"
        payload = fetch(url).json()
        if payload.get("status") != "OK":
            raise ValueError("Codeforces API did not return OK")
        counts = {(p["contestId"], p["index"]): p["solvedCount"]
                  for p in payload["result"]["problemStatistics"] if "contestId" in p}
        for problem in payload["result"]["problems"]:
            if "contestId" not in problem:
                continue
            key = (problem["contestId"], problem["index"])
            pid = f"CF-{key[0]}{key[1]}"
            entries[pid] = dict(name=problem["name"], source=url, status="official_api",
                                checked=checked, tags=problem.get("tags", []))
            if "rating" in problem:
                entries[pid]["rating"] = problem["rating"]
            if key in counts:
                entries[pid]["solved_count"] = counts[key]
    except (requests.RequestException, ValueError, KeyError) as exc:
        errors.append(f"Codeforces: {exc}")

    def check_problem(problem):
        pid, url = problem["ID"], problem["URL"]
        try:
            soup = BeautifulSoup(fetch(url).text, "html.parser")
            # VNOJ/DMOJ use h2, oj.uz uses h2; avoid treating an error page as a problem.
            heading = soup.select_one("#problem-title h2, .problem-title, h2")
            if not heading:
                raise ValueError("No problem heading; manual verification required")
            for link in heading.select("a, button, .problem-title-icons"):
                link.decompose()
            name = heading.get_text(" ", strip=True)
            name = re.sub(r"^(?:View problem|Bài tập)\s*-\s*", "", name)
            name = re.sub(r"\s*\([A-Za-z0-9_]+\)$", "", name)
            if not name or name.lower() in {"error", "not found", "log in"}:
                raise ValueError("No usable problem title")
            entry = dict(name=name, source=url, status="official_page", checked=checked)
            editorial = soup.find("a", href=lambda href: href and ("/editorial/" in href or href.endswith("/editorial")))
            if editorial:
                from urllib.parse import urljoin
                entry["editorial_url"] = urljoin(url, editorial["href"])
            return pid, entry
        except (requests.RequestException, ValueError) as exc:
            return pid, dict(status="unverified", source=url, checked=checked,
                             reason=str(exc))

    individual = [p for p in catalog if not p["ID"].startswith(("CSES-", "CF-"))]
    with ThreadPoolExecutor(max_workers=4) as pool:
        for pid, entry in pool.map(check_problem, individual):
            # Keep explicit evidence from an indexed official page when live access is blocked.
            previous = old.get("problems", {}).get(pid, {})
            if entry["status"] == "unverified" and previous.get("status") == "indexed_official_page":
                entry = {**previous, "live_access": entry["reason"], "live_checked": checked}
            entries[pid] = entry
    selected = {p["ID"]: entries.get(p["ID"], old.get("problems", {}).get(p["ID"],
                 dict(status="unverified", source=p["URL"], checked=checked,
                      reason="ID absent from official index/API"))) for p in catalog}
    SNAPSHOT.write_text(json.dumps(dict(checked=checked, problems=selected, errors=errors),
                                   ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(selected)} source records to {SNAPSHOT}")
    for error in errors:
        print(error)
    for pid, entry in selected.items():
        if entry["status"] == "unverified":
            print(f"UNVERIFIED {pid}: {entry.get('reason', '')}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(refresh())
