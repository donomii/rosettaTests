# Rosetta Tests

Collections of small programs implemented in multiple languages, with shared
tests for comparing their behavior.

## Tiny Programs

[`tinyprograms/`](tinyprograms/) is a complete source snapshot of
[eatonphil/tinyprograms](https://github.com/eatonphil/tinyprograms), an MIT-licensed
Rosetta-style project with implementations and tests for:

- **Brainfuck**: an interpreter with a shared Hello World fixture.
- **AA tree**: a balanced binary tree with general and worst-case fixtures.
- **UUIDv4**: a generator checked by a Python test runner.
- **SHA-256**: a hash implementation with an expected-output fixture.

The snapshot includes 24 implementations across 11 languages. The original
source, tests, documentation, attribution, and license are preserved.
See [UPSTREAM.md](UPSTREAM.md) for provenance.

## Local examples

- **[Run-length encoding](tinyprograms/RunLengthEncoding/)**: Go and Python
  implementations with shared fixtures covering empty input, repeated and
  alternating characters, long runs, whitespace, and Unicode.
- **[Binary search](tinyprograms/BinarySearch/)**: Go and Python implementations
  that return the first matching index, with shared fixtures for duplicates,
  missing values, empty lists, boundaries, and signed 64-bit integers.
- **[Balanced brackets](tinyprograms/BalancedBrackets/)**: Go and Python stack-based
  checkers for parentheses, square brackets, and braces, with shared nesting and
  mismatch fixtures.
- **[Insertion sort](tinyprograms/InsertionSort/)**: Go and Python implementations
  with shared cases for duplicates, reverse order, empty input, and integer limits.
- **[Longest common prefix](tinyprograms/LongestCommonPrefix/)**: Go and Python
  implementations comparing lines by Unicode code point, with shared empty-line,
  whitespace, and multibyte-character cases.

The existing Brainfuck example also has a local
[Python implementation](tinyprograms/Brainfuck/python/) with focused interpreter
tests. The collection now has 35 implementations across 12 languages.

Run the local examples in both languages:

```sh
cd tinyprograms
python3 scripts/test.py --project RunLengthEncoding
python3 scripts/test.py --project BinarySearch
python3 scripts/test.py --project BalancedBrackets
python3 scripts/test.py --project InsertionSort
python3 scripts/test.py --project LongestCommonPrefix
```

## Run the Go implementations

Requires Go, Python 3, and the Python `PyYAML` package (`import yaml`).

```sh
cd tinyprograms
python3 scripts/test.py --language go
```

To run one task:

```sh
python3 scripts/test.py --language go --project Brainfuck
```

Omit `--language go` to run all implementations after installing their language
toolchains. The imported workflow lists upstream's toolchain setup, but lives
inside `tinyprograms/` and is not an active workflow for this repository.

These are educational implementations; see the upstream README for limitations.

To check Go Brainfuck loops and byte input/output, run
`go test main.go main_test.go` from `tinyprograms/Brainfuck/go/`.

## Test the fixture runner

From the repository root, run `python3 tinyprograms/scripts/test_runner_test.py`.
These regression tests check preparation failures, exit failures, and output
matching, including fixtures that expect empty output. Failed preparation stops
that implementation's remaining steps and fails the suite.
