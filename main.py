#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Prints the one-line entry to stdout and writes the exact same bytes
to entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to an output/
directory next to this script), so the judge's /output/entry.txt
matches stdout byte for byte. Standard library only.
"""

import os
import sys

ENTRY = (
    "I read all three paragraphs twice and felt every word, then "
    "replied \"k\" because a real answer would have meant admitting "
    "I had absolutely nothing to say."
)


def main() -> int:
    data = (ENTRY + "\n").encode("utf-8")
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
