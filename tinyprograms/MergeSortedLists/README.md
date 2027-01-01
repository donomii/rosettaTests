# Merge sorted lists

Merge two ascending lists of signed 64-bit decimal integers. Print the merged
list in ascending order, separated by single spaces and followed by a newline.
Duplicate values are preserved. For example, `1 3 3` and `2 3 4` produce
`1 2 3 3 3 4`.

The UTF-8 input file contains two LF-separated lines, with an optional final LF.
Each line is one list of whitespace-separated integers. Either list may be
empty; a file containing just LF represents two empty lists and produces an
empty output line. A leading `+` or `-` is allowed, and output uses canonical
decimal notation. Spaces, tabs, and CRLF line endings are accepted.

Invalid UTF-8, invalid or out-of-range integers, unsorted lists, extra or missing
lines, missing files, and incorrect arguments produce a nonzero exit status.

Each implementation advances a pointer through each list, choosing the smaller
next value and choosing the left list on ties. It appends any unconsumed tail
after one list ends. No library sort or merge is used. Merging takes O(m+n)
time and O(m+n) space for the result; input and formatted output are also held
in memory.
Python iterates over the remaining tail without making a temporary list slice.

From `tinyprograms/`, run all three implementations against the shared fixtures:

```sh
python3 scripts/test.py --project MergeSortedLists
```

Requires Go, Python 3, Rust (`rustc` on PATH), and PyYAML for the existing runner.
These are original MIT-licensed local implementations using the integer parsing
conventions of the local InsertionSort example and only standard libraries.
No external code, reference material, or new dependency was imported.
