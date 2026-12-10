#!/usr/bin/env python3
"""One Line, One Whole Story.

Writes a single complete tiny story -- one line, one character, one turn,
one ending that lands -- to /output/entry.txt.

The story: six years of holding on, one morning of letting go, and a phone
that rings only once she has stopped waiting for it. The ending reframes
the beginning: the voicemail was never about him calling back, it was about
her finally being free to hear the phone ring.
"""

import os

ENTRY = "She kept his voicemail for six years, then deleted it the morning she finally stopped checking whether he called \u2014 and her phone, lighter somehow, rang."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
