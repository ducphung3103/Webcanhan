"""Read public OJ metadata for the knowledge roadmap's starter problems."""

import argparse
import json
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / ".tmp/study_reference_catalog.json"
ASSIGNMENTS = ROOT / "data/knowledge_study_plan.json"
SNAPSHOT = ROOT / "data/study_problem_sources.json"


def fetch(url):
    response = requests.get(url, timeout=40, headers={"User-Agent": "CP-Study-Roadmap/1.0"})
    response.raise_for_status()
    return response


def catalog():
    result = {}
    checked = datetime.now(ZoneInfo("Asia/Bangkok")).date().isoformat()
    url = "https://codeforces.com/api/problemset.problems"
    payload = fetch(url).json()
    if payload.get("status") != "OK":
        raise ValueError("Codeforces API did not return OK")
    for problem in payload["result"]["problems"]:
        if "contestId" in problem:
            pid = f"CF-{problem['contestId']}{problem['index']}"
            result[pid] = dict(name=problem["name"].strip(), rating=problem.get("rating"),
                               tags=problem.get("tags", []), platform="Codeforces",
                               url=f"https://codeforces.com/problemset/problem/{problem['contestId']}/{problem['index']}",
                               source=url, checked=checked, verification="official_api")
    url = "https://cses.fi/problemset/"
    soup = BeautifulSoup(fetch(url).text, "html.parser")
    for item in soup.select("li.task"):
        link = item.find("a", href=True)
        if link:
            suffix = link["href"].rstrip("/").split("/")[-1]
            result[f"CSES-{suffix}"] = dict(name=link.get_text(strip=True), rating=None,
                platform="CSES", url=f"https://cses.fi/problemset/task/{suffix}",
                source=url, checked=checked, verification="official_index")
    tree_url = "https://api.github.com/repos/yosupo06/library-checker-problems/git/trees/master?recursive=1"
    tree = fetch(tree_url).json()
    if tree.get("truncated"):
        raise ValueError("Library Checker repository tree is truncated")
    for item in tree["tree"]:
        if item["path"].endswith("/info.toml"):
            directory = item["path"].rsplit("/", 1)[0]
            slug = directory.split("/")[-1]
            result[f"LC-{slug}"] = dict(name=slug.replace("_", " ").title(), rating=None,
                platform="Library Checker", url=f"https://judge.yosupo.jp/problem/{slug}",
                source=f"https://github.com/yosupo06/library-checker-problems/blob/master/{directory}/task.md",
                info_path=item["path"], checked=checked, verification="official_repository")
    old_catalog = json.loads((ROOT / "data/curated_problems.json").read_text(encoding="utf-8"))
    old_sources = json.loads((ROOT / "data/curriculum_sources.json").read_text(encoding="utf-8"))["problems"]
    for problem in old_catalog:
        if problem["ID"] not in result:
            evidence = old_sources[problem["ID"]]
            result[problem["ID"]] = dict(name=evidence.get("name", problem["Problem_Name"]),
                rating=None, platform=problem["Platform"], url=problem["URL"],
                source=evidence["source"], checked=evidence["checked"], verification=evidence["status"])
    CATALOG.parent.mkdir(exist_ok=True)
    CATALOG.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Cached {len(result)} public problem records.")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-only", action="store_true")
    parser.add_argument("--cached", action="store_true")
    args = parser.parse_args()
    records = json.loads(CATALOG.read_text(encoding="utf-8")) if args.cached else catalog()
    extras = ROOT / "data/study_extra_sources.json"
    if extras.exists():
        records.update(json.loads(extras.read_text(encoding="utf-8")))
    if args.catalog_only:
        return
    assignments = json.loads(ASSIGNMENTS.read_text(encoding="utf-8"))
    selected = sorted({a["problem_id"] for topic in assignments for a in topic["problems"]})
    missing = set(selected) - records.keys()
    if missing:
        raise ValueError(f"IDs absent from official sources: {sorted(missing)}")

    def title(pid):
        entry = records[pid]
        if entry.get("info_path"):
            url = "https://raw.githubusercontent.com/yosupo06/library-checker-problems/master/" + entry["info_path"]
            body = fetch(url).text
            official_title = tomllib.loads(body).get("title")
            if not isinstance(official_title, str) or not official_title:
                raise ValueError(f"No official title in {url}")
            entry["name"] = official_title
        return pid, entry

    with ThreadPoolExecutor(max_workers=5) as pool:
        snapshot = dict(pool.map(title, selected))
    SNAPSHOT.write_text(json.dumps(dict(problems=snapshot), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(snapshot)} referenced problems to {SNAPSHOT}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
