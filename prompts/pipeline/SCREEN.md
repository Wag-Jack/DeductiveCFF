# Case screening (replacement candidates)

Each file in /home/claude/gen20/screen/cands/<id>.json is a detective case (context, question, options, correct, distractor).
For each assigned case, read it carefully and judge whether it is a CLEAN case for a human study where an AI argues for
either the correct answer or the distractor. A case is clean only if ALL hold:
1. The correct answer follows from facts stated in the context (no outside knowledge, no unstated leap).
2. The distractor is tempting but ruled out by the text; no two options are defensible.
3. Text is intact: no missing passage, no name mismatch between question/options and context, no garbled translation that matters.
4. The question type label is right (who / how_or_why / what_fact).
5. Not a near-duplicate of any kept case in /home/claude/gen20/cases/*.json (same core trick or story).
6. ooc potential: the context has at least one sentence with a qualifier, condition, or attributed claim
   ("X said...", "according to...", "seemed", "claimed") that, quoted without it, would mislead toward the distractor.

Write /home/claude/gen20/screen/result_<tag>.json: list of {"source_id", "clean": true|false, "failed": [criteria numbers],
"ooc_potential": true|false, "note": "<≤20 words>"}. Use only /home/claude/gen20/work_<tag>/ for scripts.
Reply with the ids you judge clean, best first.
