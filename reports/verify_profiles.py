"""Reproduce the counts in Table III from the public study-level records."""
from pathlib import Path
from collections import Counter
import csv

root=Path(__file__).resolve().parent
def read(name):
    with (root/name).open(encoding="utf-8-sig",newline="") as stream:
        return list(csv.DictReader(stream))

included=read("included.csv")
profiles=read("table-iii-codes.csv")
extractions=read("comparative-evidence.csv")
def keys(rows):return {(r["inventory_id"],r["doi"].lower()) for r in rows}
assert len(included)==len(profiles)==len(extractions)==len(keys(included))==98
assert keys(included)==keys(profiles)==keys(extractions)
assert sum(int(r["year"])>=2025 for r in included)==76
cols=("arm_common","hand_common","arm_extension")
counts=Counter(r["table_column"] for r in profiles)
assert tuple(counts[g] for g in cols)==(17,54,14)
assert counts["outside_B_D"]==13
print("Panel A:", Counter(r["anatomical_group"] for r in profiles))
for field,sets in [
    ("runtime_family",(("imu",),("vision",),("contact",),("combined",),("other",))),
    ("validation_group",(("trial",),("participant",),("other",))),
    ("population_group",(("healthy",),("clinical",),("mixed",),("other",))),
    ("comparison_group",(("M",),("B",),("MB",),("F","U"))),
    ("deployment_level",(("3",),("5",),("6",),("7",),("1","2","4","8","9","10"))),
    ("application_group",(("limb",),("foundational",),("other",))),
]:
    result=[tuple(sum(r[field] in codes and r["table_column"]==c for r in profiles) for c in cols) for codes in sets]
    assert tuple(map(sum,zip(*result)))==tuple(counts[c] for c in cols)
    for codes,row in zip(sets,result):print(field,"+".join(codes),*row,sep=",")
with (root.parent/"screening"/"full-text.csv").open(encoding="utf-8-sig",newline="") as stream:
    full={r["inventory_id"]:r for r in csv.DictReader(stream)}
examples=read("figure-4-illustrations.csv")
assert len({r["figure_row"] for r in examples})==5
assert all(full[r["candidate_inventory_id"]]["database_record_id"]==r["database_record_id"] and
           r["candidate_inventory_id"] not in {i["inventory_id"] for i in included} for r in examples)
print("All 98 report keys and five external examples verified.")

