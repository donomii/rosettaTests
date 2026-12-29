#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Black-box regression tests for Rust Brainfuck byte arithmetic."""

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
                path = self.directory / (name + ".bf")
                path.write_text(program, encoding="ascii")
                result = subprocess.run(
                    [str(self.binary), str(path)],
                    capture_output=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, expected)


if __name__ == "__main__":
    unittest.main()
