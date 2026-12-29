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

- **[Run-length encoding](tinyprograms/RunLengthEncoding/)**: Go, Python, and Rust
  implementations with shared fixtures covering empty input, repeated and
  alternating characters, long runs, whitespace, and Unicode.
- **[Binary search](tinyprograms/BinarySearch/)**: Go, Python, and Rust implementations
  that return the first matching index, with shared fixtures for duplicates,
  missing values, empty lists, boundaries, and signed 64-bit integers.
- **[Balanced brackets](tinyprograms/BalancedBrackets/)**: Go, Python, and Rust stack-based
  checkers for parentheses, square brackets, and braces, with shared nesting and
  mismatch fixtures.
- **[Insertion sort](tinyprograms/InsertionSort/)**: Go, Python, and Rust implementations
  with shared cases for duplicates, reverse order, empty input, and integer limits.
- **[Longest common prefix](tinyprograms/LongestCommonPrefix/)**: Go, Python, and Rust
  implementations comparing lines by Unicode code point, with shared empty-line,
  whitespace, and multibyte-character cases.
- **[Edit distance](tinyprograms/EditDistance/)**: Go, Python, and Rust
  implementations counting insertions, deletions, and substitutions, with shared
  empty-string and Unicode fixtures.
- **[Palindrome](tinyprograms/Palindrome/)**: Go, Python, and Rust checkers that
  preserve every code point, with shared Unicode, whitespace, and empty cases.
- **[Merge sorted lists](tinyprograms/MergeSortedLists/)**: Go, Python, and Rust
  implementations preserving duplicates, with shared empty-list and integer-limit
  fixtures.
- **[Longest increasing subsequence](tinyprograms/LongestIncreasingSubsequence/)**:
  Go, Python, and Rust implementations with shared cases for duplicates, skipped
  values, decreasing input, and integer limits.
- **[Anagram](tinyprograms/Anagram/)**: Go, Python, and Rust character-count
  checkers with shared empty-string, repeated-character, and Unicode fixtures.

The existing Brainfuck example also has a local
[Python implementation](tinyprograms/Brainfuck/python/) with focused interpreter
tests, and the UUIDv4 example has a local
[Python generator](tinyprograms/UUIDv4/python/) using the shared UUID validator.
SHA-256 also has a local [Python implementation](tinyprograms/SHA256/python/)
that reads files in chunks using the standard library.
The collection now has 58 implementations across 12 languages.

Run the local examples in all three languages:

```sh
cd tinyprograms
python3 scripts/test.py --project RunLengthEncoding
python3 scripts/test.py --project BinarySearch
python3 scripts/test.py --project BalancedBrackets
python3 scripts/test.py --project InsertionSort
python3 scripts/test.py --project LongestCommonPrefix
python3 scripts/test.py --project EditDistance
python3 scripts/test.py --project Palindrome
python3 scripts/test.py --project MergeSortedLists
python3 scripts/test.py --project LongestIncreasingSubsequence
python3 scripts/test.py --project Anagram
```

## Run the Rust implementations

Every example now has a Rust implementation. Requires `rustc` on PATH, Python 3,
and PyYAML. If Rust was installed with rustup, load its environment first with
`. "$HOME/.cargo/env"` when needed.

```sh
cd tinyprograms
python3 scripts/test.py --language rust
```

The local Rust examples use only the standard library. The new
[SHA-256 port](tinyprograms/SHA256/rust/) retains attribution to the imported
MIT-licensed Go implementation and shares its fixtures.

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
To check Rust Brainfuck loops, byte arithmetic, and byte input/output, run
`python3 tinyprograms/Brainfuck/rust/test_main.py` from the repository root
with `rustc` on PATH. Its cells wrap modulo 256 in default and optimized builds,
and output preserves all 256 byte values. End of input sets the current cell to
zero, matching the Go and Python examples.

The shared UUIDv4 validator checks 200 samples and rejects duplicate values.
Run its regression tests from the repository root with
`python3 tinyprograms/UUIDv4/test_runner_test.py`.

## Test the fixture runner

From the repository root, run `python3 tinyprograms/scripts/test_runner_test.py`.
These regression tests check preparation failures, exit failures, and output
matching, including fixtures that expect empty output. Failed preparation stops
that implementation's remaining steps and fails the suite. Filters that match
no implementations also fail, so misspelled project or language names cannot
report a successful run. Project and language filters remain case-insensitive.
Each selected implementation must also have at least one shared input fixture
or a custom test runner; missing or empty test sets fail the suite.
