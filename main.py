#!/usr/bin/env python3
"""One Word From Your Ex — make.fun bounty entry.

Writes exactly one word to /output/entry.txt: the word an ex would use
to describe the entrant. Pure Python standard library, deterministic.
"""

import os

WORD = "forgettable"
OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 24
# characters, not only white space. Refuse to write anything that would
# fail it rather than submitting an invalid entry.
MAX_CHARS = 24


def _validate(word: str) -> None:
    if not word or len(word) > MAX_CHARS:
        raise ValueError("entry word must be 1 to 24 characters")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word")


def main() -> None:
    _validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
