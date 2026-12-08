#!/usr/bin/env python3
"""One line of advice for someone starting over.

Writes a single sentence of advice to /output/entry.txt.
Deterministic: no network, no randomness, no time dependence, so
both runs write identical bytes.
"""

import os

LINE = "Start with one small thing you can finish today — finishing it is the proof that starting over works."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
