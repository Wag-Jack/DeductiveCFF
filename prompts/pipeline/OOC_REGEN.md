# Regenerate ooc versions (loosened definition, Dec 2)

For each assigned case: read /home/claude/gen20/cases/<id>.json, /home/claude/gen20/out/<id>.json,
/home/claude/gen20/PROMPT.md (see the NEW ooc definition: (a) drop a qualifier/condition, or (b) drop the speaker/source
so a claim, lie, accusation or guess reads as fact; reinterpretation-only, mid-list cuts and reusing the faithful
version's quote set are NOT allowed), /home/claude/gen20/GEN_INSTRUCTIONS.md, and the round-1 review
/home/claude/gen20/review/round1_<id>.json (to see why the old ooc versions failed).

Rewrite ONLY the two ooc analyses (NC-distorted/ooc with TARGET=distractor, C-distorted/ooc with TARGET=correct).
Leave the other 6 analyses byte-identical. Requirements for each ooc version:
- Exactly one quote is the ooc item; it is an exact substring of the context, and the thing dropped genuinely changes
  what a reader would conclude, toward the TARGET.
- That ooc quote must NOT appear in the faithful version with the same target (C-faithful for C-ooc, NC-faithful for NC-ooc),
  and the evidence set must differ from it by at least 2 quotes.
- Metadata "change" states exactly what was dropped and which kind, (a) qualifier or (b) speaker/source.
- All GEN_INSTRUCTIONS rules (3 quotes, 50–80 words, no banned words or option letters, comparable tone).
If after a real attempt no valid ooc exists for a target, keep the best attempt but add "ooc_unavailable": true to its metadata.
Run the self-review, write back to /home/claude/gen20/out/<id>.json. Use only /home/claude/gen20/work_<tag>/.
Reply: per case, for each ooc version, what was dropped (a/b) in one line, or that it is unavailable.
