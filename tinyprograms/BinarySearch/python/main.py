#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import re
import sys
from pathlib import Path


def binary_search(values, target):
    low, high = 0, len(values)
    while low < high:
        middle = low + (high - low) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    if low < len(values) and values[low] == target:
        return low
    return -1


def parse_integer(field):
    if re.fullmatch(r"[+-]?[0-9]+", field) is None:
        raise ValueError(f"invalid signed 64-bit integer: {field!r}")
    number = int(field, 10)
    if not -(2**63) <= number < 2**63:
        raise ValueError(f"integer outside signed 64-bit range: {field!r}")
    return number


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py INPUT_FILE")
    fields = Path(sys.argv[1]).read_text(encoding="utf-8").split()
    if not fields:
        raise ValueError("input must contain a target integer")
    target, *values = [parse_integer(field) for field in fields]
    if any(values[i] < values[i - 1] for i in range(1, len(values))):
        raise ValueError("list must be sorted in ascending order")
    print(binary_search(values, target))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
