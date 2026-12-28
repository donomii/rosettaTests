# Imported project provenance

- Project: **Tiny Programs: Rosetta code for implementations**
- Repository: https://github.com/eatonphil/tinyprograms
- Upstream commit: `140012e86a76a20637cd6a0553d259abf31ac99f`
- Imported on: 2026-12-28
- Destination: `tinyprograms/`
- License: MIT; copyright 2023 Phil Eaton. Full notice preserved in
  [`tinyprograms/LICENSE.MD`](tinyprograms/LICENSE.MD).
- Import method: clone upstream and copy all 118 tracked files, preserving their
  contents and executable permissions. The upstream `.git` directory is omitted;
  this is a regular directory, not a submodule.
- Local modifications: `tinyprograms/UUIDv4/go/program.yaml` uses the qualified
  module name `github.com/donomii/rosettaTests/tinyprograms/uuid` instead of
  `uuid`, avoiding an ambiguous import with `/usr/lib/go/src/uuid` in the local
  Go toolchain. The other 117 upstream files are unchanged.
- Local additions: `tinyprograms/RunLengthEncoding/` contains original Go and
  Python examples, shared test fixtures, and documentation added on 2026-12-28.
  These additions are MIT-licensed and are not attributed to upstream.

The upstream README explicitly describes the collection as similar to Rosetta
Code, with tests for the implementations. Its shared fixtures and language-specific
`program.yaml` build/run instructions make it suitable as a Rosetta test corpus.
