# Portable upstream test frontier

Upstream `zed-industries/zed@990565e563c9973425dac6dd72606b0d2dd9e21f`.
Candidate `197c423eda653db8ac6b9932e48657c7a050687a` with `moon 0.1.20261126 (ccd306a 2026-11-26) ~/.moon/bin/moon
moonc v1.0.0-rc1+3c0520448 (2026-11-26) ~/.moon/bin/moonc
moonrun 0.1.20261126 (ccd306a 2026-11-26) ~/.moon/bin/moonrun`.
Reference `gpui-crate` at `990565e563c9973425dac6dd72606b0d2dd9e21f` with `rustc 1.100.1 (20ddd0171 2026-11-25)`.
Discovered 637 Rust tests and 47 examples.

A PASS here means every recorded probe of that upstream test declaration agreed with the pinned Rust observation. It does not mean the upstream test body executed against MoonBit and it is not whole-framework compatibility.

Denominator: discovered Rust test declarations, not replayable probes. UNSUPPORTED, SKIP and NOT_RUN stay in the denominator and never count as passes. executed = PASS, MISMATCH, TIMEOUT, HARNESS_ERROR.

| Target | PASS | MISMATCH | NOT_RUN | Compatibility | Execution coverage |
|---|---:|---:|---:|---:|---:|
| native | 3 | 0 | 634 | 3/637 | 3/637 |
| js | 3 | 0 | 634 | 3/637 | 3/637 |
| wasm | 3 | 0 | 634 | 3/637 | 3/637 |
| wasm-gc | 3 | 0 | 634 | 3/637 | 3/637 |

## By domain

| Target | Domain | Applicable | PASS |
|---|---|---:|---:|
| native | app | 32 | 0 |
| native | arena | 7 | 0 |
| native | asset_cache | 5 | 0 |
| native | assets | 1 | 0 |
| native | debug_overlay | 6 | 0 |
| native | elements-layout | 134 | 0 |
| native | examples | 13 | 0 |
| native | executor | 2 | 0 |
| native | geometry | 20 | 3 |
| native | hot_reload | 2 | 0 |
| native | input | 114 | 0 |
| native | painting | 31 | 0 |
| native | platform-window | 112 | 0 |
| native | platform_scheduler | 6 | 0 |
| native | profiler | 69 | 0 |
| native | queue | 3 | 0 |
| native | seeds | 1 | 0 |
| native | spring | 11 | 0 |
| native | subscription | 8 | 0 |
| native | tests | 3 | 0 |
| native | text | 53 | 0 |
| native | util | 4 | 0 |
| js | app | 32 | 0 |
| js | arena | 7 | 0 |
| js | asset_cache | 5 | 0 |
| js | assets | 1 | 0 |
| js | debug_overlay | 6 | 0 |
| js | elements-layout | 134 | 0 |
| js | examples | 13 | 0 |
| js | executor | 2 | 0 |
| js | geometry | 20 | 3 |
| js | hot_reload | 2 | 0 |
| js | input | 114 | 0 |
| js | painting | 31 | 0 |
| js | platform-window | 112 | 0 |
| js | platform_scheduler | 6 | 0 |
| js | profiler | 69 | 0 |
| js | queue | 3 | 0 |
| js | seeds | 1 | 0 |
| js | spring | 11 | 0 |
| js | subscription | 8 | 0 |
| js | tests | 3 | 0 |
| js | text | 53 | 0 |
| js | util | 4 | 0 |
| wasm | app | 32 | 0 |
| wasm | arena | 7 | 0 |
| wasm | asset_cache | 5 | 0 |
| wasm | assets | 1 | 0 |
| wasm | debug_overlay | 6 | 0 |
| wasm | elements-layout | 134 | 0 |
| wasm | examples | 13 | 0 |
| wasm | executor | 2 | 0 |
| wasm | geometry | 20 | 3 |
| wasm | hot_reload | 2 | 0 |
| wasm | input | 114 | 0 |
| wasm | painting | 31 | 0 |
| wasm | platform-window | 112 | 0 |
| wasm | platform_scheduler | 6 | 0 |
| wasm | profiler | 69 | 0 |
| wasm | queue | 3 | 0 |
| wasm | seeds | 1 | 0 |
| wasm | spring | 11 | 0 |
| wasm | subscription | 8 | 0 |
| wasm | tests | 3 | 0 |
| wasm | text | 53 | 0 |
| wasm | util | 4 | 0 |
| wasm-gc | app | 32 | 0 |
| wasm-gc | arena | 7 | 0 |
| wasm-gc | asset_cache | 5 | 0 |
| wasm-gc | assets | 1 | 0 |
| wasm-gc | debug_overlay | 6 | 0 |
| wasm-gc | elements-layout | 134 | 0 |
| wasm-gc | examples | 13 | 0 |
| wasm-gc | executor | 2 | 0 |
| wasm-gc | geometry | 20 | 3 |
| wasm-gc | hot_reload | 2 | 0 |
| wasm-gc | input | 114 | 0 |
| wasm-gc | painting | 31 | 0 |
| wasm-gc | platform-window | 112 | 0 |
| wasm-gc | platform_scheduler | 6 | 0 |
| wasm-gc | profiler | 69 | 0 |
| wasm-gc | queue | 3 | 0 |
| wasm-gc | seeds | 1 | 0 |
| wasm-gc | spring | 11 | 0 |
| wasm-gc | subscription | 8 | 0 |
| wasm-gc | tests | 3 | 0 |
| wasm-gc | text | 53 | 0 |
| wasm-gc | util | 4 | 0 |

## By requested category

| Category | Applicable | PASS |
|---|---:|---:|
| Application and entity lifecycle | 32 | 0 |
| Context, ownership, notifications, subscriptions | 15 | 0 |
| Element lifecycle | 110 | 0 |
| Focus and key bindings | 45 | 0 |
| Input routing and propagation | 69 | 0 |
| Layout and geometry | 41 | 3 |
| Rendering | 27 | 0 |
| Scene construction | 4 | 0 |
| Scheduling and timers | 11 | 0 |
| Text measurement and editing | 53 | 0 |
| Window lifecycle | 112 | 0 |
| unclassified | 118 | 0 |

## Corpus

| Upstream declaration | Probes | Inputs | Reference |
|---|---:|---|---|
| `test:crates/gpui/src/geometry.rs::test_bounds_intersects` | 9 | `9defa96202dd` | `477b6b4cc860` |
| `test:crates/gpui/src/geometry.rs::test_bounds_join` | 8 | `ab32f6f223dd` | `53e666153569` |
| `test:crates/gpui/src/geometry.rs::test_pixels_to_i32` | 7 | `38c57c7a68a5` | `225bb0b5b89e` |

Total differential probes per target: 24.
The full inventory has 637 test declarations and 47 examples; this table is the executed subset.


## Historical progression

| Candidate | Target | Compatibility | NOT_RUN |
|---|---|---:|---:|
| `7fa16effbc43` | js | 2/637 | 635 |
| `6ea456be686b` | js | 3/637 | 634 |
| `f066aa8c05e4` | js | 3/637 | 634 |
| `197c423eda65` | js | 3/637 | 634 |

## Supplemental symbol probes (excluded from compatibility)

| Probe | Status | Probes per target |
|---|---|---:|
| symbol:crates/gpui/src/geometry.rs::Bounds::contains | PASS | 7 |

Corpus manifest: `frontier/upstream.json` (`8590910d3400297e0b9d87b831957e31db3ae9bd3ce5eaadddaa30f6bdd966f8`).
