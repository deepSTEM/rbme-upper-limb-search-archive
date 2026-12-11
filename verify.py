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
current_inventory = read("reports/included.csv")
included = [r for r in current_inventory if r["entry_route"] == "original selection"]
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
flow = read("screening/flow.csv")
flow_counts = {(r["source"], r["stage"]): int(r["count"]) for r in flow if r["phase"] == "original selection"}
import_counts = Counter(r["action"] for r in imported)
assert flow_counts["database", "duplicate rows removed"] == import_counts["duplicate"]
assert flow_counts["database", "cover or contents records removed"] == import_counts["cover_or_contents"]
assert flow_counts["database", "records screened"] == len(screened)
assert flow_counts["database", "records excluded before full-text retrieval"] == len(screened) - len(db)
assert len([r for r in screened if r["year"] in {"2023","2024","2025","2026"}]) == 1619
for label, cohort in [("Original inclusion", included), ("Original common window", common)]:
    print(label, len(cohort), dict(Counter(row["anatomical_group"] for row in cohort)))
print("The original search, screening and full-text counts passed.")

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

# Validate all decisions on the separate sensor-category branch and their joins to
# both the original screening route and the 98-report current inventory.
revised = read("screening/sensor-reassessment.csv")
audit = {r["database_record_id"]: r for r in revised}
revision_ids = {r["reassessment_id"] for r in revised}
assert len(audit) == len(revision_ids) == len(revised) == 61
assert revision_ids == {f"SR{n:02}" for n in range(1,62)}
assert all(r["historical_disposition"] == selected_screening[k]["disposition"] == "record excluded"
           for k, r in audit.items())
assert not set(audit) & {r["database_record_id"] for r in db}
assert not set(audit) & set(by_id)  # This is not a second selection from the 144-record branch.
assert len(screened) - len(db) - len(audit) == 4406
assert Counter(r["author_decision_on_61_record_form"] for r in revised) == {
    "include": 14, "exclude": 45, "not entered": 2,
}
priority = {k for k, r in audit.items() if r["author_decision_on_overlapping_priority_form"] == "include"}
assert priority == {"R002273", "R002275", "R002299", "R001928", "R002027"}
for k in priority:
    assert audit[k]["author_decision_on_61_record_form"] == "include"
    assert audit[k]["priority_decision_date_as_entered"] == "12/7" and audit[k]["author_reason_on_priority_form"]
assert all(not r["author_reason_on_priority_form"] and not r["priority_decision_date_as_entered"]
           for k, r in audit.items() if k not in priority)
blank = {k for k, r in audit.items() if r["author_decision_on_61_record_form"] == "not entered"}
assert blank == {"R002926", "R003515"}
assert all(audit[k]["author_followup_on_blank_form"] and audit[k]["current_outcome"] == "excluded on reassessment" for k in blank)
assert all(not r["author_followup_on_blank_form"] for k, r in audit.items() if k not in blank)
assert sum(r["basis_documented_in_prepared_form"] == "targeted full-text check" for r in revised) == 11

# Later author clarification applies to the 45 exclusions recorded on the original form.
clarification_fields = ("historical_modality_coding", "author_clarification_date", "author_clarification_basis",
                        "author_clarification_of_exclusion", "source_check_for_clarification")
excluded_on_form = {k for k, r in audit.items() if r["author_decision_on_61_record_form"] == "exclude"}
assert len(excluded_on_form) == 45
assert all(not any(r[c] for c in clarification_fields) for k, r in audit.items() if k not in excluded_on_form)
assert all(audit[k]["author_clarification_date"] == "2026-12-07" and audit[k]["author_clarification_of_exclusion"]
           for k in excluded_on_form)
groups = {k: audit[k]["historical_modality_coding"].partition("|")[0].strip() for k in excluded_on_form}
assert Counter(groups.values()) == {"Single-modal": 40, "Single-modal comparison": 2, "Multi-modal (closed-loop)": 1,
                                    "Multi-modal (proposed)": 1, "Multi-modal (assessment)": 1}
comparisons = {k for k, v in groups.items() if v == "Single-modal comparison"}
individual = {k for k, v in groups.items() if v.startswith("Multi-modal (")}
assert comparisons == {"R002406", "R006134"} and individual == {"R001986", "R002350", "R002239"}
assert all(audit[k]["author_clarification_basis"] == ("record-specific explanation" if k in individual
           else "group rule applied to historical coding") for k in excluded_on_form)
