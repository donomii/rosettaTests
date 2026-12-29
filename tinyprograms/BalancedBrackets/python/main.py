#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
from pathlib import Path
import sys


def balanced(text):
    closing = {"(": ")", "[": "]", "{": "}"}
    expected = []
    for character in text:
        if character in closing:
            expected.append(closing[character])
        elif character in ")]}":
            if not expected or expected.pop() != character:
                return False
    return not expected


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py INPUT_FILE")
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    print("true" if balanced(text) else "false")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
