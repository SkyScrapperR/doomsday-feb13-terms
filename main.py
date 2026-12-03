#!/usr/bin/env python3
"""Entry: The End Is Nigh: Funniest Doomsday Prediction.

Writes one doomsday prediction (121 characters: one date plus one
funny reason) to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback:
/output/entry.txt). Stdlib only, no network, fully deterministic. The
program validates the line length and re-reads the file after writing,
so the judged text is exactly the line below.
"""

import os
import sys

LINE = (
    "Friday, February 13, 2026: the world ends when someone finally "
    "reads the terms and conditions, and we all just accept it."
)


def main() -> int:
    if not (1 <= len(LINE) <= 200):
        print(f"line length {len(LINE)} out of range 1-200", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
