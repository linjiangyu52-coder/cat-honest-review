#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to /output/entry.txt.
The review must be a single line of 1-120 characters, nothing else,
so the program validates the line before writing it and refuses
to emit anything that would fail the gate.
"""

import os
import sys

REVIEW = (
    "Two stars: food's late, the doors stay locked, "
    "the laptop is my heated bed, and my 3am zoomies are the service charge."
)

MAX_CHARS = 120


def validate(line):
    """A valid entry is one non-blank line of 1 to 120 characters."""
    if not line or not line.strip():
        return "review is empty"
    if "\n" in line or "\r" in line:
        return "review must be a single line"
    if len(line) > MAX_CHARS:
        return "review is %d characters, over the %d limit" % (
            len(line),
            MAX_CHARS,
        )
    return None


def main():
    problem = validate(REVIEW)
    if problem is not None:
        print("invalid review:", problem, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)
    print("chars:", len(REVIEW))


if __name__ == "__main__":
    main()
