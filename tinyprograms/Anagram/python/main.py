#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
from pathlib import Path
import sys


def anagram(left, right):
    if len(left) != len(right):
        return False
    counts = {}
    for character in left:
        counts[character] = counts.get(character, 0) + 1
    for character in right:
        if character not in counts:
            return False
        counts[character] -= 1
        if counts[character] == 0:
            del counts[character]
    return not counts


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py INPUT_FILE")
    lines = Path(sys.argv[1]).read_bytes().decode("utf-8").split("\n")
    if len(lines) == 3 and lines[-1] == "":
        lines.pop()
    if len(lines) != 2:
        raise ValueError("input must contain exactly two LF-separated strings")
    print("true" if anagram(*lines) else "false")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