assert len({audit[k]["author_clarification_of_exclusion"] for k in excluded_on_form - individual}) == 1
assert {k for k, r in audit.items() if r["source_check_for_clarification"]} == comparisons | individual
assert Counter(r["current_outcome"] for r in revised) == {
    "included": 10, "outside final windows": 4, "excluded on reassessment": 47,
}
outside = {k for k, r in audit.items() if r["current_outcome"] == "outside final windows"}
assert outside == {"R002276", "R002125", "R002071", "R002077"}
assert all(audit[k]["anatomical_group_if_candidate"] == "Hand/wrist" and int(audit[k]["year"]) < 2025
           and audit[k]["author_decision_on_61_record_form"] == "include" for k in outside)
old_db_by_id = {r["database_record_id"]: r for r in db}
for key, screen in selected_screening.items():
    if key in audit:
        entry = audit[key]
        assert screen["reassessment_id"] == entry["reassessment_id"]
        assert (screen["title"], screen["doi"].lower(), screen["year"]) == (entry["title"], entry["doi"].lower(), entry["year"])
        expected = entry["current_outcome"]
    else:
        assert screen["reassessment_id"] == ""
        expected = old_db_by_id[key]["final_disposition"] if key in old_db_by_id else "excluded at screening"
    assert screen["current_outcome"] == expected

new_reports = {r["database_record_id"]: r for r in current_inventory if r["entry_route"] == "sensor-category reassessment"}
assert set(new_reports) == {k for k, r in audit.items() if r["current_outcome"] == "included"}
assert set(new_reports).isdisjoint({r["database_record_id"] for r in included})
assert len({r["doi"].strip().lower() for r in current_inventory}) == len(current_inventory) == 98
assert len({r["inventory_id"] for r in current_inventory}) == len(current_inventory)
for key, r in new_reports.items():
    entry = audit[key]
    assert entry["included_inventory_id"] == r["inventory_id"]
    assert entry["doi"].lower() == r["doi"].lower() and entry["year"] == r["year"]
    assert entry["technical_or_window_check"] and r["anatomical_group"] == entry["anatomical_group_if_candidate"]
    assert r["year"] in {"2025","2026"} and r["in_2025_2026_subset"] == "true"
assert all(not r["included_inventory_id"] for k, r in audit.items() if k not in new_reports)
evidence = read("reports/reassessment-evidence.csv")
assert len(evidence) == len(new_reports) and {r["database_record_id"] for r in evidence} == set(new_reports)
for r in evidence:
    new = new_reports[r["database_record_id"]]
    assert (r["inventory_id"], r["doi"].lower(), r["database_year"], r["anatomical_group"]) == (new["inventory_id"], new["doi"].lower(), new["year"], new["anatomical_group"])
    assert r["authors_as_exported"] and r["source_as_exported"] and r["doi_url"] == "https://doi.org/" + new["doi"]
    assert all(r[k] for k in ("comparison_design", "primary_source_locator", "interpretation_limit", "validation_design",
                              "population_and_task", "quantitative_findings_and_qualifications", "application_category"))
assert Counter(r["comparison_category_in_manuscript"] for r in evidence) == {
    "Information contrasts only": 3, "Bundled pipeline only": 1, "Both contrast types": 3, "Other comparisons": 3,
}
assert Counter(r["tested_setting_stage"] for r in evidence) == {"3": 6, "5": 1, "6": 1, "7": 2}
database_included = {r["database_record_id"] for r in current_inventory if r["source"] == "database"}
assert database_included == {r["record_id"] for r in screened if r["current_outcome"] == "included"}
assert len(database_included) == 97 and len(current_inventory) - len(database_included) == 1
current_common = [r for r in current_inventory if r["in_2025_2026_subset"] == "true"]
for r in current_inventory:
    assert (r["year"] in {"2025", "2026"}) == (r["in_2025_2026_subset"] == "true")
assert len(current_common) == 76
assert Counter(r["anatomical_group"] for r in current_inventory) == {
    "Arm": 31, "Hand/wrist": 54, "Mixed arm-hand": 9, "Contextual assistive system": 4,
}
assert Counter(r["anatomical_group"] for r in current_common) == {
    "Arm": 17, "Hand/wrist": 54, "Mixed arm-hand": 3, "Contextual assistive system": 2,
}

