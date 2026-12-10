import csv, json, re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
for p in sorted((root / "data").glob("*.csv")):
    with open(p, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) > 0, f"{p.name} is empty"
    print(f"OK: {p.name} ({len(rows)} rows)")

raci = list(csv.DictReader(open(root / "data/05_RACI_WORKSTREAM_MATRIX_ROLE_CATEGORIES.csv", encoding="utf-8")))
assert "participant_name" not in raci[0], "RACI must not carry a name column"
assert not any(re.search(r"\bPN [A-Z][a-z]+|PA [A-Z][a-z]+", r["role_category"]) for r in raci), "court names must not appear"

for p in root.rglob("*"):
    if p.is_file() and p.suffix in (".md", ".csv", ".json"):
        t = p.read_text(encoding="utf-8")
        assert "drive.google.com" not in t, f"Drive link in {p}"
        assert "google.com/search" not in t, f"search-wrapped link in {p}"
        assert "167/BUA" not in t and "SUND-167" not in t, f"internal letter reference in {p}"

with open(root / "schema" / "09_DATA_AND_KNOWLEDGE_GRAPH_SCHEMA.json", encoding="utf-8") as f:
    json.load(f)
print("OK: schema, RACI role categories, no internal links")
