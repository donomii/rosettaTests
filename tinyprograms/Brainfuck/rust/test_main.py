#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Black-box regression tests for Rust Brainfuck arithmetic, output, and loops."""

from pathlib import Path
import subprocess
import tempfile
import unittest


class InterpreterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = Path(__file__).resolve().parent
        temporary = tempfile.TemporaryDirectory(prefix="interpreter-test-", dir=source)
        cls.addClassCleanup(temporary.cleanup)
        cls.directory = Path(temporary.name)
        cls.binary = cls.directory / "brainfuck"
        subprocess.run(
            ["rustc", str(source / "main.rs"), "-o", str(cls.binary)],
            check=True, capture_output=True, timeout=30,
        )

    def assert_output(self, program, expected, input_bytes=b""):
        path = self.directory / "program.bf"
        path.write_text(program, encoding="ascii")
        result = subprocess.run(
            [str(self.binary), str(path)], input=input_bytes,
            capture_output=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, expected)

    def test_byte_arithmetic(self):
        cases = [
            ("ordinary_increment", "+" * 65 + ".", b"A"),
            ("increment_wraps_to_zero", "+" * 256 + ".", b"\x00"),
            ("decrement_wraps_to_zero", "-" * 256 + ".", b"\x00"),
            ("underflow_then_increment", "-" + "+" * 66 + ".", b"A"),
            ("wrap_to_zero_ends_loop", "+[" + "+" * 255 + "].", b"\x00"),
        ]
        for name, program, expected in cases:
            with self.subTest(name=name):
                self.assert_output(program, expected)

    def test_raw_byte_output(self):
        all_bytes = bytes(range(256))
        cases = [
            ("wrapped_high_byte", "-.", b"", b"\xff"),
            ("high_bit_boundary", "+" * 127 + ".+.", b"", b"\x7f\x80"),
            ("all_byte_values", ",." * 256, all_bytes, all_bytes),
        ]
        for name, program, input_bytes, expected in cases:
            with self.subTest(name=name):
                self.assert_output(program, expected, input_bytes)

    def test_loop_skipping(self):
        cases = [
            ("zero_loop_followed_by_increment", "[]+.", b"\x01"),
            ("nested_zero_loop", "[[+]]+.", b"\x01"),
            ("zero_loop_inside_running_loop", "+[>[-]<-]", b""),
            ("nonzero_loop", "+++[-]+.", b"\x01"),
            ("zero_loop_at_end", "[]", b""),
        ]
        for name, program, expected in cases:
            with self.subTest(name=name):
                self.assert_output(program, expected)


if __name__ == "__main__":
    unittest.main()