# Verify every published flow value, and keep original and current figures separate.
old_expected = {
    ("database", "logged hits summed across 15 streams"): sum(int(r["Records found"]) for r in log),
    ("database", "imported rows in 21 export files"): len(imported),
    ("database", "duplicate rows removed"): import_counts["duplicate"],
    ("database", "cover or contents records removed"): import_counts["cover_or_contents"],
    ("database", "records screened"): len(screened),
    ("database", "records excluded before full-text retrieval"): len(screened)-len(db),
    ("database", "reports sought"): len(db),
    ("database", "reports not retrieved"): sum(r["final_disposition"] == "not retrieved" for r in db),
    ("database", "reports assessed"): sum(r["final_disposition"] != "not retrieved" for r in db),
    ("database", "reports not included after retrieval"): sum(r["final_disposition"] not in {"not retrieved","included"} for r in db),
    ("database", "included reports"): sum(r["final_disposition"] == "included" for r in db),
    ("authors’ previous research", "reports identified and assessed"): len(other),
    ("authors’ previous research", "context only"): sum(r["final_disposition"] == "context only" for r in other),
    ("authors’ previous research", "included reports"): sum(r["final_disposition"] == "included" for r in other),
    ("all sources", "reports included in synthesis"): len(included),
    ("analysis subset", "included reports dated 2025–2026"): len(common),
}
old_reasons = Counter(r["final_disposition"] for r in db)
old_expected.update({("database", "full-text exclusions: " + k): v for k,v in old_reasons.items() if k not in {"not retrieved","included"}})
assert flow_counts == old_expected
current_flow = {(r["source"], r["stage"]): int(r["count"]) for r in flow if r["phase"] == "after sensor-category reassessment"}
subset = "historical sensor-category subset"
new_expected = {
    (subset, "records reopened from original screening exclusions"): len(revised),
    (subset, "overlapping priority records (already among the 61)"): len(priority),
    ("database", "included reports"): len(database_included),
    ("authors’ previous research", "included reports"): len(current_inventory)-len(database_included),
    ("all sources", "reports included in synthesis"): len(current_inventory),
    ("analysis subset", "included reports dated 2025–2026"): len(current_common),
}
form_labels = {"include": "include", "exclude": "exclude", "not entered": "no entry"}
form_counts = Counter(r["author_decision_on_61_record_form"] for r in revised)
new_expected.update({(subset, "author form: "+form_labels[k]): v for k,v in form_counts.items()})
new_expected.update({(subset, "terminal: "+k): v for k,v in Counter(r["current_outcome"] for r in revised).items()})
assert current_flow == new_expected
print("Reopened 61 original exclusions (including all five priority forms): 10 included, 4 outside the window, 47 excluded.")
print("Current inclusion: 97 database-derived reports and one author-identified report; 98 total, 76 in 2025–2026.")

# Compare the two original Scopus exports with the separately dated platform replay.
scopus_history = read("search/scopus-main-eids.csv")
scopus_live = read("search/scopus-main-replay-2026-12-07.csv")
historical_ids = {row["scopus_eid"]: row for row in scopus_history}
assert len(historical_ids) == len(scopus_history) == 318
assert len({r["eid"] for r in scopus_live}) == len(scopus_live) == 393

def present(column):
    return {r["eid"] for r in scopus_live if r[column] == "1"}

csv_ids, bib_ids = present("june_main_csv"), present("june_main_bibtex")
assert (len(csv_ids), len(bib_ids), len(csv_ids & bib_ids)) == (288, 314, 284)
assert csv_ids | bib_ids == set(historical_ids)
for eid, row in historical_ids.items():
    expected = "both" if eid in csv_ids & bib_ids else ("CSV only" if eid in csv_ids else "BibTeX only")
    assert row["in_main_export"] == expected
assert {row["scopus_eid"] for row in scopus_history if row["screening_outcome"] == "included"} <= csv_ids & bib_ids
assert sum(row["screening_outcome"] == "included" for row in scopus_history) == 19
raw = present("dec07_logged_query_year_language")
subject = present("dec07_after_subject_areas")
documents = present("dec07_before_book_series_exclusion")
final = present("dec07_logged_query_all_filters")
draft = present("dec07_earlier_proximity_with_all_filters")
assert draft < final < documents < subject < raw
assert [len(x) for x in (raw, subject, documents, final, draft)] == [375, 358, 337, 325, 323]
assert [len(csv_ids & x) for x in (raw, subject, documents, final, draft)] == [288, 288, 288, 288, 287]
assert [len(bib_ids & x) for x in (raw, subject, documents, final, draft)] == [296, 296, 296, 284, 283]
assert documents - final <= bib_ids - csv_ids
assert final - draft == {"2-s2.0-105048346561", "2-s2.0-85203664026"}
target = bib_ids - raw
assert len(target) == 18 and target == present("dec07_targeted_18_by_eid") == present("dec07_targeted_18_positive_blocks_year_language")
assert all(r["dec07_targeted_18_with_logged_exclusions"] == ("0" if r["eid"] in target else "") for r in scopus_live)
print("Scopus main exports: 284 shared, 4 CSV-only and 30 BibTeX-only. December replay: 325 under the logged conditions.")


