#!/usr/bin/env python3
"""Write one funny deadline excuse to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The excuse is a fixed
string. The program writes it to the path given as the first argument,
or $OUTPUT_PATH, or /output/entry.txt by default, prints exactly the line
to stdout, and enforces the competition gate: 1 to 120 characters, not
only white space.
"""

import os
import sys
from pathlib import Path

ENTRY = "I was on my way when a goat ate my printed report, and the goat looked so proud I could not even be angry."

MIN_CHARS = 1
MAX_CHARS = 120
DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_PATH)


def validate(text: str) -> int:
    """Enforce the competition gate: 1 to 120 chars, not only white space.

    Returns the character count. Raises ValueError when the gate fails.
    """
    chars = len(text)
    if not (MIN_CHARS <= chars <= MAX_CHARS):
        raise ValueError(f"entry is {chars} characters, outside 1-120")
    if not text.strip():
        raise ValueError("entry is only white space")
    return chars


def write_entry(text: str, path: Path) -> int:
    """Validate the entry, write it to path, print it, return its length."""
    chars = validate(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(text)
    return chars


def main() -> int:
    try:
        write_entry(ENTRY, resolve_output_path())
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
