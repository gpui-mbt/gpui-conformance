# Pixel quantization reference

Family `pixels-to-i32` executes the real `gpui` crate at
`990565e563c9973425dac6dd72606b0d2dd9e21f` on Rust 1.100.1. The probe calls
`gpui::px(value).to_i32()` through the public API after the original
`test_pixels_to_i32` passes. See [ORACLE.md](ORACLE.md) for the build and
provenance procedure.

The seven cases cover both finite directions, `f32::MAX`, `f32::MIN`, both
infinities, and NaN. `Pixels::to_i32` is `self.0 as i32`: truncate toward zero,
saturate out of range, and map NaN to zero.

The candidate has no `Pixels` type. Its adapter calls `Double::to_int` on the
same numerals; MoonBit's conversion has the same behavior on all four targets.
That is evidence for the conversion contract the candidate would use, not
evidence that a `Pixels` wrapper exists. The inventory keeps
`test_pixels_to_i32` as one upstream declaration.

This is a scalar contract. It says nothing about rasterization, subpixel
placement, or GPU pixels, and it does not add a pixel type to the runtime.
