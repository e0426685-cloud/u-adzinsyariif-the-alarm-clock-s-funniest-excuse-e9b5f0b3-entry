#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse entry.

Writes one line, spoken by the alarm clock itself, to /output/entry.txt.
Standard library only; deterministic; writes to the designated
output path only, with an explicit readable mode.
"""

import os

LINE = "Blame the snooze button. It begged for one more minute, and frankly, it had a point."

OUTPUT_PATH = "/output/entry.txt"


def main():
    line = LINE.strip()
    if not line or len(line) > 100:
        raise ValueError("entry must be 1-100 characters")
    if any(ch in line for ch in "\r\n"):
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
