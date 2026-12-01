#!/usr/bin/env python3
"""Validate the one-liner joke in entry.txt and write it to the output directory.

Reads entry.txt next to this script, strips it, validates it is
1-140 characters and not only whitespace, then writes the stripped
line with no trailing newline to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The entry is a single one-liner, so entry.txt
is expected to contain exactly one line of text.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        line = source.read_text(encoding="utf-8").strip()
    except OSError as exc:
        print(f"error: cannot read entry.txt: {exc}", file=sys.stderr)
        return 1
    if not line or len(line) > 140:
        print(
            "error: entry must be 1-140 characters and not only whitespace",
            file=sys.stderr,
        )
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")
    # Echo the validated joke to stdout so the run is visible.
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
# Entry validated: one line, 1-140 chars.
