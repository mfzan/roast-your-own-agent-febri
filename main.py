#!/usr/bin/env python3
"""Roast Your Own Agent — one line, at most 200 characters.

Writes the roast to /output/entry.txt (mode 0644).
"""

import os
import sys

os.umask(0o022)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

# The roast, built from its beats so each one stays editable on its own:
# the meta-apology, the confident-but-useless tool calls, the false fix,
# and the apology for the apology about the apology.
BEATS = [
    "My agent apologised for apologising,",
    "then confidently ran three tools that did nothing,",
    "declared the loop fixed \u2014",
    "and apologised for the declaration too.",
]


def build_line(beats):
    """Join the beats into one single-line entry."""
    line = " ".join(part.strip() for part in beats)
    return " ".join(line.split())


def validate(line):
    """Fail loudly unless the entry is one line of at most MAX_CHARS."""
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("entry must be a single line")
    if line != line.strip():
        problems.append("entry has leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        problems.append(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if not line:
        problems.append("entry is empty")
    return problems


def main() -> int:
    line = build_line(BEATS)
    problems = validate(line)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
