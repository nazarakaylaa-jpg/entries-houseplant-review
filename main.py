#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the plant's one-line performance review of its caretaker to
/output/entry.txt: a single line, 68 characters, no trailing newline.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = "I am his fourth monstera this year. The first three left no reviews."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
