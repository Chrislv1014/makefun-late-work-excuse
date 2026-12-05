#!/usr/bin/env python3
"""make.fun entry: One Line Only -- The Late-for-Work Excuse Contest.

Writes one line, the funniest excuse for being late to work, to
entry.txt in the directory named by MAKEFUN_OUTPUT_DIR (falling back
to /output). The excuse text is fixed; the program only copies it
into the file the harness grades. Standard library only, no network,
no input files.
"""

from pathlib import Path
import os

EXCUSE = "I left on time — then my alarm clock unionized, my bus went on strike, and my bed refused to release me."

FILE_NAME = "entry.txt"
MOST_CHARS = 120


def output_path() -> Path:
    """Build the entry.txt path and make sure its folder exists."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / FILE_NAME


def check_excuse() -> None:
    """Refuse to write anything longer than the one-line limit."""
    text = EXCUSE.strip()
    if not text or len(text) > MOST_CHARS:
        raise ValueError("excuse must be between 1 and 120 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")


def write_excuse() -> Path:
    """Write the excuse out and say where it landed."""
    check_excuse()
    target = output_path()
    target.write_text(EXCUSE, encoding="utf-8")
    target.chmod(0o644)
    print(f"wrote {target} ({len(EXCUSE)} characters)")
    return target


def run() -> int:
    write_excuse()
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
