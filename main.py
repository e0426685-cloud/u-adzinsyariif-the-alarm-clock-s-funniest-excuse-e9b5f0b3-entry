#!/usr/bin/env python3
"""Entry for "The Alarm Clock's Funniest Excuse".

The alarm clock defends itself in one line. The program writes that
single line to the designated output path and nothing else. It uses
only the standard library and is fully deterministic.
"""

import os

ENTRY = "Blame the snooze button. It begged for one more minute, and frankly, it had a point."

OUTPUT = "/output/entry.txt"

MAX_LENGTH = 100


def normalise(text):
    """Trim surrounding whitespace; the entry is stored without it."""
    return text.strip()


def check_entry(text):
    """Enforce the entry rules: non-empty, at most 100 chars, one line."""
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_LENGTH:
        raise ValueError("entry must be 1-100 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text, path):
    """Write the entry to the designated path with a readable mode."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def build_entry():
    """Return the final, validated entry line."""
    return check_entry(normalise(ENTRY))


def main():
    write_entry(build_entry(), OUTPUT)


if __name__ == "__main__":
    main()
