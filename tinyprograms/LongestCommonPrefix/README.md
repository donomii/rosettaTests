# Longest common prefix

Read UTF-8 strings, one per LF-delimited line, from a file. Print the longest
prefix shared by every string, followed by a newline. For example, the lines
`flower`, `flow`, and `flight` produce `fl`.

A final LF terminates the last line without adding an extra empty string.
Other blank lines are empty strings, so they make the common prefix empty.
An empty file also produces an empty line; a single string is its own prefix.
Spaces and carriage returns are ordinary characters and are preserved.

All implementations compare Unicode code points, without normalization or
case folding. They never return part of a UTF-8 character. The algorithm starts
with the first string and shortens the prefix while comparing each subsequent
string. It takes O(n) time in the total input size and stores the input in memory.
Invalid UTF-8, missing files, and incorrect arguments produce a nonzero exit status.

From `tinyprograms/`, run the shared fixtures in all three languages:

```sh
python3 scripts/test.py --project LongestCommonPrefix
```

Requires Go, Rust (`rustc` on PATH), Python 3, and PyYAML for the existing runner. This is an original
MIT-licensed local example using only standard libraries. No external code,
reference materials, or new dependencies were imported.
