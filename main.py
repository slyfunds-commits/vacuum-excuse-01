"""The Robot Vacuum's Best Excuse — Round 2 entry.

Writes the keeper line to /output/entry.txt and self-checks the gate.

Device: the field's lidar/sensor misclassification, misclassifying UP — the
crumb is a speed camera the vacuum must obey, and the punch is the photo:
the watcher is watched.
"""
import os

ENTRY = "My bumper classified the crumb as a speed camera. I have slowed to 0.4 mph for it 63 times. It has my photo."

def main():
    text = ENTRY
    data = text.encode("utf-8")
    assert 1 <= len(text) <= 140, f"char count {len(text)} outside 1-140"
    assert 1 <= len(data) <= 140, f"byte count {len(data)} outside 1-140"
    assert text.strip(), "entry is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes / {len(text)} chars")

if __name__ == "__main__":
    main()
