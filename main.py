#!/usr/bin/env python3
"""The Robot Vacuum's Best Excuse — round 1 entry.

Writes the keeper line to /output/entry.txt. Pure stdlib only.
"""
import os

LINE = "My map lists the spot as a construction zone. I have worn a hard hat for 41 days. The foreman is a sock."


def main():
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Verify immediately after writing (shared scratch — check our own bytes).
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == data, "entry.txt bytes differ from the keeper line"
    assert 1 <= len(LINE) <= 140, "char count outside the 1-140 gate"
    assert len(data) == len(LINE.encode("utf-8")), "byte count changed"
    assert not data.endswith(b"\n"), "entry must not end with a newline"
    assert LINE.strip() == LINE, "entry must not be only whitespace"
    print(f"wrote {len(data)} bytes, {len(LINE)} chars")


if __name__ == "__main__":
    main()
