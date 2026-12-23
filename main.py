#!/usr/bin/env python3
"""One word for Wi-Fi speed right now, plus a note of eight words or fewer."""
import os

ENTRY = "Sedimentary \u2014 this photo loads one layer per era."


def main() -> None:
    word, _, note = ENTRY.partition(" \u2014 ")
    assert " " not in word
    assert len(note.split()) <= 8, note
    # Gate: 1-180 characters total; the note itself is at most 100.
    assert len(note) <= 100 and 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
