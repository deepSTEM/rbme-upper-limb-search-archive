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
assert Counter(row["action"] for row in imported) == {"screened": 4859, "duplicate": 3989, "cover_or_contents": 4}
assert {row["record_id"] for row in screened} == {row["import_id"] for row in imported if row["action"] == "screened"}
representatives = {row["import_id"]: row for row in imported if row["action"] != "duplicate"}
assert len(representatives) == 4863
assert all(row["representative_id"] in representatives for row in imported)
assert all(k == row["representative_id"] for k, row in representatives.items())
decisions = read("deduplication/adjudications.csv")
assert Counter(row["current_decision"] for row in decisions) == {"separate publications": 9, "retain one report": 2}
for decision in decisions:
    ids = decision["current_representative_ids"].split(" | ")
    assert all(k in representatives for k in ids)
    assert len(ids) == (2 if decision["current_decision"] == "separate publications" else 1)
selected_screening = {row["record_id"]: row for row in screened}
for record_id in ["R002273", "R002275"]:
    assert representatives[record_id]["action"] == "screened"
    assert selected_screening[record_id]["disposition"] == "record excluded"
    assert "reason was not recorded" in selected_screening[record_id]["reason_or_final_outcome"]
db = [row for row in full if row["source"] == "database"]
other = [row for row in full if row["source"] != "database"]
assert len(screened) - len(db) == 4467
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
flow_counts = {(r["source"], r["stage"]): int(r["count"]) for r in read("screening/flow.csv")}
import_counts = Counter(r["action"] for r in imported)
assert flow_counts["database", "duplicate rows removed"] == import_counts["duplicate"]
assert flow_counts["database", "cover or contents records removed"] == import_counts["cover_or_contents"]
assert flow_counts["database", "records screened"] == len(screened)
assert flow_counts["database", "records excluded before full-text retrieval"] == len(screened) - len(db)
assert len([r for r in screened if r["year"] in {"2023","2024","2025","2026"}]) == 1619
for label, cohort in [("All included", included), ("Common window", common)]:
    print(label, len(cohort), dict(Counter(row["anatomical_group"] for row in cohort)))
print("All search, screening and full-text counts passed.")

# Join the restoration worksheet to the final ledgers by stable record ID.
rescreen = read("screening/records-2023.csv")
by_id = {row["record_id"]: row for row in rescreen}
assert len(by_id) == len(rescreen) == 144
assert all(row["year"] == selected_screening[key]["year"] == "2023" for key, row in by_id.items())
assert all(row["database_screening_disposition"] == selected_screening[key]["disposition"]
           for key, row in by_id.items())
assert Counter(row["abstract_screen_decision"] for row in rescreen) == {
    "Exclude — hand-only 2023": 101, "Exclude — multi-modal not demonstrated": 7,
    "Exclude — original scope": 8, "Exclude — review": 7,
    "Include": 13, "Unclear — not included": 8,
}
early_full = {r["database_record_id"]: r for r in db if r["branch"] == "2023"}
later_reviews = [r for r in screened if r["year"] in {"2024", "2025", "2026"}
                 and r["disposition"] == "record excluded" and r["reason_or_final_outcome"] == "review"]
assert len(later_reviews) == 20
assert len(by_id) + len(later_reviews) + sum(r["branch"] == "2024–2026" for r in db) == 535
kept = {r["database_record_id"] for r in restored}
direct = {k for k, r in by_id.items() if r["abstract_screen_decision"] == "Include"}
targeted = {k for k, r in by_id.items() if r["targeted_full_text_decision"]}
assert not direct & targeted and direct | targeted == set(early_full)
assert {k for k, r in by_id.items() if r["inventory_id"]} == kept
assert len(targeted & kept) == 4 and len(direct & kept) == 13
prior_exclusions = set(early_full) - kept
late_exclusions = {k for k in kept if early_full[k]["final_disposition"] == "other scope exclusion"}
assert prior_exclusions == {"R001964", "R004460", "R006038", "R002323"}
assert late_exclusions == {"R002097", "R002906", "R002922", "R003624"}
assert len(direct - late_exclusions) == 10 and len((targeted & kept) - late_exclusions) == 3
assert early_full["R002323"]["final_disposition"] == "validation only"
assert all(early_full[k]["final_disposition"] == "outside final windows" for k in prior_exclusions - {"R002323"})
scope = {r["database_record_id"]: r for r in read("screening/inventory-scope-exclusions.csv")}
assert len(scope) == 39
assert set(scope) == {r["database_record_id"] for r in db if r["final_disposition"] == "other scope exclusion"}
for row in db:
    key = row["database_record_id"]
    if key in scope:
        assert scope[key]["inventory_id"] == row["inventory_id"]
        assert scope[key]["archived_final_reason"] == row["recorded_reason_or_role_summary"]
        assert scope[key]["branch"] == row["branch"]
branch_counts = Counter((r["branch"], r["final_disposition"]) for r in db)
assert (branch_counts["2024–2026", "outside final windows"], branch_counts["2023", "outside final windows"]) == (51, 3)
assert (branch_counts["2024–2026", "other scope exclusion"], branch_counts["2023", "other scope exclusion"]) == (35, 4)
assert Counter(r["anatomical_group"] for r in common) == {
    "Arm": 17, "Hand/wrist": 45, "Mixed arm-hand": 2, "Contextual assistive system": 2,
}
print("The 144-record restoration branch, the two distinct groups of four, and the 39 inventory exclusions passed.")
