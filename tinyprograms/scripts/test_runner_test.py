#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Regression tests for the shared fixture runner."""

from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest

import yaml


class FixtureRunnerTests(unittest.TestCase):
    def run_fixture(self, source, expected):
        scripts = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory(prefix="runner-test-", dir=scripts) as directory:
            root = Path(directory)
            project = root / "Example"
            language = project / "python"
            fixtures = project / "_tests"
            language.mkdir(parents=True)
            fixtures.mkdir()
            (language / "main.py").write_text(source, encoding="utf-8")
            (language / "program.yaml").write_text(
                yaml.safe_dump({"run": f"{shlex.quote(sys.executable)} main.py {{PROGRAM}}"}),
                encoding="utf-8",
            )
            (fixtures / "case.txt").write_text("", encoding="utf-8")
            (fixtures / "case.txt.stdout").write_text(expected, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(scripts / "test.py")],
                cwd=root,
                capture_output=True,
                text=True,
                timeout=10,
            )

    def test_nonzero_exit_fails_even_when_empty_output_is_expected(self):
        result = self.run_fixture("raise SystemExit(7)\n", "")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("Tests failed.", result.stdout)

    def test_successful_empty_output_passes(self):
        result = self.run_fixture("pass\n", "")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("All tests succeeded.", result.stdout)

    def test_matching_output_passes(self):
        result = self.run_fixture("print('hello')\n", "hello\n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_mismatched_output_fails(self):
        result = self.run_fixture("print('wrong')\n", "hello\n")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("Tests failed.", result.stdout)


if __name__ == "__main__":
    unittest.main()
