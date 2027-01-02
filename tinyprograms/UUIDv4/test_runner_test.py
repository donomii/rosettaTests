#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Black-box regression tests for the shared UUID validator."""

from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest


class UUIDValidatorTests(unittest.TestCase):
    def run_generator(self, source):
        project = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory(prefix="validator-test-", dir=project) as directory:
            root = Path(directory)
            generator = root / "generator.py"
            generator.write_text(source, encoding="utf-8")
            command = shlex.join([sys.executable, str(generator)])
            return subprocess.run(
                [sys.executable, str(project / "test_runner.py"), command],
                cwd=root, capture_output=True, text=True, timeout=30,
            )

    def counter_source(self, period):
        return (
            "from pathlib import Path\n"
            "counter = Path('counter')\n"
            "index = int(counter.read_text()) if counter.exists() else 0\n"
            "counter.write_text(str(index + 1))\n"
            f"print(f'00000000-0000-4000-8000-{{index % {period}:012x}}')\n"
        )

    def test_constant_uuid_fails(self):
        result = self.run_generator("print('00000000-0000-4000-8000-000000000001')\n")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("Duplicate UUID", result.stderr)

    def test_nonconsecutive_duplicate_fails(self):
        result = self.run_generator(self.counter_source(2))
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("Duplicate UUID", result.stderr)

    def test_duplicate_on_final_sample_fails(self):
        result = self.run_generator(self.counter_source(199))
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("Duplicate UUID", result.stderr)

    def test_200_distinct_valid_uuids_pass(self):
        result = self.run_generator(self.counter_source(200))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_wrong_version_still_fails(self):
        result = self.run_generator("print('00000000-0000-5000-8000-000000000001')\n")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("wanted", result.stderr)

    def test_wrong_variant_fails(self):
        result = self.run_generator("print('00000000-0000-4000-0000-000000000001')\n")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("wanted", result.stderr)


if __name__ == "__main__":
    unittest.main()
