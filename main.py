#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry (program/v1).

Writes the one-line pitch to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). Python 3 stdlib only, no network, deterministic.

Gate (kit RULES.txt): entry.txt must be UTF-8 text of 1 to 199
characters, not only whitespace. The program validates the line
before writing and round-trips the written file afterwards.
"""

import os
import shutil
import sys

LINE = (
    "Your daughter's wedding is at noon \u2014 four hundred years of "
    "immortality, and you'd miss it for a sunburn? "
    "SPF 100 puts you in the front row."
)

MAX_CHARS = 199


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d characters, over the %d cap"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    # The file holds the line plus one trailing newline; a scorer that
    # counts the whole file must still see at most MAX_CHARS characters.
    if len(line) + 1 > MAX_CHARS:
        raise ValueError(
            "entry line plus trailing newline is %d characters, "
            "over the %d cap" % (len(line) + 1, MAX_CHARS)
        )


def clean_output_dir(path: str) -> None:
    """Remove only the CONTENTS of the output folder, never the folder."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.remove(target)
        elif os.path.isdir(target):
            shutil.rmtree(target)


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    clean_output_dir(out_dir)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    with open(entry_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("round-trip mismatch: written file differs")
    print("wrote %s (%d chars)" % (entry_path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
