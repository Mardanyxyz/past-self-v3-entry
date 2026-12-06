#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade (v3).

Writes a single warning line addressed to the entrant's past self,
moments before one specific trade, to /output/entry.txt.

Stdlib only. Deterministic: the same line on every run, from any cwd.
"""

import os
import sys

LINE = (
    "That 20x long you're opening at 2:47 a.m. liquidates at 3:05 "
    "\u2014 eighteen minutes from now, your rent money becomes a candle wick."
)


def main() -> int:
    text = LINE.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"entry is {len(text)} chars, over the 280 limit", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and confirm the file holds exactly the validated line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch: file does not hold the entry", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to /output/entry.txt (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
