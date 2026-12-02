# Bounds geometry reference

This lane reads `crates/gpui/src/geometry.rs` from Zed commit
`990565e563c9973425dac6dd72606b0d2dd9e21f` using `git show` (not the working
copy). It is independent of the older `pins.json` headless layout baseline.
The adapter checks the SHA-256 of the full geometry source before selecting
lines. No Cargo dependency or network access is needed once the blob is local.

Run from the suite root with Python 3 and a Rust 2024 compiler. The recorded
run used Python 3.15.2 and rustc 1.99.1 (58cf8f9c3; aarch64-apple-darwin).

```sh
set -e
for family in intersects join contains; do
  python3 adapters/bounds_intersects_rust.py --upstream-source ../zed \
    --family "$family" --cases "bounds_${family}_cases.json" > "/tmp/bounds-$family.ndjson"
  cmp "/tmp/bounds-$family.ndjson" "results/bounds-$family-reference.ndjson"
done
```

The two upstream `#[test]` bodies (`test_bounds_intersects` and `test_bounds_join`)
run unchanged before each probe. Test output goes to stderr; stdout is raw Rust
NDJSON. The probe passes `Bounds<f64>` in `(x, y, width, height)` order;
these are unitless values, not device pixels. Both tests passed. The first three
intersects cases correspond to upstream's overlap, disjoint and self assertions.
The first four join cases cover the operands of all five upstream assertions;
both join and union are observed for every pair. The remaining cases are
supplemental. Touching an edge was false, but a zero-width rectangle strictly
inside the other rectangle intersected. Joining two empty rectangles selected
the right operand; union still included both origins and extents.

The separate contains family pairs each rectangle with an `(x, y)` point and
calls `Bounds::contains`. These seven probes are supplemental; they are not a
third upstream test. The right and bottom edges were excluded while the top-left
corner was included. This measures the geometry predicate, not button dispatch.

The source slice compiles the upstream structs with standard derives, the
necessary impl headers and method bodies (including helpers), without the
unrelated crate imports, external derives or docs. This executes the pinned
geometry methods and tests, not a reconstruction of their formulas. It does
not run the GPUI crate as a whole, doctests, UI dispatch, layout or rendering.
The local sparse checkout lacks other Cargo workspace members; the available
compiler also differs from Zed's full-project Rust 1.100.0 toolchain.

| SHA-256 | Artifact |
| --- | --- |
| `247ef5ac27b41ddc340719fd33ca6335004739d0dae7a94f835e096d9542d880` | pinned upstream geometry.rs |
| `9defa96202ddd6563e1609890d4574ca1908364020a7d83f1f9185f38a835017` | bounds_intersects_cases.json |
| `477b6b4cc860689d73429c19b5cd5e83b2f2770578712930cbe7004b713a3392` | results/bounds-intersects-reference.ndjson (9 rows) |
| `ab32f6f223ddfc7f1230ac395c245ec12a09217795d35d76b3b28426f53e7b08` | bounds_join_cases.json |
| `94d48184039d963b92a57b126c593e6646e9a2183595a547bf558963c57b791f` | results/bounds-join-reference.ndjson (8 rows) |
| `fa9e1c773d72a4cb9f341903221babba4988549d94efed03042bba38be65b407` | bounds_contains_cases.json |
| `c7c0ca6e0d0a72be194b17629cb75809d564f0ddf72fd3398699ba9ae3b5cebe` | results/bounds-contains-reference.ndjson (7 rows) |
