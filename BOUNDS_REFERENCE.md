# Bounds geometry reference

Families `bounds-intersects`, `bounds-join`, and `bounds-contains` are recorded
by building the real `gpui` crate from a full Zed checkout at
`990565e563c9973425dac6dd72606b0d2dd9e21f`, with `test-support` enabled, using
Rust 1.100.1 on `aarch64-apple-darwin`. See [ORACLE.md](ORACLE.md) for the
installation, recording, and provenance procedure.

The probe binary constructs `Bounds<f64>` through the public struct fields and
calls the public `intersects`, `join`, `union`, and `contains` methods. It reads
`(x, y, width, height)` pairs from stdin and emits one JSON object per line.
Before probing, the recorder runs the original upstream unit tests:

```sh
cargo test -p gpui --lib --locked -- geometry::tests::
```

`test_bounds_intersects`, `test_bounds_join`, and `test_pixels_to_i32` pass;
513 tests are filtered out. Raw observations are
`results/bounds-*-reference.ndjson`, and the toolchain, revision, lock, and
canonical test-outcome digests are in `results/provenance/bounds-*.json`.

The first three intersects cases correspond to upstream's overlap, disjoint,
and self assertions. The first four join cases cover the operands of all five
upstream assertions; both `join` and `union` are observed for every pair. The
remaining cases are supplemental. Touching an edge is false, while a zero-width
rectangle strictly inside the other rectangle intersects. Joining two empty
rectangles selects the right operand; union still includes both origins and
extents.

The `bounds-contains` probes exercise the upstream method, not an upstream test
declaration, and are excluded from compatibility. The full-build observations
are value-identical to the retired source-slice recording, so the candidate
corpus did not move when the oracle changed.
