#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
from itertools import islice
from pathlib import Path
import re
import sys


def parse_list(line):
    values = []
    for field in line.split():
        if re.fullmatch(r"[+-]?[0-9]+", field) is None:
            raise ValueError(f"invalid signed 64-bit integer: {field!r}")
        value = int(field, 10)
        if not -(2**63) <= value < 2**63:
            raise ValueError(f"integer outside signed 64-bit range: {field!r}")
        if values and value < values[-1]:
            raise ValueError("each list must be sorted in ascending order")
        values.append(value)
    return values


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(islice(left, i, None))
    result.extend(islice(right, j, None))
    return result


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py INPUT_FILE")
    lines = Path(sys.argv[1]).read_bytes().decode("utf-8").split("\n")
    if len(lines) == 3 and lines[-1] == "":
        lines.pop()
    if len(lines) != 2:
        raise ValueError("input must contain exactly two LF-separated lists")
    values = merge(parse_list(lines[0]), parse_list(lines[1]))
    print(" ".join(str(value) for value in values))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
