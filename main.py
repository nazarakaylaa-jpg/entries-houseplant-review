#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the plant's one-line performance review of its caretaker to
/output/entry.txt: a single line, 68 characters, no trailing newline.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = "I am his fourth monstera this year. The first three left no reviews."

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Enforce the competition gate: one line, 1-199 chars, no newline."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
