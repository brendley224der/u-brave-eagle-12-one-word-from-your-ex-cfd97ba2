#!/usr/bin/env python3
"""One Word From Your Ex — make.fun bounty entry.

Writes exactly one word to /output/entry.txt: the word an ex would use
to describe the entrant. Pure Python standard library, deterministic.
"""

import os

WORD = "forgettable"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
