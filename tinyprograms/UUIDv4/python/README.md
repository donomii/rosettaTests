# Python UUIDv4

Generate one random version-4 UUID with Python's standard-library `uuid.uuid4`.
Print its lowercase, hyphen-separated representation followed by a newline.
The program takes no input file and requires no additional packages.

From `tinyprograms/`, run the shared validator:

```sh
python3 scripts/test.py --project UUIDv4 --language python
```

The existing MIT-licensed upstream `test_runner.py` checks 200 generated UUIDs
for valid formatting, version, and variant bits, and rejects duplicate values.
The shared runner requires PyYAML, as for the other examples.

This is an original MIT-licensed local addition to rosettaTests. No external
code, reference material, or new dependency was imported. The shared validator
is from the already imported Tiny Programs revision
`140012e86a76a20637cd6a0553d259abf31ac99f`, copyright 2023 Phil Eaton; its
[MIT notice](../../LICENSE.MD) and original Git history are preserved.
