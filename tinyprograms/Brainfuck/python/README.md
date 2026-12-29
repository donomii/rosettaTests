# Python Brainfuck interpreter

Uses 30,000 zero-initialized byte cells. Arithmetic wraps modulo 256; input and
output use raw bytes. End of input sets the current cell to zero. Non-command
bytes are ignored. Unmatched brackets and moves outside the tape are errors.
Matching brackets are indexed before execution, so loop jumps take constant time.

From `tinyprograms/`, run the shared fixture and the Python-specific edge cases:

```sh
python3 scripts/test.py --project Brainfuck --language python
python3 -m unittest discover -s Brainfuck/python -p 'test_*.py'
```

The interpreter and its unit tests use only Python's standard library. The shared
runner also requires PyYAML. This original MIT-licensed implementation was added
locally to rosettaTests; it was not part of the upstream Tiny Programs snapshot.
