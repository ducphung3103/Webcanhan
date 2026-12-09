import json
from pathlib import Path

ROOT = Path(r"d:\0.CP\Webcanhan")
DATA_JSON = ROOT / "web" / "data" / "data.json"
DATA_JS = ROOT / "web" / "data" / "data.js"
STUDY_PLAN = ROOT / "data" / "knowledge_study_plan.json"
STUDY_SOURCES = ROOT / "data" / "study_problem_sources.json"


def main():
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    plan = json.loads(STUDY_PLAN.read_text(encoding="utf-8"))
    sources = json.loads(STUDY_SOURCES.read_text(encoding="utf-8")).get("problems", {})

    enriched_topics = []
    for item in plan:
        topic_id = item.get("topic_id", "")
        topic = item.get("topic", "")
        probs = []
        for p in item.get("problems", []):
            pid = p.get("problem_id", "")
            meta = sources.get(pid, {})
            probs.append({
                "id": pid,
                "title": meta.get("name") or pid,
                "url": meta.get("url") or "",
                "platform": meta.get("platform") or ("Codeforces" if pid.startswith("CF-") else "CP"),
                "rating": meta.get("rating"),
                "tags": meta.get("tags") or [],
                "relation": p.get("relation", ""),
                "focus": p.get("focus", ""),
            })
        enriched_topics.append({
            "topic_id": topic_id,
            "topic": topic,
            "problems": probs,
        })

    data["knowledge_topics"] = enriched_topics
    DATA_JSON.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    DATA_JS.write_text("window.__CP_DATA__ = " + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"Bundled {len(enriched_topics)} knowledge_topics into data.json and data.js")


if __name__ == "__main__":
    main()
