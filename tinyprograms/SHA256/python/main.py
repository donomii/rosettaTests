#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import hashlib
from pathlib import Path
import sys


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py INPUT_FILE")
    digest = hashlib.sha256()
    with Path(sys.argv[1]).open("rb") as source:
        while block := source.read(65536):
            digest.update(block)
    print(digest.hexdigest())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
