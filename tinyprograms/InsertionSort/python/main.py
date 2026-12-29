#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
from pathlib import Path
import re
import sys


def insertion_sort(values):
    for index in range(1, len(values)):
        value = values[index]
        position = index
        while position > 0 and values[position - 1] > value:
            values[position] = values[position - 1]
            position -= 1
        values[position] = value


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
    fields = Path(sys.argv[1]).read_text(encoding="utf-8").split()
    values = [parse_integer(field) for field in fields]
    insertion_sort(values)
    print(" ".join(str(value) for value in values))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
