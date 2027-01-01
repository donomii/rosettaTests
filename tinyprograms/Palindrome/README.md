# Palindrome

Read an entire UTF-8 file and print `true` if its Unicode code points read the
same forwards and backwards; otherwise print `false`. Empty input and a single
code point are palindromes. For example, `abccba` and `猫😀猫` produce `true`,
while `abca` produces `false`.

Every character matters, including spaces, punctuation, NUL bytes, and trailing
newlines. Case is preserved: `Aa` is not a palindrome. No Unicode normalization
is applied, and combining marks count separately from their base characters.
The result is followed by a newline. Invalid UTF-8, missing files, and incorrect
arguments produce a nonzero exit status.

The implementations compare characters from opposite ends and stop at the
first mismatch. They take O(n) time. All load the input into memory. Go decodes
code points from either end, Python indexes its decoded string, and Rust uses
a double-ended code-point iterator. The comparisons use O(1) extra space beyond
the input string.

From `tinyprograms/`, run all three implementations against the shared fixtures:

```sh
python3 scripts/test.py --project Palindrome
```

Requires Go, Python 3, Rust (`rustc` on PATH), and PyYAML for the existing runner.
These are original MIT-licensed local implementations using only standard
libraries. No external code, reference material, or new dependency was imported.
