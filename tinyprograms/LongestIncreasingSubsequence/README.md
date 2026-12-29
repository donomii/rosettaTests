# Longest increasing subsequence

Read whitespace-separated signed 64-bit decimal integers from a UTF-8 file.
Print the length of a longest strictly increasing subsequence, followed by a
newline. Values keep their input order, but may be skipped. Equal values cannot
extend a subsequence. Empty input produces `0`.

For example, `8 3 4 1 6 2 7` produces `4`: one longest subsequence is `3 4 6 7`.
The command prints only the length, not the subsequence itself.

The dynamic program records the best length ending at each position. Each
earlier, smaller value can extend its subsequence by one. The algorithm takes
O(n²) time and O(n) additional space, and favors simple code for small examples.
The command also stores the decoded input in memory.

An optional `+` or `-` is accepted on each integer. Invalid UTF-8, malformed or
out-of-range integers, missing files, and incorrect arguments produce a nonzero
exit status. Spaces, tabs, and line breaks separate values.

From `tinyprograms/`, run the shared fixtures in all three languages:

```sh
python3 scripts/test.py --project LongestIncreasingSubsequence
```

Requires Go, Python 3, Rust (`rustc` on PATH), and PyYAML for the existing runner.
These are original MIT-licensed local implementations using the integer parsing
conventions of the local InsertionSort example and only standard libraries.
No external code, reference material, or new dependency was imported.
