#!/usr/bin/env python3
"""One-sentence office joke entry for make.fun.

Writes a single sentence to /output/entry.txt.
"""
import os

LINE = "The office printer only jams when the deadline is near, which is why IT calls it our most committed employee."

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
