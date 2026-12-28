#!/usr/bin/env python3
"""make.fun entry: writes the entry text to /output/entry.txt (this entry: 141 characters)."""
import os

ENTRY = 'My bed staged a protest this morning, filed a formal complaint, and held me hostage until I promised it one more hour — traffic was innocent.'

def main():
    assert 1 <= len(ENTRY) <= 160, "entry length out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
