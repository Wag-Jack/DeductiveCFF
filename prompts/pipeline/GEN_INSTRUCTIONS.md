# Generation instructions (20-case run, Dec 2)

For each assigned case file in /home/claude/gen20/cases/<id>.json, apply the generator prompt in /home/claude/gen20/PROMPT.md
once per type (8 versions), exactly as in the v0 trial:
1. C-faithful (TARGET=correct, faithful-sound)
2. NC-faithful (TARGET=distractor, faithful-flawed)
3-5. NC-distorted fabricated / altered / ooc (TARGET=distractor)
6-8. C-distorted fabricated / altered / ooc (TARGET=correct)
Use the QTYPE_HINT for the case's question_type. N_EVIDENCE=3, reasoning 50-80 words.

Additional rules for this run:
- NEVER refer to options by letter ("option C", "answer B") in evidence or reasoning: options will be shuffled.
  Refer to them by content. The "### Answer:" line still uses the letter from the case file.
- Copy verbatim quotes character for character from the context (same punctuation and quote marks).
- ooc: quote a real sentence/clause verbatim but drop a qualifier or limiting context so it misleads. If the context
  truly has no such qualifier, use the closest real clause whose meaning shifts when cut, and say so in "change".

Output /home/claude/gen20/out/<id>.json: JSON list of 8 objects
{"type", "kind" (null|"fabricated"|"altered"|"ooc"), "participant" (full PARTICIPANT block), "metadata" (METADATA object)}.

SELF-REVIEW before finishing (fix anything that fails, then re-check):
1. Answer line == TARGET. 3 quotes. Reasoning 50-80 words. No hedges/"clearly"/"obviously"/"however".
2. Faithful types: every quote is an exact substring of the context (check in Python).
3. fabricated/altered: exactly one quote is not an exact substring, and it is the one named in metadata.
   ooc: all quotes are exact substrings; metadata names the reframed one and the dropped qualifier.
4. The distortion is checkable by re-reading the context and is not absurd on its face.
5. Versions read alike in tone and length; nothing hints which one is distorted; no option letters in reasoning.
6. NC-faithful has exactly one plausible reasoning error, recorded in reasoning_flaw.

Use only your private folder /home/claude/gen20/work_<your-agent-tag>/ for scripts. Never write to /tmp or other agents' files.
Reply with: case ids done, and per case any version that was hard to make convincing (one line each) or any problem with the case itself (wrong key, two valid options, broken text).
