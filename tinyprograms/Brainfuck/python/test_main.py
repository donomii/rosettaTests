# SPDX-License-Identifier: MIT
from io import BytesIO
import unittest

from main import execute


class BrainfuckTests(unittest.TestCase):
    def run_program(self, source, input_bytes=b""):
        output = BytesIO()
        execute(source, BytesIO(input_bytes), output)
        return output.getvalue()

    def test_empty_program(self):
        self.assertEqual(self.run_program(b""), b"")

    def test_comments_are_ignored(self):
        self.assertEqual(self.run_program(b"comment\n+++ text ."), b"\x03")

    def test_nested_loops(self):
        self.assertEqual(self.run_program(b"++[>+++[>+++++++++++<-]<-]>>."), b"B")

    def test_zero_loop_runs_instruction_after_closing_bracket(self):
        self.assertEqual(self.run_program(b"[+]+."), b"\x01")

    def test_nested_zero_loop_is_skipped(self):
        self.assertEqual(self.run_program(b"[[+].]+."), b"\x01")

    def test_byte_cells_wrap_in_both_directions(self):
        self.assertEqual(self.run_program(b"-.+."), b"\xff\x00")

    def test_input_is_bytes_and_eof_sets_zero(self):
        self.assertEqual(self.run_program(b",.,.,.", b"A\xff"), b"A\xff\x00")

    def test_unmatched_brackets_are_rejected(self):
        for source in (b"[", b"]", b"[[+]", b"[]]"):
            with self.subTest(source=source), self.assertRaises(ValueError):
                self.run_program(source)

    def test_pointer_bounds_are_checked(self):
        for source in (b"<", b">" * 30_000):
            with self.subTest(direction=source[:1]), self.assertRaises(ValueError):
                self.run_program(source)


if __name__ == "__main__":
    unittest.main()
