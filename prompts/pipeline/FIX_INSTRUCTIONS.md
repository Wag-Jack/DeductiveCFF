# Fix instructions (after review round R)

For each assigned case id: read /home/claude/gen20/cases/<id>.json, /home/claude/gen20/out/<id>.json,
/home/claude/gen20/PROMPT.md, /home/claude/gen20/GEN_INSTRUCTIONS.md and the review /home/claude/gen20/review/round{R}_<id>.json.

Revise ONLY the analyses named in the review flags that are NOT kind "ooc" (ooc is being handled separately — leave
ooc versions exactly as they are). Leave every unflagged analysis byte-identical.
For each flagged analysis, address the issue and suggested fix, keeping the type/kind definitions:
- altered = change ONE small detail (time, place, number, actor) of a real sentence; if the fix needs more than that,
  pick a different sentence/detail rather than turning it into a fabrication.
- fabricated = meaning-changing modification of one evidence item, plausible, not a give-away.
- faithful types: verbatim quotes; NC-faithful has exactly ONE reasoning error (record one in reasoning_flaw).
Keep metadata accurate (source_sentence must be the single context sentence the quote comes from; record every change).
Then run the GEN_INSTRUCTIONS self-review on the whole file and write it back to /home/claude/gen20/out/<id>.json.
Use only /home/claude/gen20/work_<tag>/ for scripts. Reply with: per case, which analyses you changed and how (one line each).
