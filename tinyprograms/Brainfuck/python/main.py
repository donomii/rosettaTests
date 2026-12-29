#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""A Brainfuck interpreter with 30,000 wrapping byte cells."""

from pathlib import Path
import sys


def execute(source, input_stream, output_stream):
    program = bytes(value for value in source if value in b"><+-.,[]")
    jumps = {}
    stack = []
    for position, command in enumerate(program):
        if command == ord("["):
            stack.append(position)
        elif command == ord("]"):
            if not stack:
                raise ValueError("unmatched closing bracket")
            opening = stack.pop()
            jumps[opening] = position
            jumps[position] = opening
    if stack:
        raise ValueError("unmatched opening bracket")

    cells = bytearray(30_000)
    pointer = 0
    position = 0
    while position < len(program):
        command = program[position]
        if command == ord(">"):
            pointer += 1
        elif command == ord("<"):
            pointer -= 1
        elif command == ord("+"):
            cells[pointer] = (cells[pointer] + 1) % 256
        elif command == ord("-"):
            cells[pointer] = (cells[pointer] - 1) % 256
        elif command == ord("."):
            output_stream.write(bytes([cells[pointer]]))
        elif command == ord(","):
            value = input_stream.read(1)
            cells[pointer] = value[0] if value else 0
        elif command == ord("[") and cells[pointer] == 0:
            position = jumps[position]
        elif command == ord("]") and cells[pointer] != 0:
            position = jumps[position]
        if not 0 <= pointer < len(cells):
            raise ValueError("data pointer outside the 30,000-cell tape")
        position += 1


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: main.py PROGRAM_FILE")
    execute(Path(sys.argv[1]).read_bytes(), sys.stdin.buffer, sys.stdout.buffer)
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
