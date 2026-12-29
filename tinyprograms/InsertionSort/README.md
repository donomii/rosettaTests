# Insertion sort

Read whitespace-separated signed 64-bit decimal integers from a UTF-8 file and
print them in ascending order, separated by single spaces and followed by a
newline. Empty input produces an empty line. Duplicate values are preserved.

For example, `3 -1 3 0` produces `-1 0 3 3`.

Starting with the second element, insert each value into the sorted prefix by
shifting larger values one position to the right. The sort is stable, takes
O(n²) time in the worst case and O(n) for sorted input, and uses O(1) extra space
for the sorting step. The command stores the input and formatted output in memory.

No implementation calls a library sort. Invalid or out-of-range integers,
missing files, and incorrect arguments produce a nonzero exit status.

From `tinyprograms/`, run all implementations against the shared fixtures:

```sh
python3 scripts/test.py --project InsertionSort
```

Requires Go, Rust (`rustc` on PATH), Python 3, and PyYAML for the shared runner. The implementations use
only standard libraries. This is an original MIT-licensed local example, using
the integer-parsing conventions of the local BinarySearch example. No external
code or new dependencies were imported.
