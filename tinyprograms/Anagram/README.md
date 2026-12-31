# Anagram

Read two UTF-8 strings and print `true` if they contain exactly the same Unicode
code points with the same counts, regardless of order; otherwise print `false`.
For example, `abca` and `caba` are anagrams, while `aab` and `abb` are not.
Two empty strings are anagrams. The result is followed by a newline.

The file contains two LF-separated strings, with an optional final LF. Either
string may be empty; a file containing just LF represents two empty strings.
Spaces, tabs, carriage returns, punctuation, and NUL bytes all count as ordinary
characters. Case is preserved. No Unicode normalization is applied: `é` and
`e` followed by a combining accent are different code-point sequences.

Each implementation builds a character-count map for the first string, then
consumes those counts while reading the second. It rejects characters with no
remaining count and finally checks that the map is empty. Expected running time
is O(m+n), with O(k) additional space for k distinct code points; the commands
also store the input in memory. No library sort or multiset comparison is used.
Python rejects unequal code-point lengths before building the count map.
Go and Rust reject unequal UTF-8 byte lengths first; equal byte lengths still require
the complete code-point count comparison.

Invalid UTF-8, extra or missing lines, missing files, and incorrect arguments
produce a nonzero exit status.

From `tinyprograms/`, run the shared fixtures in all three languages:

```sh
python3 scripts/test.py --project Anagram
```

Requires Go, Python 3, Rust (`rustc` on PATH), and PyYAML for the existing runner.
These are original MIT-licensed local implementations using the line-input
conventions of the local EditDistance example and only standard libraries.
No external code, reference material, or new dependency was imported.
