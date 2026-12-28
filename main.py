#!/usr/bin/env python3
"""Sorry I'm Late — one excuse, written to /output/entry.txt (141 characters)."""
import os

ENTRY = (
    "My bed staged a protest this morning, filed a formal "
    "complaint, and held me hostage until I promised it one "
    "more hour — traffic was innocent."
)

LIMIT = 160
OUT = "/output/entry.txt"


def _valid(text):
    return 1 <= len(text) <= LIMIT


def main():
    if not _valid(ENTRY):
        raise SystemExit("entry length out of gate")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
