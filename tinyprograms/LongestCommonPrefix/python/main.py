#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
from pathlib import Path
import sys


def common_prefix(lines):
    if not lines:
        return ""
    prefix = lines[0]
    for line in lines[1:]:
        matched = 0
        for left, right in zip(prefix, line):
            if left != right:
                break
            matched += 1
        prefix = prefix[:matched]
        if not prefix:
            break
    return prefix


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py INPUT_FILE")
    text = Path(sys.argv[1]).read_bytes().decode("utf-8")
    lines = text.removesuffix("\n").split("\n") if text else []
    print(common_prefix(lines))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
