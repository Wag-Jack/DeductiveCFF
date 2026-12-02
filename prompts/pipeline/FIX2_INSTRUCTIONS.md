# Fix instructions (after review round 2)

For each assigned case id: read /home/claude/gen20/cases/<id>.json, /home/claude/gen20/out/<id>.json,
/home/claude/gen20/PROMPT.md, /home/claude/gen20/GEN_INSTRUCTIONS.md, /home/claude/gen20/REVIEW_RUBRIC.md and the review
/home/claude/gen20/review/round2_<id>.json.

Fix EVERY major flag and every minor flag that names a concrete, fixable problem (unrecorded second edit, a dropped
source/qualifier inside a faithful version, reasoning that asserts something the case doesn't state, an altered change
that is really a fabrication or a reversal, an overclaim). This round includes ooc versions:
- ooc must follow the loosened definition in PROMPT.md. If the reviewer says no valid ooc exists for that target and you
  agree after a real attempt, keep the best attempt and set "ooc_unavailable": true in its metadata (that is acceptable).
- Faithful versions must quote attributed claims WITH their attribution ("According to the innkeeper, ...") — never
  silently drop a speaker/source/qualifier in a faithful version.
- Distorted versions must contain exactly ONE distortion; every other quote either verbatim-with-attribution or
  recorded in metadata. Do not leave unrecorded secondary cuts.
- altered = ONE small detail (time, place, number, actor) that the argument actually depends on; not a reversal.
Leave analyses with no flags byte-identical. Ignore case-level issues (wording of the question etc.).
Keep metadata accurate. Run the GEN_INSTRUCTIONS self-review, write back to /home/claude/gen20/out/<id>.json.
Use only /home/claude/gen20/work_<tag>/ for scripts.
Reply with: per case, one line per changed analysis, and any version you marked ooc_unavailable.
