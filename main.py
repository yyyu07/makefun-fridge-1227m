#!/usr/bin/env python3
"""Your Fridge's Funniest One-Line Complaint About You.

Writes exactly one line (1-280 chars) to /output/entry.txt and prints it.
Falls back to ./entry.txt if /output is not writable.
"""

import os
import sys

# The fridge has been keeping notes. This is its one line.
LINE = (
    "You stare into me at 2 a.m. like I'm Netflix, close the door, "
    "then reopen it five minutes later — the leftovers didn't get a sequel."
)


def validate(line: str) -> str:
    """Enforce the brief: exactly one line, 1-280 characters."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("line must be exactly one line")
    if len(cleaned) > 280:
        raise ValueError(f"line is {len(cleaned)} chars; limit is 280")
    return cleaned


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, falling back to ./entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return path
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return path


def main() -> int:
    line = validate(LINE)
    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
