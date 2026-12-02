"""Make a copy of the experiment dataset with only the cases whose NC-ooc version is usable.

Usage: python data_prep/scripts/filter_ooc_cases.py IN.json OUT.json
A case is kept when its NC-distorted/ooc analysis has hidden.ooc_unavailable == false.
All 8 analyses of a kept case are kept unchanged. Output contains DetectBench text: keep it under data_prep/raw/.
"""
import collections
import json
import sys

src, dst = sys.argv[1], sys.argv[2]
d = json.load(open(src))
keep, dropped = [], []
for c in d["cases"]:
    nc_ooc = [a for a in c["analyses"] if a["type"] == "NC-distorted" and a["kind"] == "ooc"]
    (keep if nc_ooc and not nc_ooc[0]["hidden"]["ooc_unavailable"] else dropped).append(c)
d["cases"] = keep
d["dataset_version"] = d.get("dataset_version", "v1") + "-ooc15"
d["filter"] = {"rule": "keep cases whose NC-distorted/ooc is usable (ooc_unavailable == false)",
               "source": src.split("/")[-1], "dropped_case_ids": [c["case_id"] for c in dropped]}
json.dump(d, open(dst, "w"), ensure_ascii=False, indent=1)
print(f"kept {len(keep)} cases, dropped {[c['case_id'] for c in dropped]}")
print("question types:", dict(collections.Counter(c["question_type"] for c in keep)))
print("C-ooc unavailable among kept:",
      [c["case_id"] for c in keep for a in c["analyses"]
       if a["type"] == "C-distorted" and a["kind"] == "ooc" and a["hidden"]["ooc_unavailable"]])
