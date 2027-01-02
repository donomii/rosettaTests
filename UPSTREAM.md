# Imported project provenance

- Project: **Tiny Programs: Rosetta code for implementations**
- Repository: https://github.com/eatonphil/tinyprograms
- Upstream commit: `140012e86a76a20637cd6a0553d259abf31ac99f`
- Imported on: 2026-12-28
- Destination: `tinyprograms/`
- License: MIT; copyright 2023 Phil Eaton. Full notice preserved in
  [`tinyprograms/LICENSE.MD`](tinyprograms/LICENSE.MD).
- Import method: the original snapshot copied all 118 tracked files and their
  executable permissions. A subsequent merge connects all 56 upstream commits
  through the imported revision to this repository's `main` history, retaining
  their original commit IDs, authors, dates, and messages. The merge keeps the
  existing `tinyprograms/` files and local changes. This is a regular directory,
  not a submodule; no history was squashed or rewritten.
- Local modifications: `tinyprograms/UUIDv4/go/program.yaml` uses the qualified
  module name `github.com/donomii/rosettaTests/tinyprograms/uuid` instead of
  `uuid`, avoiding an ambiguous import with `/usr/lib/go/src/uuid` in the local
  Go toolchain. `tinyprograms/scripts/test.py` now marks execution errors as test
  failures even when the fixture expects empty output (fixed on 2026-12-29).
  It also fails the suite and skips an implementation's remaining steps after
  a preparation failure, preventing stale executables from masking build errors.
  It rejects project or language selections that match no implementations,
  preventing empty selections from reporting success. It also rejects selected
  implementations without shared input fixtures or a custom test runner,
  including directories containing only expected-output files. The fixes and
  regression tests are original MIT-licensed local work; no external material
  was imported.
  Fixture paths substituted into run commands are shell-quoted to support spaces
  and apostrophes (fixed on 2026-12-30).
  Expected output files are read without newline translation so embedded carriage
  returns are compared consistently with program output (fixed on 2026-12-30).
  Expected output is explicitly decoded as UTF-8, including under an ASCII locale
  (fixed on 2027-01-01 with an original MIT-licensed regression test).
  Program manifests are also explicitly decoded as UTF-8, covering Unicode
  comments and metadata under an ASCII locale (fixed on 2027-01-02).
  `tinyprograms/Brainfuck/go/main.go` resumes at the instruction immediately
  after a skipped loop, fixing an off-by-one jump on 2026-12-29.
  Its output instruction also writes raw bytes instead of expanding values
  above 127 into UTF-8, fixed on the same date.
  `tinyprograms/Brainfuck/rust/main.rs` uses explicit wrapping byte addition and
  subtraction, avoiding overflow panics in default builds (fixed on 2026-12-29).
  Its output instruction writes raw bytes instead of expanding bytes above 127
  into UTF-8, fixed on the same date.
  It also resumes immediately after a skipped loop, fixing an off-by-one jump
  on 2026-12-29.
  End of input sets the current cell to zero instead of panicking, matching
  the local Go and Python behavior (fixed on 2026-12-30).
  `tinyprograms/UUIDv4/test_runner.py` rejects duplicate values across its 200
  samples, preventing constant or repeating generators from passing validation
  (fixed on 2026-12-29).
  The other 113 upstream files are unchanged.
- Local additions: `tinyprograms/RunLengthEncoding/` and `tinyprograms/BinarySearch/`
  contain original Go and Python examples, shared test fixtures, and documentation
  added on 2026-12-28.
  These additions are MIT-licensed and are not attributed to upstream.
  The original MIT-licensed run-length encoding `replacement_character` fixture
  added on 2026-12-30 checks that literal U+FFFD characters are accepted and counted.
  The original MIT-licensed `unicode_maximum` fixture added on 2026-12-31 checks
  U+10FFFF input and six-digit hexadecimal output.
  The original MIT-licensed `leading_nul` fixture added on 2027-01-02 checks
  that an initial U+0000 run is counted before a different character.
  The original MIT-licensed binary-search `mixed_whitespace` fixture added on
  2026-12-31 checks a target sharing a line with values and mixed separators.
- `tinyprograms/scripts/test_runner_test.py` contains original MIT-licensed
  regression tests for the fixture runner, added on 2026-12-29.
  Custom validator paths and their program command arguments are passed directly
  instead of through a shell, preserving spaces and quotes (fixed on 2026-12-30).
