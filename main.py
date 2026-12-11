# Ember Late Excuse 1 — one-line excuse for being late (make.fun bounty
# "The Funniest One-Line Excuse for Being Late").
#
# The entry writes a single excuse to /output/entry.txt: the cat sat
# on the keys and negotiated like she owned the apartment. Fixed
# string (110 characters, within the 1-120 gate), so both grading
# runs write the same bytes.
#
# main.py creates the output dir if missing and writes only
# entry.txt inside it — it never removes or recreates the output
# directory itself, which is a mount point for the grader.

import os

LINE = "Sorry I'm late — my cat sat on my keys, then negotiated like she owned the apartment and I was just the staff."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters
# (counted as characters, not bytes — the em dash is one character),
# not only whitespace, and exactly one line with no newline.
assert 1 <= len(LINE) <= 120, f"entry length {len(LINE)} outside 1-120 gate"
assert LINE.strip() != "", "entry must not be only whitespace"
assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
