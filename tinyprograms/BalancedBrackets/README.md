# Balanced brackets

Read a UTF-8 text file and print `true` when every `(`, `[`, and `{` has a matching
closing bracket in the correct nesting order; otherwise print `false`. Empty
input is balanced. For example, `a(b[c]{d})` is balanced, while `([)]` is not.

All non-bracket characters are ignored. Quotes and comments have no special
meaning: this is a bracket checker, not a programming-language parser. A quoted
opening bracket still needs a matching closing bracket.

The implementations store expected closing brackets on a stack. Each closing
bracket must match the top of that stack. The check takes O(n) time and O(d)
extra space, where d is the maximum nesting depth; the command also loads the
input file into memory. Invalid UTF-8 and file or argument errors produce a
nonzero exit status. An unbalanced but valid input prints `false` and exits
successfully.

From `tinyprograms/`, run all implementations against the same fixtures:

```sh
python3 scripts/test.py --project BalancedBrackets
```

Requires Go, Rust (`rustc` on PATH), Python 3, and PyYAML for the shared runner. The implementations use
only standard libraries. This is an original MIT-licensed local addition to
rosettaTests; no external implementation or new dependency was imported.
