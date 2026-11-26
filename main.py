#!/usr/bin/env python3
"""One-Liner Laughs entry for make.fun (u-coral-404-one-liner-laughs-aa872d41).

Writes a single original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, no network, no randomness: the output is fully deterministic,
so repeated runs produce byte-identical files.
"""

import os
import sys

JOKE = (
    "My smart fridge filed a restraining order: "
    "I only visit at 2 a.m., stare inside for ten minutes, "
    "then leave with nothing."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    text = JOKE.strip()
    if not (1 <= len(text) <= 200):
        print(f"joke is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
