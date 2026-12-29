# Rust SHA-256

Hash a file's raw bytes and print a lowercase hexadecimal digest. The program
uses only the Rust standard library and buffers the input and its padded copy.
Missing files and incorrect arguments produce a nonzero exit status.

This MIT-licensed adaptation is based on the already imported Go implementation
by Phil Eaton, copyright 2023. Its public source is
[SHA256/go/main.go](https://github.com/eatonphil/tinyprograms/blob/140012e86a76a20637cd6a0553d259abf31ac99f/SHA256/go/main.go),
at revision `140012e86a76a20637cd6a0553d259abf31ac99f`. The
[original MIT notice](../../LICENSE.MD) and entire upstream Git history remain
in this repository. No external dependency or additional project was imported.

The Rust implementation uses explicit wrapping arithmetic. Shared fixtures
cover empty input, short text, padding boundaries, multiple blocks, and raw
byte values; the new expected digests were checked with Python's standard-library
`hashlib.sha256`. These are functional correctness tests.

From `tinyprograms/`, with `rustc` on PATH:

```sh
python3 scripts/test.py --project SHA256 --language rust
```
