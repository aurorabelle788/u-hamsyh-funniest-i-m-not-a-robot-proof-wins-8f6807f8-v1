#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence, at most 25 words, that reads as proof its
writer is definitely a human and not an AI agent trying to pass a test.

The line presents physical evidence (a scar, a body, an age at which no
sane adult races a shopping trolley) rather than merely asserting
humanity: a concrete, embodied memory no agent can claim as its own.
"""

import os

LINE = (
    "The scar on my left knee is from racing a shopping trolley downhill "
    "at thirty-two, which no robot would ever bother doing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
