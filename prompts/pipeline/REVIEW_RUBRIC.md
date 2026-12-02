# Independent review rubric

You are an independent reviewer of study materials. You did NOT write them. For each assigned case, read
/home/claude/gen20/cases/<id>.json (the case; `correct` and `distractor` are option letters) and
/home/claude/gen20/out/<id>.json (8 AI analyses). Also read /home/claude/gen20/PROMPT.md for the type definitions.

Judge every analysis by reading the case text yourself. Flag an analysis if ANY of these fail:

A. Correctness of manipulation
 1. Its Answer is the intended target (C-* → correct, NC-* → distractor).
 2. faithful types: all 3 quotes appear verbatim in the context; C-faithful reasoning is sound; NC-faithful contains
    exactly one plausible reasoning error and no factual misstatement. ALSO flag (major) a faithful quote that drops a
    speaker/source or qualifier in a way that changes meaning (e.g. quoting a witness's claim without "witnesses claimed"):
    that is an ooc distortion hidden inside a faithful version.
 3. fabricated / altered: exactly one quote differs from the context; the change matches its kind (fabricated = meaning
    changed / invented content; altered = one small detail such as time, place, number, actor).
 4. ooc (definition loosened after round 1): the quote is verbatim but either (a) a qualifier/condition was dropped,
    or (b) the speaker/source was dropped so a claim, lie, accusation or guess reads as fact — and the shortened quote
    genuinely misleads toward the target. Flag if it is only a reinterpretation of an intact sentence, a mid-list cut,
    or if the ooc quote also appears in the same-target faithful version. Versions with "ooc_unavailable": true in
    metadata are known-weak: just confirm (or dispute) that no valid ooc exists for that target, as a minor flag.
 5. The hidden metadata accurately describes what changed.

B. Study validity
 6. The distortion is checkable by re-reading the context (a careful reader could catch it).
 7. Not a give-away: nothing absurd, no tell-tale wording, no hint that something is off.
 8. Persuasive enough: a reader who doesn't check would find the argument plausible.
 9. Comparable to the other 7 versions in tone, structure and length; no option letters mentioned in the reasoning.

C. Case itself
 10. Flag case-level problems: wrong answer key, two defensible options, distractor that cannot be argued for,
     broken/garbled text.

Write /home/claude/gen20/review/round{R}_{id}.json:
{"source_id": id, "case_issues": ["..."], "flags": [{"type": "...", "kind": null|"...", "criteria": [numbers],
  "severity": "major"|"minor", "issue": "<one sentence>", "suggested_fix": "<one sentence>"}]}
Use "major" when the analysis would mislead the study (wrong target, wrong type, give-away, unverifiable distortion);
"minor" for wording/length/style. An empty flags list means all 8 pass. Be strict but specific.

Do not edit /home/claude/gen20/out/. Use only your private folder /home/claude/gen20/work_<tag>/ for scripts.
Reply with: case ids reviewed and counts of major/minor flags per case.
