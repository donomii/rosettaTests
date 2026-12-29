# Run-length encoding

Compress consecutive equal Unicode code points into runs. All implementations
read an entire UTF-8 file, including whitespace and trailing newlines, and emit
one line per run: a decimal count followed by the code point as `U+` and at least
four uppercase hexadecimal digits. Empty input produces no output.

For example, the input `AAABB🙂🙂` produces:

```text
3 U+0041
2 U+0042
2 U+1F642
```

Using code points in the output makes spaces, newlines, digits, and emoji
unambiguous. This groups Unicode code points, not grapheme clusters, and does
not normalize text. The algorithm takes O(n) time and O(1) additional space
after loading the input. All programs reject invalid UTF-8.

Run all implementations against the same fixtures from `tinyprograms/`:

```sh
python3 scripts/test.py --project RunLengthEncoding
```

Requires Go, Rust (`rustc` on PATH), Python 3, and PyYAML for the shared runner. The implementations
themselves use only their language's standard library.

This is a local addition to rosettaTests, released under the MIT license; it is
not part of the original Tiny Programs snapshot.