- `tinyprograms/UUIDv4/test_runner_test.py` contains original MIT-licensed
  regression tests for constant, repeating, distinct, and wrong-version UUID
  outputs, added on 2026-12-29, with a wrong-variant case added on 2026-12-30.
  A duplicate on the final, 200th sample is covered as of 2027-01-02.
  It uses only Python's standard library and
  original test generators; no external material or dependency was imported.
- `tinyprograms/Brainfuck/python/` contains an original MIT-licensed interpreter,
  unit tests, and documentation added on 2026-12-29. It reuses the existing
  upstream Hello World fixture through the shared runner; no new external
  materials or dependencies were imported.
- `tinyprograms/Brainfuck/go/main_test.go` contains original MIT-licensed loop
  and byte-I/O regression tests added on 2026-12-29, including all 256 byte values.
  The fixes use only the already imported
  MIT-licensed source and original test programs.
- `tinyprograms/Brainfuck/rust/test_main.py` contains original MIT-licensed
  interpreter regression tests added on 2026-12-29 for increment/decrement
  wrapping, skipped and nested loops, loop termination after wrapping to zero,
  and raw output covering all 256 byte values. EOF regression cases were added
  on 2026-12-30 for empty input, repeated reads, clearing cells, and loop
  termination. It uses only the existing toolchain, Python standard library,
  and original test programs.
- `tinyprograms/BalancedBrackets/` contains original MIT-licensed Go and Python
  examples, shared fixtures, and documentation added on 2026-12-29. No external
  materials or new dependencies were imported.
  The original MIT-licensed `fullwidth_lookalikes` fixture added on 2026-12-30
  checks that non-ASCII bracket lookalikes are ignored without normalization.
  The original MIT-licensed `embedded_nul` fixture added on 2027-01-01 checks
  that a NUL byte inside a bracket pair does not terminate the input.
- `tinyprograms/InsertionSort/` contains original MIT-licensed Go and Python
  examples, shared fixtures, and documentation added on 2026-12-29. Integer
  parsing follows the local BinarySearch example. No external code or new
  dependencies were imported.
  The original MIT-licensed `adjacent_large_integers` fixture added on 2026-12-31
  checks exact comparisons of adjacent integers above 2^53.

- `tinyprograms/LongestCommonPrefix/` contains original MIT-licensed Go and Python
  examples, shared fixtures, and documentation added on 2026-12-29. No external
  code, reference materials, or new dependencies were imported.
  The original MIT-licensed `embedded_carriage_return` fixture added on
  2026-12-30 checks that carriage returns inside the common prefix are preserved.
  The original MIT-licensed `case_sensitive` fixture added on 2027-01-02 checks
  that an uppercase/lowercase mismatch ends the common prefix.

- Rust implementations were added on 2026-12-29 to RunLengthEncoding,
  BinarySearch, BalancedBrackets, InsertionSort, and LongestCommonPrefix. These
  are original MIT-licensed implementations of the local examples, using the
  same shared fixtures and only Rust's standard library.
