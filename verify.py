"""Recalculate the selection counts using only the public CSV files."""
from collections import Counter
import csv
from pathlib import Path

root = Path(__file__).resolve().parent

def read(name):
    with (root / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

log = read("search/search-log.csv")
exports = read("search/export-manifest.csv")
imported = read("deduplication/import-map.csv")
screened = read("screening/records.csv")
full = read("screening/full-text.csv")
included = read("reports/included.csv")
restored = read("screening/restored-2023.csv")
assert len(log) == 15 and sum(int(row["Records found"]) for row in log) == 6434
assert len(exports) == 21 and sum(int(row["imported_rows"]) for row in exports) == len(imported) == 8852
assert Counter(row["action"] for row in imported) == {"screened": 4852, "duplicate": 3998, "cover_or_contents": 2}
assert {row["record_id"] for row in screened} == {row["import_id"] for row in imported if row["action"] == "screened"}
db = [row for row in full if row["source"] == "database"]
other = [row for row in full if row["source"] != "database"]
assert len(screened) - len(db) == 4460
assert {row["database_record_id"] for row in db} == {row["record_id"] for row in screened if row["disposition"] == "report sought"}
assert Counter(row["branch"] for row in db) == {"2024–2026": 371, "2023": 21}
assert Counter(row["final_disposition"] for row in db) == {
    "included": 87, "not retrieved": 9, "single modality": 174,
    "validation only": 14, "unclear contribution": 15,
    "outside final windows": 54, "other scope exclusion": 39,
}
assert Counter(row["final_disposition"] for row in other) == {"included": 1, "context only": 2}
assert len(restored) == 17 and sum(row["final_disposition"] == "included" for row in restored) == 13
assert len(included) == len({row["doi"].lower() for row in included}) == 88
assert {row["inventory_id"] for row in full if row["final_disposition"] == "included"} == {row["inventory_id"] for row in included}
common = [row for row in included if row["in_2025_2026_subset"] == "true"]
assert len(common) == 66
for label, cohort in [("All included", included), ("Common window", common)]:
    print(label, len(cohort), dict(Counter(row["anatomical_group"] for row in cohort)))
print("All search, screening and full-text counts passed.")
