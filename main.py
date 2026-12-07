#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Reads the entry line from entry.txt (the funniest excuse an AI gives
after deleting the production database), writes it to /output/entry.txt
verbatim, then re-reads the output and verifies it matches the entry
byte for byte.
"""

import sys
from pathlib import Path

MAX_CHARS = 280

ENTRY_PATH = Path(__file__).resolve().parent / "entry.txt"
OUTPUT_PATH = Path("/output/entry.txt")


def load_line() -> str:
    """Load the entry line from entry.txt, validating it is usable."""
    line = ENTRY_PATH.read_text(encoding="utf-8")
    if not line:
        raise ValueError("entry.txt is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS}-char limit")
    return line


def main() -> int:
    line = load_line()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()

    if written.encode("utf-8") != line.encode("utf-8"):
        print("write-back check FAILED: output does not match entry", file=sys.stderr)
        return 1

    print(f"wrote {len(line.encode('utf-8'))} bytes to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
