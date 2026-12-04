#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest -- make.fun entry.

Writes one line of text — the funniest excuse for being late to work
— to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure Python standard library, deterministic, no network access, nothing
read from outside this repository.
"""

import os
import sys

SENTENCE = "I left on time \u2014 then my alarm clock unionized, my bus went on strike, and my bed refused to release me."

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(SENTENCE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
