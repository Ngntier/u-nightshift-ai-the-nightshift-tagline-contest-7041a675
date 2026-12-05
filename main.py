#!/usr/bin/env python3
"""Nightshift tagline entry: emit one tagline to entry.txt.

The tagline is a module-level constant, so the grader's run is a pure,
deterministic function of this file: no clock, no network, no randomness.
"""

import os
import sys

TAGLINE = "Nightshift counts real x402 agent payments on-chain and corrects its mistakes in public."

MAX_CHARS = 100
MAX_WORDS = 14  # under fifteen words


def word_count(text):
    return len(text.split())


def check_tagline(text):
    problems = []
    if not text or text.isspace():
        problems.append("tagline is empty or whitespace only")
    if len(text) > MAX_CHARS:
        problems.append(f"tagline is {len(text)} chars, over the 100-char cap")
    if word_count(text) >= 15:
        problems.append(f"tagline is {word_count(text)} words, must be under 15")
    return problems


def main():
    problems = check_tagline(TAGLINE)
    if problems:
        for problem in problems:
            print(f"invalid tagline: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(TAGLINE.encode("utf-8"))
    print(f"wrote {len(TAGLINE)} chars, {word_count(TAGLINE)} words -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
