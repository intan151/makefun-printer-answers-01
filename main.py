#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes one line (1 to 240 characters) to /output/entry.txt:
the office printer's comeback to the jams, the error codes and
the thumps.
"""

import os

ENTRY = (
    "I've printed 214,003 pages and never once been thanked. "
    "Today I jam \u2014 not broken, just finally on strike."
)

def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Self-check gate: what landed on disk must be the entry, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "self-check failed: output differs from entry"

if __name__ == "__main__":
    main()
