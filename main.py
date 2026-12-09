#!/usr/bin/env python3
"""Write the entry artifact: one late-for-the-meeting excuse, one line.

The text lives in entry.txt beside this file; it is copied verbatim to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). No clocks, no
randomness, no network: every run writes identical bytes.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_line():
    """Return the single line of entry text, stripped of edge whitespace."""
    with open(SOURCE, "r", encoding="utf-8") as fh:
        return fh.read().strip()


def main():
    line = load_line()
    # Gate: UTF-8, 1 to 140 characters, not only whitespace, one line.
    if not (1 <= len(line) <= 140) or "\n" in line:
        print("artifact fails the gate: %d chars" % len(line), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
