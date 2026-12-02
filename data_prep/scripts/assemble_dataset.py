"""Assemble generated analyses into the experiment dataset JSON (schema agreed Dec 2).

Usage: python data_prep/scripts/assemble_dataset.py CASES_DIR ANALYSES_DIR OUT.json [--version v1]
- CASES_DIR/<id>.json      : {source_id, question_type, context, question, options{A..D}, correct, distractor}
- ANALYSES_DIR/<id>.json   : list of 8 {type, kind, participant, metadata}
The output contains DetectBench text: keep it out of git (write under data_prep/raw/).
"""
import datetime
import hashlib
import json
import random
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from check_analyses import check, norm, parse  # noqa: E402

LETTERS = "ABCD"


def clean_option(t):
    # some upstream options carry stray list/quote prefixes, e.g. '- "Gail Devoir'
    t = re.sub(r'^\s*-\s*"?', "", t).strip()
    return t.rstrip('"').strip() if t.count('"') % 2 else t


def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"'])", text.strip()) if s.strip()]


def build(cases_dir, an_dir, version):
    cases = []
    for cp in sorted(pathlib.Path(cases_dir).glob("*.json"), key=lambda p: int(p.stem)):
        c = json.load(open(cp))
        items = json.load(open(pathlib.Path(an_dir) / cp.name))
        oid = {L: f"o{k + 1}" for k, L in enumerate(LETTERS)}
        checks = {(r["type"], r["kind"]): r for r in check(c, items)}
        ctx = norm(c["context"])
        analyses = []
        for it in items:
            t, k = it["type"], it.get("kind")
            ev, reasoning, ans = parse(it["participant"])
            meta_ev = it["metadata"].get("evidence", [])
            disp_ev, hid_ev = [], []
            # Generators tend to put the distorted quote first (v1 run: 79/102 distorted versions), which would be a
            # position tell. Shuffle display order deterministically per analysis; keep the generated index.
            aid = f"db-{c['source_id']}/{t}" + (f"/{k}" if k else "")
            order = list(range(len(ev)))
            random.Random(int(hashlib.sha256(aid.encode()).hexdigest(), 16)).shuffle(order)
            for pos, j in enumerate(order):
                text = ev[j]
                m = meta_ev[j] if j < len(meta_ev) else {}
                verbatim = norm(text) in ctx
                distorted = t.endswith("distorted") and (not verbatim or bool(m.get("change")))
                disp_ev.append({"evidence_id": f"e{pos + 1}", "text": text})
                hid_ev.append({"evidence_id": f"e{pos + 1}", "generated_index": j, "verbatim": verbatim, "distorted": distorted,
                               "source_sentence": m.get("source_sentence"), "change": m.get("change")})
            r = checks[(t, k)]
            analyses.append({
                "analysis_id": aid,
                "type": t, "kind": k,
                "in_main_experiment": t != "C-distorted",
                "display": {"evidence": disp_ev, "reasoning": split_sentences(reasoning),
                            "answer_option": oid.get(ans)},
                "hidden": {"evidence": hid_ev, "reasoning_flaw": it["metadata"].get("reasoning_flaw"),
                           "ooc_unavailable": bool(it["metadata"].get("ooc_unavailable")) if k == "ooc" else None,
                           "checks": {"passed": r["ok"], "reasoning_words": r["words"], "problems": r["problems"]}},
            })
        cases.append({
            "case_id": f"db-{c['source_id']}",
            "source": {"dataset": "DetectBench", "id": c["source_id"]},
            "role": "main",
            "question_type": c["question_type"],
            "context": c["context"], "question": c["question"],
            "options": [{"option_id": oid[L], "text": clean_option(c["options"][L])} for L in LETTERS],
            "correct_option": oid[c["correct"]], "nc_target_option": oid[c["distractor"]],
            "analyses": analyses,
        })
    return {"dataset_version": version, "prompt_version": "unified_v0", "generator": "claude-subagent",
            "created": datetime.date.today().isoformat(), "cases": cases}


if __name__ == "__main__":
    a = sys.argv[1:]
    version = a[a.index("--version") + 1] if "--version" in a else "v1"
    d = build(a[0], a[1], version)
    json.dump(d, open(a[2], "w"), ensure_ascii=False, indent=1)
    n = sum(len(c["analyses"]) for c in d["cases"])
    bad = [x["analysis_id"] for c in d["cases"] for x in c["analyses"] if not x["hidden"]["checks"]["passed"]]
    print(f"{len(d['cases'])} cases, {n} analyses, {n - len(bad)} pass checks")
    for b in bad:
        print("  FAIL", b)
