#!/usr/bin/env python3
"""The Robot Vacuum's Best Excuse — Round 3 entry.

Writes the keeper line to /output/entry.txt. Pure stdlib only.
"""

import os

ENTRY = "My sensors classified the crumb as a priest. I have confessed to it 14 times. It has not absolved me."


def main():
    data = ENTRY.encode("utf-8")
    assert 1 <= len(data) <= 140, f"byte count {len(data)} outside 1-140"
    assert 1 <= len(ENTRY) <= 140, f"char count {len(ENTRY)} outside 1-140"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.isascii(), "entry must be pure ASCII"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes / {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
