# Reference provenance

This document covers the original adapter suite. The upstream-frontier lane and
its full-build `gpui` oracle are described in [ORACLE.md](ORACLE.md); its
evidence is separate and its compatibility count is not the count below.

The input/focus/layout boundary batch uses independently authored scenarios and
adapters. Additional inspected public interfaces are capture/bubble key and
mouse listeners in `crates/gpui/src/elements/div.rs`, focus/blur/readback and
dispatch in `crates/gpui/src/window.rs`, and GPUI's flex style builders. Layout
observations still come from completed GPUI Render/Taffy bounds, not copied
upstream tests or expected coordinate tables.

The fractional-grow batch adds 17 original rectangle/factor inputs in
`fractional_grow_scenarios.json` and reuses those same adapters unchanged.
The MoonBit allocation adjustment was derived independently from measured
behavior. Read-only inspection of locked Taffy 0.13.0 explains the retained
partial-grow-with-gap difference; no dependency implementation or tests were
copied. That known mismatch remains in the shared corpus and result indexes.

Reference: `https://github.com/zed-industries/zed` at
`d9afb21688e04f89d9e94d96d33eb530aef90886`. This matches gpui.mbt's existing
`docs/upstream.json` compatibility target. Upstream remains unmodified.

Inspected paths:

- `crates/gpui/Cargo.toml`: GPUI 0.2.2, `license = "Apache-2.0"`.
- `crates/gpui/LICENSE-APACHE`: symlink to `../../LICENSE-APACHE`.
- `LICENSE-APACHE`: SHA-256
  `752daf2fb234ca4a1fa372c073fe127f44b7b90fd2529ae44273a64f9d53da7a`.
- `crates/gpui/src/app/test_context.rs`: public deterministic test/visual context.
- `crates/gpui/src/elements/div.rs`, `elements/canvas.rs`: public layout,
  debug-bound and listener interfaces.
- `crates/gpui/src/window.rs`: public content-mask/window APIs.
- `crates/gpui/src/geometry.rs`: investigated after observed boundary divergence;
  `Bounds::contains` excludes the right/bottom edges.
- `.agents/skills/gpui-test/SKILL.md`: test scheduler/workflow guidance.
- `Cargo.lock`: initial dependency-resolution seed for the adapter lockfile.

Destination: `adapters/`, `scenarios.json`, and comparator/runner code.
Method: **independent_from_behavior**. Shared scenarios are original synthetic
rectangles and events; probes call library APIs and are independently authored.
No upstream implementation, test bodies, artwork, screenshots or font files are
copied. The adapter Cargo.lock records dependency versions from the pinned
workspace. Scope deviations: two headless child rectangles; the native corpus
observes content-size/liveness and three opaque-rectangle GPU pixel samples,
not desktop positions, all pixels, physical input, IME or accessibility.

The native adapter also links pinned `gpui_platform`, `gpui_macos` and
`gpui_apple` public APIs. Their owning Cargo manifests declare Apache-2.0.
Inspected native paths: `crates/gpui_platform/src/gpui_platform.rs`,
`crates/gpui_macos/src/window.rs`, `crates/gpui_apple/build.rs` and its renderer
readback API. Sources remain unmodified; runtime Metal compilation uses the
upstream `runtime_shaders` feature. The small foreground-restoration helper
under `adapters/native_moonbit/` is original AppKit API usage, not copied code.

The min/max batch adds 29 original shared inputs and maps optional main-axis
limits through each framework's public style/builder APIs. It copies no fixture
or implementation. Read-only inspection of locked Taffy 0.13.0
`src/compute/flexbox.rs` explains measured freeze/redistribution and initial
partial-factor budgets. Taffy's Cargo.toml declares MIT; its locked crate
SHA-256 is `c034e05f6ee85a12daa63863c2245797715075c70649947aa0da54f3f2ab1d0f`.
GPUI's owning package remains Apache-2.0. The separate MoonBit engine change
records this dependency inspection in its own provenance metadata.

The retained-image analyzer uses f4ah6o/vlmkit at
`b6ff83bb5f357e4ea3225af717479c6be74b2328` (0.23.2), read-only. Inspected:
`packages/vlmkit-markup/src/png-diff.ts` and its tests, the semantic-policy
runtime, `packages/vlmkit-core/src/heatmap.ts`, `png-utils.ts`, workspace export
maps, package manifests and lockfile. It invokes the actual built PNG-diff CLI,
without browser/AI options, and consumes structured JSON alongside authoritative
exact RGBA comparisons. No implementation was copied or modified. The owning
repository declares MIT; full license/source/tree/lock/archive hashes are pinned
in `visual_pins.json`. Original retained native execution licenses/identities
remain unchanged and are not relabeled as a new native capture.

The `space-between` capability batch adds six original `justify_between_scenarios.json` inputs and uses GPUI's public `.justify_between()` builder through the existing independent headless `Render` adapter. The MoonBit adapter calls the new `JustifyContent::space_between()` API. No upstream implementation, copied tests, golden geometry, or Taffy code is used. Actual baseline and candidate observations, zero/one-child guards, wrapped line-local distribution, overflow fallback, toolchain/source identities and negative-control evidence are recorded in `JUSTIFY_BETWEEN_RESULTS.md` and retained under `_build/justify-between-final-*`.

## Cross-axis min/max extension

The added cases in `minmax_scenarios.json` are original shared inputs. They
exercise existing `min_cross`/`max_cross` inputs through the unchanged Rust GPUI
and MoonBit adapters; no upstream implementation or golden geometry was copied.
The suite pin now names current gpui.mbt main `bb3fa1ef552ae22d372cfcea8723e99498aa5fe7`,
and the upstream oracle remains `zed-industries/zed@d9afb21688e04f89d9e94d96d33eb530aef90886`.
The ten-case coverage gap and full-suite preservation execution are documented
in `CROSS_AXIS_LIMIT_RESULTS.md`; because all matched, no engine implementation
change was made.


The distributed-spacing batch adds 24 original finite, definite-size inputs for
`space-around` and `space-evenly`. Rust invokes the pinned GPUI public builders;
MoonBit invokes the corresponding new library APIs before request-layout,
prepaint, and observed element bounds. No expected coordinates are emitted by
the adapters. The measured/asserted GPUI test-window scale is 2, and the existing
candidate device-scale boundary is requested explicitly. The added enum cases
and arithmetic are independent MoonBit implementation, not copied upstream
source. The earlier baseline adapter has no mappings for the unavailable modes
and visibly retains its start fallback; those 16 differences measure missing
capability rather than a defective pre-existing named mode.
