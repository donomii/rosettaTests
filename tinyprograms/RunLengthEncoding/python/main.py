#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import sys
from pathlib import Path


def encode(text):
    previous = None
    count = 0
    for character in text:
        if count and character != previous:
            yield count, previous
            count = 0
        previous = character
        count += 1
    if count:
        yield count, previous


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py INPUT_FILE")
    # Decode bytes directly to preserve CRLF and other newline sequences.
    text = Path(sys.argv[1]).read_bytes().decode("utf-8")
    for count, character in encode(text):
        print(f"{count} U+{ord(character):04X}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
