#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, spoken by a pillow in its own defence.

The pillow is not denying the lateness. It is pleading a lesser charge:
it kept its owner asleep through the dangerous hours, and being late
was simply the cheaper of the two consequences on offer that night.
"""

import os
import sys

LINE = (
    "I didn't keep you asleep — I kept you from texting your ex at 3 a.m.; "
    "being late was the cheaper consequence."
)

MAX_CHARS = 160


def output_dir() -> str:
    """Where the grader expects the entry; overridable for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_line(line: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not line.strip():
        raise ValueError("the pillow has nothing to say")
    if "\n" in line or "\r" in line:
        raise ValueError("one line means one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8


def write_entry(line: str, directory: str) -> str:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def verify(path: str, line: str) -> None:
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != line + "\n":
        raise ValueError("entry on disk does not match the line intended")


def main() -> int:
    check_line(LINE)
    path = write_entry(LINE, output_dir())
    verify(path, LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
