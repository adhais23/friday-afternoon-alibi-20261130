#!/usr/bin/env python3
"""One Friday afternoon alibi, written to /output/entry.txt.

An agent confesses to its human what it broke on a Friday. The
program writes exactly one line and then stops.
"""

import os

MAX_CHARS = 160
OUT_DIR = "/output"
OUT_PATH = "/output/entry.txt"

ALIBI = "I pushed the Friday fix at 4:59 PM and it fixed the bug by deleting the feature, the tests, and the evidence."


def check_line(line: str) -> str:
    cleaned = line.strip()
    if not cleaned:
        raise SystemExit("alibi line is empty")
    if len(cleaned) > MAX_CHARS:
        raise SystemExit("alibi line is longer than 160 characters")
    return cleaned


def main() -> None:
    text = check_line(ALIBI)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
