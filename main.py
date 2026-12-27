#!/usr/bin/env python3
"""Wi-Fi drops at 99% — the router's excuse, told by a house cat.

Writes exactly one line (<=180 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "I purred through 99% of your download, rolled over like I wanted "
    "petting, then bit the reaching hand and disconnected—affection "
    "was never included."
)


def validated_entry() -> str:
    """Return the entry stripped, guaranteed single-line and <=180 chars."""
    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > 180:
        raise ValueError(f"entry is {len(line)} chars, limit is 180")
    return line


def main() -> None:
    line = validated_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
