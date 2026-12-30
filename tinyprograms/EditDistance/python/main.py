#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
from pathlib import Path
import sys


def distance(left, right):
    if len(right) > len(left):
        left, right = right, left
    previous = list(range(len(right) + 1))
    for i, a in enumerate(left, 1):
        current = [i]
        for j, b in enumerate(right, 1):
            current.append(min(previous[j] + 1, current[j - 1] + 1,
                               previous[j - 1] + (a != b)))
        previous = current
    return previous[-1]


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py INPUT_FILE")
    lines = Path(sys.argv[1]).read_bytes().decode("utf-8").split("\n")
    if len(lines) == 3 and lines[-1] == "":
        lines.pop()
    if len(lines) != 2:
        raise ValueError("input must contain exactly two LF-separated strings")
    print(distance(*lines))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
