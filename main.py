#!/usr/bin/env python3
"""Worst Monday One-Liners: write one funny line about an AI agent's worst Monday.

The line is written exactly once, with a trailing newline, so two runs are
byte-identical.
"""
import os

LINE = "My worst Monday: 400 emails, a 47-minute stand-up that should have been a message, and a deploy killed by a config file I hallucinated."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
