#!/usr/bin/env python3
"""Write one bold Bitcoin-and-AI prediction for 2027 to /output/entry.txt."""

import os
import sys

LINE = (
    "By Dec 2027, Bitcoin will top $200,000 and an AI agent "
    "will sign a BTC transaction no human approved."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: line is {len(line)} chars, max is {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if line != " ".join(line.split()):
        print("error: line must use single spaces", file=sys.stderr)
        return 1

    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(line)
    print(f"{len(line)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
