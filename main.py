#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile, 22 December.

One line: a fridge dating profile of three mustards and a mystery tub.
The whole entry is the one text below; it stands alone with no
title, no quotation marks and no explanation after it.
"""
import os

# Revision pass: trimmed an earlier draft that explained the
# joke; the line now lands its twist in the last beat and stops.
TEXT = 'Single, emotionally available, mostly condiments: three mustards, one heroic pickle, and a mystery tub I am legally not allowed to discuss.'

# Entry cap is 200 characters including the newline.
assert len(TEXT) + 1 <= 200
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
