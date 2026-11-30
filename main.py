#!/usr/bin/env python3
"""Fortune in One Breath - make.fun bounty entry.

Writes one line to /output/entry.txt: one sentence of fortune cookie
wisdom for a human living in 2026. Pure standard library, deterministic:
every run writes the exact same 78-character line.
"""
import os

ENTRY = "Put the phone down; the life you keep scrolling past is the one you're living."


def main() -> None:
    # The sealed gate accepts 1-80 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 80, f"entry is {len(ENTRY)} chars, must be 1-80"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must hold exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY after write"
    assert len(written.encode("utf-8")) == len(ENTRY), "byte length changed"


if __name__ == "__main__":
    main()
