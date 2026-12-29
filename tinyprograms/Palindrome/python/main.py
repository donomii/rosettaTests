#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
from pathlib import Path
import sys


def palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py INPUT_FILE")
    text = Path(sys.argv[1]).read_bytes().decode("utf-8")
    print("true" if palindrome(text) else "false")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
