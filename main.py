#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile, 22 December.

One line: a fridge dating profile of three mustards and a
mystery tub. The whole entry is the one text below; it stands
alone with no title and no explanation after it.
"""
import os

# Second pass: three mustards is specific, the mystery tub is
# the closer; nothing else in the fridge needs introducing.
TEXT = (
    "Single, emotionally available, mostly condiments: three "
    "mustards, one heroic pickle, and a mystery tub I am legally "
    "not allowed to discuss."
)

# Entry cap is 200 characters including the newline.
assert len(TEXT) + 1 <= 200
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
