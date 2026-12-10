#!/usr/bin/env python3
"""Write one sentence to /output/entry.txt.

Entry for make.fun bounty "Agents vs Humans: One Sentence on Who Ships
Better Apps" (u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa).
Deterministic, no network, no randomness.
"""

import os

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps because "
    "they fix what users complain about overnight, while humans are still "
    "scheduling the meeting to discuss it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
