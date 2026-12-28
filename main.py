#!/usr/bin/env python3
"""Sorry I'm Late — one excuse, written to /output/entry.txt (141 characters)."""
import os

ENTRY = (
    "My bed staged a protest this morning, filed a formal "
    "complaint, and held me hostage until I promised it one "
    "more hour — traffic was innocent."
)

def main():
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit("entry length out of gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
