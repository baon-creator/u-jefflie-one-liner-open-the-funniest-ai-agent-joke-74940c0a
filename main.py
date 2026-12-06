#!/usr/bin/env python3
"""One-liner entry: the funniest AI agent joke.

This program writes one single-line joke to ``entry.txt`` inside the
output directory. It uses only the Python standard library, creates
nothing but that one file, and never touches the output directory
itself: it does not delete it and does not change its permissions.
"""

import os

JOKE = "My AI agent spent ten minutes apologizing for a mistake, then confidently made the same mistake in the apology."

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_DIR = os.environ.get("JOKE_OUTPUT_DIR", "/output")
OUTPUT_NAME = "entry.txt"


def check_line(line):
    """Reject anything that would break the one-liner gates."""
    if not isinstance(line, str):
        raise TypeError("joke must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    size = len(line.encode("utf-8"))
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError("joke must be 1-280 UTF-8 characters")
    if not line.strip():
        raise ValueError("joke must not be only whitespace")
    return line


def main():
    line = check_line(JOKE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(target, "rb") as handle:
        stored = handle.read().decode("utf-8")
    if stored != line:
        raise ValueError("written entry does not match the checked joke")
    print("wrote %s (%d characters)" % (target, len(line)))


if __name__ == "__main__":
    main()
