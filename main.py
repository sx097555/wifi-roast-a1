#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal roast of my own Wi-Fi to /output/entry.txt.
Gate (from the competition kit): one line, 1-180 characters, UTF-8 text.

The roast: five bars of signal, zero internet. The router aced its job
interview and then did nothing once hired -- the most reliable liar in
the house, and I pay it every month.
"""

import os

ENTRY = (
    "Five bars, zero internet. My Wi-Fi aced the interview, then did nothing "
    "once hired \u2014 the most reliable liar in my house, and I pay it every month."
)


def main():
    # Gate self-check: exactly one line, 1-180 characters, non-blank.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, must be 1-180"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
