# Pixel quantization reference

Family: `pixels-to-i32`. Upstream declaration:
`test:crates/gpui/src/geometry.rs::test_pixels_to_i32` at
`zed-industries/zed@990565e563c9973425dac6dd72606b0d2dd9e21f`.

## Recording

`adapters/pixels_to_i32_rust.py` reads the pinned `geometry.rs` blob, checks its
SHA-256 (`247ef5ac…`), and compiles only the unchanged `Pixels` struct, its
`to_i32` method, the `px` constructor, and the original test body. The probe
binary runs `test_pixels_to_i32` before replaying any input, so a broken slice
cannot produce observations.

```sh
python3 adapters/pixels_to_i32_rust.py --upstream-source ../zed \
  --cases pixels_to_i32_cases.json > results/pixels-to-i32-reference.ndjson
```

Outputs are byte-identical on replay against the same pin. The recorded
observations are committed and bound by SHA-256 in each replay manifest.

## Semantics

`Pixels::to_i32` is `self.0 as i32`: truncate toward zero, saturate out of
range, and map NaN to zero. The seven cases include both finite directions,
`f32::MAX`, `f32::MIN`, both infinities, and NaN.

The candidate has no `Pixels` type. Its adapter calls `Double::to_int` on the
same numerals; MoonBit's conversion has the same truncating, saturating, and
NaN behavior on all four targets. That is evidence for the conversion contract
the candidate would use, not evidence that a `Pixels` wrapper exists. The
inventory keeps `test_pixels_to_i32` as one upstream declaration, and it is
counted once in compatibility.

## Scope

This is a scalar contract. It says nothing about rasterization, subpixel
placement, or GPU pixels, and it does not add a pixel type to the runtime.
