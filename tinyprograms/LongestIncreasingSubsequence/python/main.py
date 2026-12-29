#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
from pathlib import Path
import re
import sys


def longest_increasing_subsequence(values):
    lengths = [1] * len(values)
    best = 0
    for i, value in enumerate(values):
        for j in range(i):
            if values[j] < value:
                lengths[i] = max(lengths[i], lengths[j] + 1)
        best = max(best, lengths[i])
    return best


def parse_integer(field):
    if re.fullmatch(r"[+-]?[0-9]+", field) is None:
        raise ValueError(f"invalid signed 64-bit integer: {field!r}")
    value = int(field, 10)
    if not -(2**63) <= value < 2**63:
        raise ValueError(f"integer outside signed 64-bit range: {field!r}")
    return value


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py INPUT_FILE")
    text = Path(sys.argv[1]).read_bytes().decode("utf-8")
    values = [parse_integer(field) for field in text.split()]
    print(longest_increasing_subsequence(values))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
