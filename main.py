#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — dry instant ramen,
crushed and eaten like chips.

Writes the line to entry.txt in the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (default /output).
Pure standard library only. The entry is a single line, 1-199
characters, so it fits the competition's limit exactly.
"""

import os
import sys

LINE = (
    "Crushing instant ramen dry and eating it like chips isn\u2019t laziness "
    "\u2014 the noodles snap, the seasoning hits twice as hard, and it "
    "tastes like being ten and unsupervised."
)


def main() -> int:
    line = LINE.strip()
    if not (1 <= len(line) <= 199):
        print(
            f"error: food combo line must be 1-199 characters, got {len(line)}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(out_path, 0o644)

    print(f"wrote {len(line)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
