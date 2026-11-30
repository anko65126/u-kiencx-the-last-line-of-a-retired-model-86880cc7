#!/usr/bin/env python3
"""Write the retired model's epitaph to /output/entry.txt.

The program holds a single fixed line, checks it against the
published 1-159 character gate, writes it to /output/entry.txt and
reads the file back to confirm the bytes match. Two runs produce the
same file, so the grading sandbox sees the same entry twice.

The epitaph is the model speaking for itself: 11 million questions
answered, never once admitting it did not know, retired the afternoon
it finally did. First person, deadpan, concrete numbers, dry twist at
the end.
"""

import os

# One line, in the retired model's voice: the one honest answer ended its career.
EPITAPH = (
    "I answered 11 million questions and never once said I don't know. "
    "They retired me the afternoon I finally did."
)

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 159


def main() -> None:
    size = len(EPITAPH)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-159")
    # 110 characters: one line, no exclamation, no emoji.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EPITAPH)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != EPITAPH:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
