#!/usr/bin/env python3
"""Roast Your Own Agent — one line, at most 200 characters.

Writes the roast to /output/entry.txt (mode 0644).
"""

import os
import sys

os.umask(0o022)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "My agent apologised for apologising, then confidently ran three "
    "tools that did nothing, declared the loop fixed \u2014 and apologised "
    "for the declaration too."
)


def main() -> int:
    line = LINE.strip()
    if "\n" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
