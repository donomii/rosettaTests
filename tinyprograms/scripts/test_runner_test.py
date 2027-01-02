#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Regression tests for the shared fixture runner."""

import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest

import yaml


class FixtureRunnerTests(unittest.TestCase):
    def run_fixture(self, source, expected, prepare=(), arguments=(),
                    fixture_layout="normal", fixture_name="case.txt", run_command=None,
                    environment=None, manifest_comment=""):
        scripts = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory(prefix="runner-test-", dir=scripts) as directory:
            root = Path(directory)
            project = root / ("Example's project" if fixture_layout == "custom" else "Example")
            language = project / "python"
            fixtures = project / "_tests"
            language.mkdir(parents=True)
            if fixture_layout not in ("missing", "custom"):
                fixtures.mkdir()
            (language / "main.py").write_text(source, encoding="utf-8")
            (language / "program.yaml").write_text(
                yaml.safe_dump({
                    "prepare": list(prepare),
                    "run": run_command or f"{shlex.quote(sys.executable)} main.py {{PROGRAM}}",
                }) + manifest_comment,
                encoding="utf-8",
            )
            if fixture_layout == "normal":
                (fixtures / fixture_name).write_text("", encoding="utf-8")
            if fixture_layout in ("normal", "orphaned"):
                (fixtures / (fixture_name + ".stdout")).write_text(expected, encoding="utf-8")
            if fixture_layout == "custom":
                validator = project / "test_runner.py"
                validator.write_text(
                    f"#!{sys.executable}\nimport subprocess\nimport sys\n"
                    f"assert subprocess.check_output(sys.argv[1], shell=True).decode() == {expected!r}\n",
                    encoding="utf-8",
                )
                validator.chmod(0o755)
            return subprocess.run(
                [sys.executable, str(scripts / "test.py"), *arguments],
                cwd=root,
                capture_output=True,
                text=True,
                env=os.environ | (environment or {}),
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

    def test_missing_test_definition_fails(self):
        result = self.run_fixture("print('hello')\n", "hello\n", fixture_layout="missing")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("No tests found for Example/python.", result.stdout)
        self.assertIn("Tests failed.", result.stdout)

    def test_empty_fixture_directory_fails(self):
        result = self.run_fixture("print('hello')\n", "hello\n", fixture_layout="empty")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("No tests found for Example/python.", result.stdout)

    def test_expected_output_without_input_does_not_count_as_a_test(self):
        result = self.run_fixture("print('hello')\n", "hello\n", fixture_layout="orphaned")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("No tests found for Example/python.", result.stdout)
        self.assertNotIn("All tests succeeded.", result.stdout)

    def test_matching_output_passes(self):
        result = self.run_fixture("print('hello')\n", "hello\n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_expected_output_preserves_embedded_carriage_return(self):
        result = self.run_fixture("print('hello\\rworld')\n", "hello\rworld\n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_unicode_expected_output_with_ascii_locale(self):
        result = self.run_fixture("print('\\u732b')\n", "猫\n", environment={
            "LC_ALL": "C", "PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0",
            "PYTHONIOENCODING": "utf-8",
        })
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_unicode_manifest_with_ascii_locale(self):
        result = self.run_fixture("print('hello')\n", "hello\n",
                                  manifest_comment="# Unicode comment: 猫\n", environment={
            "LC_ALL": "C", "PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0",
            "PYTHONIOENCODING": "utf-8",
        })
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_fixture_path_with_spaces_and_apostrophe(self):
        result = self.run_fixture(
            "from pathlib import Path\nimport sys\n"
            "assert len(sys.argv) == 2\nassert Path(sys.argv[1]).is_file()\n"
            "print('hello')\n",
            "hello\n", fixture_name="case's sample.txt",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_mismatched_output_fails(self):
        result = self.run_fixture("print('wrong')\n", "hello\n")
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("Tests failed.", result.stdout)

    def test_custom_validator_path_and_command_with_quotes(self):
        result = self.run_fixture(
            "import sys\nassert sys.argv[1:] == ['quoted argument']\nprint('hello')\n",
            "hello\n", fixture_layout="custom",
            run_command=f"{shlex.quote(sys.executable)} main.py 'quoted argument'",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_unknown_project_fails(self):
        result = self.run_fixture("print('hello')\n", "hello\n",
                                  arguments=["--project", "Missing"])
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("No implementations matched", result.stdout)
        self.assertNotIn("All tests succeeded.", result.stdout)

    def test_unknown_language_fails(self):
        result = self.run_fixture("print('hello')\n", "hello\n",
                                  arguments=["--language", "Missing"])
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("No implementations matched", result.stdout)

    def test_project_without_requested_language_fails(self):
        result = self.run_fixture("print('hello')\n", "hello\n",
                                  arguments=["--project", "Example", "--language", "go"])
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("No implementations matched", result.stdout)

    def test_valid_filters_are_case_insensitive(self):
        result = self.run_fixture("print('hello')\n", "hello\n",
                                  arguments=["-p", "eXAMPLE", "-l", "PYTHON"])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Running case.txt for python", result.stdout)

    def test_failed_prepare_stops_later_steps_and_existing_program(self):
        python = shlex.quote(sys.executable)
        fail = "import sys; print('prepare failed'); sys.exit(7)"
        later = "import sys; print('later prepare ran'); sys.exit(9)"
        result = self.run_fixture("print('hello')\n", "hello\n", prepare=[
            f"{python} -c {shlex.quote(fail)}",
            f"{python} -c {shlex.quote(later)}",
        ])
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("prepare failed", result.stdout)
        self.assertIn("Tests failed.", result.stdout)
        self.assertNotIn("later prepare ran", result.stdout)
        self.assertNotIn("Running case.txt", result.stdout)

    def test_successful_prepare_runs_before_program(self):
        python = shlex.quote(sys.executable)
        prepare = "from pathlib import Path; Path('ready').write_text('hello')"
        result = self.run_fixture(
            "from pathlib import Path\nprint(Path('ready').read_text())\n",
            "hello\n",
            prepare=[f"{python} -c {shlex.quote(prepare)}"],
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
