#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, no network,
no randomness, no input.
"""

import os
import sys

# The entry: exactly one emoji — HOLE (U+1F573) + variation selector (U+FE0F).
ENTRY = "\U0001F573\uFE0F"


def validate(entry):
    """Check the entry is exactly one emoji and nothing else."""
    if not entry:
        raise ValueError("entry is empty")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry contains a newline")
    # The hole emoji is a single grapheme cluster: one base code point
    # (U+1F573 HOLE) plus the emoji variation selector (U+FE0F).
    if entry != "\U0001F573\uFE0F":
        raise ValueError("entry is not exactly the hole emoji")
    if len(entry) != 2:
        raise ValueError("entry is not exactly one grapheme cluster")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote entry to {out_path}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
