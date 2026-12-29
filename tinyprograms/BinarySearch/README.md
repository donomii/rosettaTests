# Binary search

Find the first occurrence of a target in an ascending list of integers. Print
its zero-based index, or `-1` when absent. Duplicates are allowed.

Input is a UTF-8 text file of whitespace-separated signed 64-bit decimal
integers: the target first, followed by the sorted list. A target with no list
represents an empty list. For example:

```text
7
1 3 7 7 9
```

All implementations print `2`. They reject missing targets, invalid or
out-of-range integers, and unsorted lists with a nonzero exit status.

The search uses a half-open interval and finds the first position whose value
is at least the target, then checks for equality. Search takes O(log n) time
and O(1) extra space; reading and validating the input takes O(n) time and space.
The algorithm is implemented directly, without library search functions.

Run the Go, Python, and Rust implementations against the shared fixtures from
`tinyprograms/`:

```sh
python3 scripts/test.py --project BinarySearch
```

Requires Go, Rust (`rustc` on PATH), Python 3, and PyYAML for the shared runner. The implementations use
only standard libraries. This is an MIT-licensed local addition to rosettaTests,
not part of the original Tiny Programs snapshot.
