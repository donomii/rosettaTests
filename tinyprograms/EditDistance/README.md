# Edit distance

Print the Levenshtein distance between two UTF-8 strings: the minimum number of
single-character insertions, deletions, or substitutions needed to change the
first string into the second. Each edit costs one. Swapping adjacent characters
costs two edits. For example, `stone` and `stony` have distance `1`.

The input file contains two strings separated by LF, with an optional final LF.
Either string may be empty; a file containing just LF represents two empty
strings. Spaces and carriage returns are ordinary characters. Files without a
separator or with additional lines are rejected. Invalid UTF-8, missing files,
and incorrect arguments also produce a nonzero exit status.

All three implementations compare Unicode code points, without case folding or
normalization. An emoji counts as one code point; a combining mark is a separate
code point. The result is a decimal integer followed by a newline.

The dynamic program stores the previous and current distance rows. For string
lengths m and n, it uses O(mn) time and O(min(m, n)) working space, in addition to loading
and decoding the input. The examples favor simple code over large-input speed.
All three implementations use the shorter string for the rows, measured in
Unicode code points.

From `tinyprograms/`, run the shared fixtures in Go, Python, and Rust:

```sh
python3 scripts/test.py --project EditDistance
```

Requires Go 1.21 or later, Python 3, Rust (`rustc` on PATH), and PyYAML for the
existing runner. These are original MIT-licensed local implementations using
only standard libraries. No external code, reference material, or new dependency
was imported.
