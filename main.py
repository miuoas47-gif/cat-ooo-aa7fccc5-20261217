#!/usr/bin/env python3
"""Write the cat's out-of-office auto-reply to /output/entry.txt."""

import os

ENTRY_LINE = (
    "Auto-reply: Human on vacation until Monday. I've promoted myself "
    "to management, moved into his clean laundry, and will reply after "
    "this legally binding nap."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
