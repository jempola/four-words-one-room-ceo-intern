#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech a person said out loud in a room and
immediately regretted (plus at most one sentence of context) to
/output/entry.txt. Stdlib only, deterministic, offline, no input.
"""

import os

CONTEXT = "In the board meeting, I waved the new CEO over and said:"

SPEECH = (
    "'Hey, intern \u2014 grab me a coffee \u2014 oh. Oh no. "
    "You're the CEO. I'm so sorry.'"
)

LINE = CONTEXT + " " + SPEECH


def main() -> None:
    text = LINE.strip()
    # Gate: the entry must be 1-140 characters of non-blank UTF-8 text.
    if not text:
        raise SystemExit("entry is blank")
    if len(text) > 140:
        raise SystemExit(f"entry is {len(text)} characters, over the 140 limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