- `tinyprograms/SHA256/rust/` is an MIT-licensed adaptation of Phil Eaton's
  already imported [Go source](https://github.com/eatonphil/tinyprograms/blob/140012e86a76a20637cd6a0553d259abf31ac99f/SHA256/go/main.go),
  copyright 2023, at revision `140012e86a76a20637cd6a0553d259abf31ac99f`.
  The existing license notice and full original Git history are preserved.
  Eleven original shared fixtures cover empty input, short text, padding
  boundaries, multiple blocks, and all byte values. Expected digests were
  checked with the existing Python standard-library `hashlib.sha256`.
  No additional external project or dependency was imported.

- `tinyprograms/EditDistance/` contains original MIT-licensed Go, Python, and Rust
  implementations, shared edge-case fixtures, and documentation added on
  2026-12-29. No external code, reference material, or new dependency was imported.
  Python uses the shorter string for its working rows as of 2026-12-30, reducing
  auxiliary space to O(min(m, n)); this refinement is original MIT-licensed work.
  The same original MIT-licensed refinement was applied to Go on 2026-12-31.
  Rust also uses the shorter string by code-point count as of 2026-12-31.
  The original MIT-licensed `shifted_equal_length` fixture added on 2027-01-01
  checks that a deletion and insertion can beat substitutions for equal lengths.

- `tinyprograms/Palindrome/` contains original MIT-licensed Go, Python, and Rust
  implementations, shared fixtures, and documentation added on 2026-12-29.
  No external code, reference material, or new dependency was imported.
  The original MIT-licensed `leading_bom` fixture added on 2026-12-31 checks that
  a leading U+FEFF code point is preserved as content rather than discarded.
  Rust uses a double-ended code-point iterator instead of collecting a vector as
  of 2026-12-31; this original MIT-licensed refinement avoids an extra allocation.
  Go decodes code points from both ends without a rune slice as of 2027-01-01;
  this original MIT-licensed refinement also avoids an extra allocation.

- `tinyprograms/MergeSortedLists/` contains original MIT-licensed Go, Python, and
  Rust implementations, shared fixtures, and documentation added on 2026-12-29.
  Integer parsing follows the local InsertionSort example. No external code,
  reference material, or new dependency was imported.
  The original MIT-licensed `zero_padded_decimal` fixture added on 2026-12-30
  checks nonzero, zero-padded decimal input and canonical output.
  Python uses standard-library `itertools.islice` to avoid temporary tail copies
  as of 2027-01-02; this refinement is original MIT-licensed work.

- `tinyprograms/UUIDv4/python/` contains an original MIT-licensed generator and
  documentation added on 2026-12-29. It uses Python's existing standard-library
  `uuid.uuid4` and the already imported MIT-licensed
  [shared validator](https://github.com/eatonphil/tinyprograms/blob/140012e86a76a20637cd6a0553d259abf31ac99f/UUIDv4/test_runner.py),
  revision `140012e86a76a20637cd6a0553d259abf31ac99f`, copyright 2023 Phil Eaton.
  No external code, reference material, or new dependency was imported.

- `tinyprograms/LongestIncreasingSubsequence/` contains original MIT-licensed Go,
  Python, and Rust implementations, shared fixtures, and documentation added on
  2026-12-29. Integer parsing follows the local InsertionSort example. No external
  code, reference material, or new dependency was imported.
  The original MIT-licensed `best_before_end` fixture was added on 2026-12-30 to
  check a longest subsequence that ends before the final input value.
  The original MIT-licensed `adjacent_large_integers` fixture added on 2027-01-01
  checks exact integer comparisons when adjacent values exceed 2^53.

- `tinyprograms/SHA256/python/` contains an original MIT-licensed standard-library
  implementation and documentation added on 2026-12-29. It reads files in 64 KiB
  chunks and reuses the existing 12 shared fixtures, including the imported
  MIT-licensed alphabet fixture by Phil Eaton at upstream revision
  `140012e86a76a20637cd6a0553d259abf31ac99f`. No external code, reference material,
  or new dependency was imported.

- `tinyprograms/Anagram/` contains original MIT-licensed Go, Python, and Rust
  implementations, shared fixtures, and documentation added on 2026-12-30.
  Line-input conventions follow the local EditDistance example. No external
  code, reference material, or new dependency was imported.
  The original MIT-licensed `same_byte_counts` fixture checks different Unicode
  code-point multisets with identical UTF-8 byte counts (added on 2026-12-30).
  Python rejects unequal code-point lengths before counting as of 2026-12-31;
  this original MIT-licensed refinement avoids an unnecessary count map.
  Go rejects unequal UTF-8 byte lengths before counting as of 2026-12-31;
  this original MIT-licensed refinement retains the full code-point comparison.
  The same original MIT-licensed refinement was applied to Rust on 2027-01-01.

The upstream README explicitly describes the collection as similar to Rosetta
Code, with tests for the implementations. Its shared fixtures and language-specific
`program.yaml` build/run instructions make it suitable as a Rosetta test corpus.

## View the preserved history

```sh
git log --graph --oneline main
git log 140012e86a76a20637cd6a0553d259abf31ac99f
git log 140012e86a76a20637cd6a0553d259abf31ac99f -- AATree/go/main.go
```

Upstream commits retain their original root-relative paths; the current copy
lives under `tinyprograms/`. The full ancestry travels with a normal clone of
this repository. The local `tinyprograms` remote points to the upstream GitHub
repository for future fetches.
