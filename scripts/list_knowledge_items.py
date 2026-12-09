import json
import sys
from collections import defaultdict

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

plan_path = "data/sheet_reorganization/plan.json"
with open(plan_path, "r", encoding="utf-8") as f:
    plan = json.load(f)

records = plan.get("records", [])
knowledge_by_cat = defaultdict(list)

for r in records:
    if r.get("kind") == "Kiến thức":
        knowledge_by_cat[r.get("category")].append(r)

print(f"Total knowledge items: {sum(len(v) for v in knowledge_by_cat.values())}")
for cat, items in knowledge_by_cat.items():
    print(f"\n=== {cat} ({len(items)} items) ===")
    names = sorted(set(r.get("name") for r in items))
    for name in names:
        print(f"  - {name}")

