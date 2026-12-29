# Python SHA-256

Read a file's raw bytes and print its SHA-256 digest as 64 lowercase hexadecimal
digits followed by a newline. The implementation uses Python's standard-library
`hashlib` and reads in 64 KiB chunks, so it does not load the entire file into
memory. Empty files and binary data are accepted. Missing files, incorrect
arguments, and file-read errors produce a nonzero exit status.

From `tinyprograms/`, run the existing shared fixtures:

```sh
python3 scripts/test.py --project SHA256 --language python
```

Omit `--language python` to compare Go, Python, and Rust on the same 12 fixtures,
covering empty input, short text, padding boundaries, multiple blocks, and raw
byte values. These tests check functional correctness.

Requires Python 3.8 or later, and PyYAML for the existing shared runner. This is
an original MIT-licensed local addition, using only the existing Python standard
library. No external code, reference material, or new dependency was imported.
The original upstream alphabet fixture remains MIT-licensed, copyright 2023
Phil Eaton, with its [notice](../../LICENSE.MD) and Git history preserved.
