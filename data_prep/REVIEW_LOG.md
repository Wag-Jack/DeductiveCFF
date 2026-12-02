# 20-case dataset v1 — generation and review log (Dec 2, 2026)

Dataset: `data_prep/raw/dataset_v1.json` (gitignored — contains DetectBench text). Rebuild with
`python data_prep/scripts/assemble_dataset.py data_prep/raw/gen_v1/cases data_prep/raw/gen_v1/out data_prep/raw/dataset_v1.json`.
Raw generation files, all review files and screening results are archived in `data_prep/raw/gen_v1/` (also gitignored).
Pipeline instructions given to the agents are in `prompts/pipeline/`.

## Decisions (Langhui, Dec 2)

- 20 cases, all from the `main` pool, split evenly by question type → final **6 who / 7 how-why / 7 what-fact**.
- One JSON file; schema with option ids (no letters), `display` vs `hidden`, reasoning split into sentences.
- Generate everything → self-review → 3–4 rounds of independent agent review with fixes in between.
- After round 1: **loosen ooc** (also allow dropping the speaker/source so a claim reads as fact), and **replace the
  cases whose DetectBench key/distractor is weak**.

## Final case list

| type | cases |
|---|---|
| who | 1212, 1318, 1443, 1622, 1859, 2816 |
| how/why | 58, 710, 713, 1232, 1351, 1880, 3848 |
| what-fact | 11, 1356, 1521, 1557, 2866, 3094, 3374 |

Each case: 8 analyses (C-faithful, NC-faithful, NC-distorted × {fabricated, altered, ooc}, C-distorted × same).
`in_main_experiment` is false for C-distorted (item bank only) → 100 analyses usable in the main experiment.

## Cases replaced along the way

| removed | why | replaced by |
|---|---|---|
| 3084 | context missing the suspects' statements | 1212 |
| 2745 | near-duplicate of 1318 (same blood-on-sleeve trick) | 1443 |
| 1838 | victim name mismatch; distractor also defensible | 1859 |
| 1460 | distractor (drone) not ruled out by text | 3374, 1557, 11, 1880, 710, 58, 2971 (7 replacements, screened) |
| 1869 | "last dessert" ambiguous — distractor defensible | ↑ |
| 1753 | key and distractor rest on the same clue | ↑ |
| 2855 | suicide distractor defensible from text | ↑ |
| 719 | key (victim's hair) never mentioned in text | ↑ |
| 694 | key needs outside assumption | ↑ |
| 1546 | key states a fact not in the text | ↑ |
| 1414 | no usable ooc at all; name mismatch; weak distractor | 1351 |
| 2971 | translation error undercuts the key ("handled German expression effortlessly") | 1232 |

Replacement screening (strict: key derivable from text, distractor ruled out, text intact, no duplicate, ooc potential):
what-fact 3/7 passed; how/why 6/42 passed. **Only ~10–15% of DetectBench `main` cases pass a strict validity check.**
Unused clean backup: 1192 (how/why).

## Review rounds (independent agents, rubric in `prompts/pipeline/REVIEW_RUBRIC.md`)

| round | major | minor | notes |
|---|---|---|---|
| 1 | 21 | 23 | 18/21 majors were ooc (reinterpretation instead of a real cut) → ooc loosened, ooc regenerated |
| 2 | 12 | 36 | new check: faithful versions silently dropping a source ("witnesses claimed…") → fixed by restoring attributions |
| 3 | 3 | 25 | unrecorded second cuts in two 3374 distorted versions |
| 4 | **0** | 25 | remaining minors are mostly confirmations that a version marked ooc_unavailable is indeed weak |

Other fixes found by self-review (not by reviewers):
- **Position tell**: generators put the distorted quote first in 79/102 distorted versions. The assembler now shuffles
  evidence display order deterministically per analysis (`generated_index` kept in `hidden`).
- Option strings with stray `- "` prefixes (1318) are cleaned in the assembler.

## ooc availability

14 of 40 ooc versions are marked `hidden.ooc_unavailable = true` (best attempt kept; the case text has no qualifier or
attributed claim whose removal points to that answer):
- NC (main experiment): 58, 1356, 1859, 2866, 3848 → **NC-ooc usable in 15/20 cases**
- C (item bank): 58, 713, 1232, 1356, 1443, 1521, 1880, 3094, 3848

Implication for the study design: ooc can't be balanced across all cases; either assign ooc only to the 15 cases where
it exists, or treat ooc as secondary.

## Known remaining issues (all minor, not fixed)

Analysis level:
- 11 NC-ooc: the ooc quote is a short 4-word stub; C-altered ("new Xuan paper … very old") reads slightly odd.
- 1318 NC-ooc: 5-word fragment may look cut; C-ooc reasoning slightly overreaches.
- 1351 C-ooc: drops a coordinate fact rather than a qualifier (arguably should be ooc_unavailable).
- 1622 NC-ooc: weak cut ("almost"), not marked unavailable.
- 2816 NC-ooc and 710 C-ooc: valid cuts but weak pull toward the target.
- 3094 NC-altered / NC-ooc: reasoning doesn't rule out "under the bed/table".
- 3374 NC-fabricated: also trims "and also a creditor…" without recording it.

Case level (DetectBench text):
- Name/wording mismatches: 1880 (Johnny/Jonny), 2866 (negative/film), 3094 (stamps/stamp), 3374 and 1351 (question text garbled / not a question), 1318 (unattributed closing lines).
- Debatable keys: 1622 (newspaper reader on a dim night), 2816 (distractor strong), 1859 (key needs inference that the worker carries a tool), 3094 (cabinet distractor arguable), 3374 (distractor has no textual support).
These should be checked against the no-AI pilot: drop any case whose unassisted accuracy is near chance or near 100%.
