#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet, folded in a back pocket for years, finally gets to
review the person who keeps emptying it. The entry is a single
English line of at most 199 characters, written to /output/entry.txt
(with a /tmp fallback for local runs).
"""

import os
import sys

MAX_CHARS = 199

# The review. Star-rating energy up front, then the evidence only a
# wallet would know: a meditation subscription nobody opens, and a
# 2:13 a.m. air fryer bought in the name of health. The closing
# image -- a crime scene with card slots -- is the sting.
REVIEW = (
    "1 star. Six years in his back pocket and he pays $14.99/mo "
    "for a meditation app he never opens, plus an $89 air fryer at "
    "2:13 a.m. 'for health.' I'm not a wallet, I'm a crime scene "
    "with card slots."
)


def validate(text: str) -> str:
    """Enforce the gate: one line, 1-199 characters, not blank."""
    line = text.strip()
    if not line:
        raise ValueError("review is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, max {MAX_CHARS}")
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def write_entry(line: str) -> str:
    """Write to /output/entry.txt, falling back to /tmp/entry.txt."""
    for path in ("/output/entry.txt", "/tmp/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> int:
    line = validate(REVIEW)
    path = write_entry(line)
    print(line)
    print(f"({len(line)}/{MAX_CHARS} chars -> {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