# Check the figure's reconciled counts using each record's database year and final disposition.
figure_rows = [r for r in flow if r["phase"] == "reconciled Fig. 1(b)"]
figure = {(r["source"], r["stage"]): int(r["count"]) for r in figure_rows}
assert len(figure) == len(figure_rows)
checked = {}
def count(source, stage, value):
    checked[source, stage] = value

reasons = Counter(row["reason_or_final_outcome"] for row in screened)
in_window = sum(row["year"] in {"2023", "2024", "2025", "2026"} for row in screened)
upper = in_window - reasons["outside upper-limb scope"] - reasons["body region previously unclear; author confirmed exclusion"]
reasons_early = {stage: reasons[stage] for stage in (
    "explicit exoskeleton application", "clinical or outcome assessment",
    "indirect or non-motion method", "retracted")}
reasons_early["former sensor category excluded"] = len(audit) - len(new_reports)
for stage, value in {
        "records screened": len(screened), "records within 2023–2026": in_window,
        "outside upper-limb scope": reasons["outside upper-limb scope"],
        "excluded following anatomical review": reasons["body region previously unclear; author confirmed exclusion"],
        "upper-limb records": upper, "upper-limb screening exclusions": sum(reasons_early.values()), **reasons_early}.items():
    count("database", stage, value)

assert Counter(r["year"] for r in new_reports.values()) == {"2025": 5, "2026": 5}
assert set(new_reports).isdisjoint(old_db_by_id)
assert all(audit[k]["basis_documented_in_prepared_form"] == "targeted full-text check" for k in new_reports)
pooled = Counter()
for branch in ("2024–2026", "2023"):
    original_reports = [r for r in db if r["branch"] == branch]
    added_ids = {k for k, r in new_reports.items() if ("2023" if r["year"] == "2023" else "2024–2026") == branch}
    sought_ids = {r["database_record_id"] for r in original_reports} | added_ids
    disposition = Counter(r["final_disposition"] for r in original_reports)
    disposition["included"] += len(added_ids)
    excluded_before = len(later_reviews) if branch == "2024–2026" else len(by_id) - len(early_full)
    inventory = sum(bool(r["inventory_id"]) for r in original_reports) + len(added_ids)
    assessed = len(sought_ids) - disposition["not retrieved"]
    values = {k: disposition[k] for k in ("single modality", "validation only", "unclear contribution",
                                        "outside final windows", "other scope exclusion")}
    values.update({
        "records retained": len(sought_ids) + excluded_before,
        "excluded within branches before retrieval": excluded_before,
        "reports sought": len(sought_ids), "reports not retrieved": disposition["not retrieved"],
        "reports assessed": assessed, "reports carried into final eligibility assessment": inventory,
        "excluded at final eligibility assessment": inventory - disposition["included"],
        "reports excluded after retrieval": assessed - disposition["included"],
        "included reports": disposition["included"],
    })
    for stage, value in values.items():
        count("database " + branch, stage, value)
    pooled.update(values)
    if branch == "2024–2026":
        count("database " + branch, "multisource candidates before hand-only window",
              inventory + disposition["outside final windows"])
for stage, value in pooled.items():
    count("database", stage, value)
assert upper - sum(reasons_early.values()) == pooled["records retained"]
count("authors’ previous research", "reports identified and assessed", len(other))
for stage, disposition in [("included reports", "included"), ("context only", "context only")]:
    count("authors’ previous research", stage, sum(r["final_disposition"] == disposition for r in other))
count("all sources", "reports included in synthesis", len(current_inventory))
assert checked == figure
assert len(flow) == len(old_expected) + len(new_expected) + len(figure)
assert pooled["included reports"] + checked["authors’ previous research", "included reports"] == len(current_inventory)
print("Reconciled Fig. 1(b): 913 upper-limb records, 545 retained, 97 from databases and 98 overall.")
