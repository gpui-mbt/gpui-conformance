# Portable upstream test frontier

Upstream `zed-industries/zed@990565e563c9973425dac6dd72606b0d2dd9e21f`.
Candidate `efe4693b345fca2e8a25d3f6bcc1d54abd50cefb` with `moon 0.1.20261126 (ccd306a 2026-11-26) ~/.moon/bin/moon
moonc v1.0.0-rc1+3c0520448 (2026-11-26) ~/.moon/bin/moonc
moonrun 0.1.20261126 (ccd306a 2026-11-26) ~/.moon/bin/moonrun`.
Reference `gpui-crate, gpui-test-assertions` at `990565e563c9973425dac6dd72606b0d2dd9e21f` on `aarch64-apple-darwin, x86_64-unknown-linux-gnu` with `rustc 1.100.1 (20ddd0171 2026-11-25)`.
Discovered 637 Rust tests and 47 examples.

A PASS means every recorded observation for that declaration agreed with the reference. Evidence is either a raw probe against the pinned crate or an order assertion translated from an upstream test that was executed. It does not mean the upstream test body ran against MoonBit, and it is not whole-framework compatibility.

Denominator: discovered Rust test declarations, not replayable probes. UNSUPPORTED, SKIP and NOT_RUN stay in the denominator and never count as passes. executed = PASS, MISMATCH, TIMEOUT, HARNESS_ERROR.

| Target | PASS | MISMATCH | NOT_RUN | Compatibility | Execution coverage |
|---|---:|---:|---:|---:|---:|
| native | 570 | 0 | 67 | 570/637 | 570/637 |
| js | 570 | 0 | 67 | 570/637 | 570/637 |
| wasm | 570 | 0 | 67 | 570/637 | 570/637 |
| wasm-gc | 570 | 0 | 67 | 570/637 | 570/637 |

## By domain

| Target | Domain | Applicable | PASS |
|---|---|---:|---:|
| native | app | 32 | 25 |
| native | arena | 7 | 7 |
| native | asset_cache | 5 | 5 |
| native | assets | 1 | 1 |
| native | debug_overlay | 6 | 6 |
| native | elements-layout | 134 | 116 |
| native | examples | 13 | 0 |
| native | executor | 2 | 2 |
| native | geometry | 20 | 20 |
| native | hot_reload | 2 | 0 |
| native | input | 114 | 111 |
| native | painting | 31 | 31 |
| native | platform-window | 112 | 107 |
| native | platform_scheduler | 6 | 0 |
| native | profiler | 69 | 63 |
| native | queue | 3 | 3 |
| native | seeds | 1 | 1 |
| native | spring | 11 | 11 |
| native | subscription | 8 | 8 |
| native | tests | 3 | 2 |
| native | text | 53 | 47 |
| native | util | 4 | 4 |
| js | app | 32 | 25 |
| js | arena | 7 | 7 |
| js | asset_cache | 5 | 5 |
| js | assets | 1 | 1 |
| js | debug_overlay | 6 | 6 |
| js | elements-layout | 134 | 116 |
| js | examples | 13 | 0 |
| js | executor | 2 | 2 |
| js | geometry | 20 | 20 |
| js | hot_reload | 2 | 0 |
| js | input | 114 | 111 |
| js | painting | 31 | 31 |
| js | platform-window | 112 | 107 |
| js | platform_scheduler | 6 | 0 |
| js | profiler | 69 | 63 |
| js | queue | 3 | 3 |
| js | seeds | 1 | 1 |
| js | spring | 11 | 11 |
| js | subscription | 8 | 8 |
| js | tests | 3 | 2 |
| js | text | 53 | 47 |
| js | util | 4 | 4 |
| wasm | app | 32 | 25 |
| wasm | arena | 7 | 7 |
| wasm | asset_cache | 5 | 5 |
| wasm | assets | 1 | 1 |
| wasm | debug_overlay | 6 | 6 |
| wasm | elements-layout | 134 | 116 |
| wasm | examples | 13 | 0 |
| wasm | executor | 2 | 2 |
| wasm | geometry | 20 | 20 |
| wasm | hot_reload | 2 | 0 |
| wasm | input | 114 | 111 |
| wasm | painting | 31 | 31 |
| wasm | platform-window | 112 | 107 |
| wasm | platform_scheduler | 6 | 0 |
| wasm | profiler | 69 | 63 |
| wasm | queue | 3 | 3 |
| wasm | seeds | 1 | 1 |
| wasm | spring | 11 | 11 |
| wasm | subscription | 8 | 8 |
| wasm | tests | 3 | 2 |
| wasm | text | 53 | 47 |
| wasm | util | 4 | 4 |
| wasm-gc | app | 32 | 25 |
| wasm-gc | arena | 7 | 7 |
| wasm-gc | asset_cache | 5 | 5 |
| wasm-gc | assets | 1 | 1 |
| wasm-gc | debug_overlay | 6 | 6 |
| wasm-gc | elements-layout | 134 | 116 |
| wasm-gc | examples | 13 | 0 |
| wasm-gc | executor | 2 | 2 |
| wasm-gc | geometry | 20 | 20 |
| wasm-gc | hot_reload | 2 | 0 |
| wasm-gc | input | 114 | 111 |
| wasm-gc | painting | 31 | 31 |
| wasm-gc | platform-window | 112 | 107 |
| wasm-gc | platform_scheduler | 6 | 0 |
| wasm-gc | profiler | 69 | 63 |
| wasm-gc | queue | 3 | 3 |
| wasm-gc | seeds | 1 | 1 |
| wasm-gc | spring | 11 | 11 |
| wasm-gc | subscription | 8 | 8 |
| wasm-gc | tests | 3 | 2 |
| wasm-gc | text | 53 | 47 |
| wasm-gc | util | 4 | 4 |

## By requested category

| Category | Applicable | PASS |
|---|---:|---:|
| Application and entity lifecycle | 32 | 25 |
| Context, ownership, notifications, subscriptions | 15 | 15 |
| Element lifecycle | 110 | 98 |
| Focus and key bindings | 45 | 45 |
| Input routing and propagation | 69 | 66 |
| Layout and geometry | 41 | 37 |
| Rendering | 27 | 27 |
| Scene construction | 4 | 4 |
| Scheduling and timers | 11 | 5 |
| Text measurement and editing | 53 | 47 |
| Window lifecycle | 112 | 107 |
| unclassified | 118 | 94 |

## Corpus

| Upstream declaration | Evidence | Probes | Inputs | Reference |
|---|---|---:|---|---|
| `test:crates/gpui/src/geometry.rs::test_bounds_intersects` | gpui-crate | 9 | `9defa96202dd` | `477b6b4cc860` |
| `test:crates/gpui/src/geometry.rs::test_bounds_join` | gpui-crate | 8 | `ab32f6f223dd` | `53e666153569` |
| `test:crates/gpui/src/geometry.rs::test_pixels_to_i32` | gpui-crate | 7 | `38c57c7a68a5` | `225bb0b5b89e` |
| `test:crates/gpui/src/app/test_app.rs::test_entity_creation` | gpui-crate | 4 | `b7c6a03aad89` | `63a4670da96e` |
| `test:crates/gpui/src/tab_stop.rs::test_tab_handles` | gpui-test-assertions | 1 | `ad62f0bc9131` | `465b39ad1222` |
| `test:crates/gpui/src/tab_stop.rs::test_tab_non_stop_filtering` | gpui-test-assertions | 1 | `ad62f0bc9131` | `465b39ad1222` |
| `test:crates/gpui/src/tab_stop.rs::test_insert_after_sorting` | gpui-test-assertions | 1 | `ad62f0bc9131` | `465b39ad1222` |
| `test:crates/gpui/src/tab_stop.rs::test_with_disabled_tab_stop` | gpui-test-assertions | 1 | `ad62f0bc9131` | `465b39ad1222` |
| `test:crates/gpui/src/tab_stop.rs::test_with_multiple_disabled_tab_stops` | gpui-test-assertions | 1 | `ad62f0bc9131` | `465b39ad1222` |
| `test:crates/gpui/src/tab_stop.rs::test_tab_group_functionality` | gpui-test-assertions | 1 | `ad62f0bc9131` | `465b39ad1222` |
| `test:crates/gpui/src/tab_stop.rs::test_sibling_groups` | gpui-test-assertions | 1 | `ad62f0bc9131` | `465b39ad1222` |
| `test:crates/gpui/src/tab_stop.rs::test_nested_group` | gpui-test-assertions | 1 | `ad62f0bc9131` | `465b39ad1222` |
| `test:crates/gpui/src/tab_stop.rs::test_sibling_nested_groups` | gpui-test-assertions | 1 | `ad62f0bc9131` | `465b39ad1222` |
| `test:crates/gpui/src/tab_stop.rs::test_sibling_nested_groups_out_of_order` | gpui-test-assertions | 1 | `ad62f0bc9131` | `465b39ad1222` |
| `test:crates/gpui/src/color.rs::test_deserialize_three_value_hex_to_rgba` | gpui-crate | 1 | `712003811709` | `29c55e39001d` |
| `test:crates/gpui/src/color.rs::test_deserialize_four_value_hex_to_rgba` | gpui-crate | 1 | `712003811709` | `29c55e39001d` |
| `test:crates/gpui/src/color.rs::test_deserialize_six_value_hex_to_rgba` | gpui-crate | 1 | `712003811709` | `29c55e39001d` |
| `test:crates/gpui/src/color.rs::test_deserialize_eight_value_hex_to_rgba` | gpui-crate | 1 | `712003811709` | `29c55e39001d` |
| `test:crates/gpui/src/color.rs::test_deserialize_eight_value_hex_with_padding_to_rgba` | gpui-crate | 1 | `712003811709` | `29c55e39001d` |
| `test:crates/gpui/src/color.rs::test_deserialize_eight_value_hex_with_mixed_case_to_rgba` | gpui-crate | 1 | `712003811709` | `29c55e39001d` |
| `test:crates/gpui/src/util.rs::test_round_half_toward_zero` | gpui-test-assertions | 1 | `4d6de15a67dc` | `8f963ac4272d` |
| `test:crates/gpui/src/util.rs::test_round_half_toward_zero_f64` | gpui-test-assertions | 1 | `4d6de15a67dc` | `8f963ac4272d` |
| `test:crates/gpui/src/util.rs::test_device_pixel_helpers` | gpui-test-assertions | 1 | `4d6de15a67dc` | `8f963ac4272d` |
| `test:crates/gpui/src/keymap/context.rs::test_parse_context` | gpui-crate | 1 | `e5709619edff` | `788588759123` |
| `test:crates/gpui/src/keymap/context.rs::test_parse_identifiers` | gpui-crate | 1 | `e5709619edff` | `788588759123` |
| `test:crates/gpui/src/keymap/context.rs::test_parse_negations` | gpui-crate | 1 | `e5709619edff` | `788588759123` |
| `test:crates/gpui/src/keymap/context.rs::test_parse_equality_operators` | gpui-crate | 1 | `e5709619edff` | `788588759123` |
| `test:crates/gpui/src/keymap/context.rs::test_parse_boolean_operators` | gpui-crate | 1 | `e5709619edff` | `788588759123` |
| `test:crates/gpui/src/keymap/context.rs::test_parse_parenthesized_expressions` | gpui-crate | 1 | `e5709619edff` | `788588759123` |
| `test:crates/gpui/src/keymap/context.rs::test_context_display` | gpui-crate | 1 | `e5709619edff` | `788588759123` |
| `test:crates/gpui/src/keymap/context.rs::test_is_superset` | gpui-crate | 1 | `e5709619edff` | `788588759123` |
| `test:crates/gpui/src/keymap/context.rs::test_child_operator` | gpui-crate | 1 | `e5709619edff` | `788588759123` |
| `test:crates/gpui/src/keymap/context.rs::test_not_operator` | gpui-crate | 1 | `e5709619edff` | `788588759123` |
| `test:crates/gpui/src/keymap.rs::test_keymap` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_depth_precedence` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_keymap_disabled` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_multiple_keystroke_binding_disabled` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_override_multikey` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_simple_disable` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_fail_to_disable` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_disable_deeper` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_context_precedence_with_same_source` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_source_precedence_sorting` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_disable_weaker_sources_only` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_bindings_for_action` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_targeted_unbind_ignores_target_context` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_bindings_for_action_keeps_binding_for_narrower_targeted_unbind` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_bindings_for_action_removes_binding_for_broader_targeted_unbind` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_pending_match_enabled` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_pending_match_enabled_extended` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_overriding_prefix` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_possible_next_bindings_exclude_null_bindings` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_possible_next_bindings_exclude_unbound_bindings` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_possible_next_bindings_keep_user_binding_over_base_keymap_null` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_possible_next_bindings_apply_disabling_by_context` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_possible_next_bindings_exclude_longer_chord_disabled_in_deeper_context` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/keymap.rs::test_possible_next_bindings_exclude_disabled_bindings_with_typed_input` | gpui-crate | 1 | `092c4b2c6040` | `e3a48f7d7820` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_standard` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_right_only` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_left_only` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_with_whitespace` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_empty` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_intentionally_empty` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_invalid_buttons` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_deduplicates_same_side_buttons` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_deduplicates_buttons_across_sides` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_gnome_style` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_elementary_style` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_round_trip` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_linux_default` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_window_button_layout_parse_all_invalid` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/platform.rs::test_refresh_interval_from_hz` | gpui-crate | 1 | `075321dc1125` | `243f3596790b` |
| `test:crates/gpui/src/color.rs::test_rgba_alpha` | gpui-crate | 1 | `89465e12e716` | `37f22eb11274` |
| `test:crates/gpui/src/color.rs::test_rgba_opacity` | gpui-crate | 1 | `89465e12e716` | `37f22eb11274` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_wrap_line` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_wrap_line_break_opportunities` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_truncate_line_end` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_truncate_line_start` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_truncate_multiple_runs_end` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_truncate_multiple_runs_start` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_multiline_truncation_no_truncation_needed` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_multiline_truncation_newline_fits_exactly` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_multiline_truncation_trailing_newline` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_multiline_truncation_preserves_breaks_after_empty_lines` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_extra_columns_overflow_guard` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_truncate_line_middle` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_multiline_truncation_fits_within_wrapped_lines` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_multiline_truncation_three_lines` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_multiline_truncation_with_newlines` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_multiline_truncation_newline_on_last_line` | gpui-crate | 1 | `90470f00c9e0` | `be3a3bb1417b` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_emergency_wrap_exact_boundaries` | gpui-test-assertions | 1 | `1db67c1d80af` | `e9fd561233b6` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_emergency_wrap_elements_and_graphemes` | gpui-test-assertions | 1 | `1db67c1d80af` | `e9fd561233b6` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_truncation_preserves_graphemes` | gpui-test-assertions | 1 | `1db67c1d80af` | `e9fd561233b6` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_multiline_truncation_preserves_graphemes` | gpui-test-assertions | 1 | `1db67c1d80af` | `e9fd561233b6` |
| `test:crates/gpui/src/text_system/line_wrapper.rs::test_truncate_runs_preserves_affix_style` | gpui-test-assertions | 1 | `1db67c1d80af` | `e9fd561233b6` |
| `test:crates/gpui/src/subscription.rs::test_immediate_and_pending_insertions` | gpui-test-assertions | 1 | `4cf7bd2d29ff` | `d0ee7d84cc88` |
| `test:crates/gpui/src/subscription.rs::test_single_immediate_and_pending_insertions` | gpui-test-assertions | 1 | `4cf7bd2d29ff` | `d0ee7d84cc88` |
| `test:crates/gpui/src/subscription.rs::test_activation_after_drop_during_retain` | gpui-test-assertions | 1 | `4cf7bd2d29ff` | `d0ee7d84cc88` |
| `test:crates/gpui/src/subscription.rs::test_single_activation_after_drop_during_retain` | gpui-test-assertions | 1 | `4cf7bd2d29ff` | `d0ee7d84cc88` |
| `test:crates/gpui/src/elements/div.rs::test_accessibility_id_builder_writes_author_id` | gpui-test-assertions | 1 | `c15a4945322a` | `348c52f7cf14` |
| `test:crates/gpui/src/elements/div.rs::test_write_a11y_info_string_and_numeric_properties` | gpui-test-assertions | 1 | `c15a4945322a` | `348c52f7cf14` |
| `test:crates/gpui/src/text_system/line.rs::test_split_at_invariants` | gpui-test-assertions | 1 | `426fc70e2f8b` | `e6b7a059a5b8` |
| `test:crates/gpui/src/text_system/line.rs::test_split_at_glyph_rebasing` | gpui-test-assertions | 1 | `426fc70e2f8b` | `e6b7a059a5b8` |
| `test:crates/gpui/src/text_system/line.rs::test_split_at_decorations` | gpui-test-assertions | 1 | `426fc70e2f8b` | `e6b7a059a5b8` |
| `test:crates/gpui/src/text_system/line.rs::test_cursor_preserves_shaping_metadata_across_runs` | gpui-test-assertions | 1 | `426fc70e2f8b` | `e6b7a059a5b8` |
| `test:crates/gpui/src/text_system/line.rs::test_cursor_preserves_existing_visual_order_splitting` | gpui-test-assertions | 1 | `426fc70e2f8b` | `e6b7a059a5b8` |
| `test:crates/gpui/src/text_system/line.rs::test_cursor_partitions_one_decoration_across_three_chunks` | gpui-test-assertions | 1 | `426fc70e2f8b` | `e6b7a059a5b8` |
| `test:crates/gpui/src/text_system/line.rs::test_cursor_matches_successive_splits_at_ordered_boundaries` | gpui-test-assertions | 1 | `426fc70e2f8b` | `e6b7a059a5b8` |
| `test:crates/gpui/src/text_system/line.rs::test_cursor_empty_chunks_and_repeated_boundaries` | gpui-test-assertions | 1 | `426fc70e2f8b` | `e6b7a059a5b8` |
| `test:crates/gpui/src/text_system/line.rs::test_cursor_rejects_invalid_boundaries` | gpui-test-assertions | 1 | `426fc70e2f8b` | `e6b7a059a5b8` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_wrap_preserves_shaped_clusters` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_wrap_right_to_left_text` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_wrap_ignores_breaks_inside_shaped_clusters` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_force_width_latin_unchanged` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_force_width_combining_marks_not_advanced` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_force_width_base_after_combining_mark` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_force_width_multiple_combining_marks` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_force_width_corrects_drifted_base_positions` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_force_width_combining_mark_after_within_tolerance_base` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_wrap_ignores_the_sign_of_a_zero_wrap_width_in_the_cache` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/text_system/line_layout.rs::test_wrap_cache_distinguishes_max_lines` | gpui-test-assertions | 1 | `21fdfeef9ffa` | `a2c550010b85` |
| `test:crates/gpui/src/color.rs::test_background_solid` | gpui-crate | 1 | `c81fcd230cb3` | `1a22b3a480a3` |
| `test:crates/gpui/src/color.rs::test_background_linear_gradient` | gpui-crate | 1 | `c81fcd230cb3` | `1a22b3a480a3` |
| `test:crates/gpui/src/key_dispatch.rs::test_keybinding_for_action_bounds` | gpui-test-assertions | 1 | `fd3eb74e14c7` | `25724d908e8c` |
| `test:crates/gpui/src/key_dispatch.rs::test_bindings_for_action_hides_targeted_unbind_in_active_context` | gpui-test-assertions | 1 | `fd3eb74e14c7` | `25724d908e8c` |
| `test:crates/gpui/src/key_dispatch.rs::test_bindings_for_action_keeps_targeted_binding_outside_unbind_context` | gpui-test-assertions | 1 | `fd3eb74e14c7` | `25724d908e8c` |
| `test:crates/gpui/src/key_dispatch.rs::test_overlay_after_base_restores_shadowed_picker_binding` | gpui-test-assertions | 1 | `fd3eb74e14c7` | `25724d908e8c` |
| `test:crates/gpui/src/key_dispatch.rs::test_pending_has_binding_state` | gpui-test-assertions | 1 | `fd3eb74e14c7` | `25724d908e8c` |
| `test:crates/gpui/src/spring.rs::spring_targets_resolve_typed_outputs` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/spring.rs::animation_phases_interpolate_over_arbitrary_ranges` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/spring.rs::hsla_interpolation_takes_the_shortest_hue_path` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/spring.rs::propagators_compose_and_have_expected_determinant` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/spring.rs::step_preserves_semigroup_for_every_damping_regime` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/spring.rs::ramp_tracks_steady_state_lag` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/spring.rs::settling_requires_low_velocity` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/spring.rs::settle_time_is_conservative_for_every_damping_regime` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/spring.rs::settle_time_accounts_for_motion_outside_an_instantaneous_tolerance` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/spring.rs::undamped_spring_never_settles` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/spring.rs::sampled_easing_has_exact_endpoints_and_can_overshoot` | gpui-test-assertions | 1 | `c6f61e2d49f1` | `7c430938b92f` |
| `test:crates/gpui/src/window/a11y.rs::accessibility_enabled_is_independent_of_activation` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::active_descendant_honored_when_container_focused` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::active_descendant_honored_for_deep_descendant` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::active_descendant_ignored_when_focus_in_other_subtree` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::active_descendant_ignored_when_nothing_focused` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::regular_focus_used_when_no_active_descendant` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::focus_is_ancestor_excludes_self_and_non_ancestors` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::multiple_active_descendant_claims_panic_in_debug` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::setting_focus_twice_panics_in_debug` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::set_focus_without_set_focusable` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::set_active_descendant_on_focused_node` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::two_siblings_claiming_active_descendant` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/window/a11y.rs::active_descendant_in_unfocused_subtree_keeps_real_focus` | gpui-test-assertions | 1 | `ae6502ab5622` | `972ea7d027ee` |
| `test:crates/gpui/src/arena.rs::test_arena` | gpui-test-assertions | 1 | `311b735e4c79` | `fd928f76f8bd` |
| `test:crates/gpui/src/arena.rs::test_arena_grow` | gpui-test-assertions | 1 | `311b735e4c79` | `fd928f76f8bd` |
| `test:crates/gpui/src/arena.rs::test_arena_alignment` | gpui-test-assertions | 1 | `311b735e4c79` | `fd928f76f8bd` |
| `test:crates/gpui/src/arena.rs::test_arena_use_after_clear` | gpui-test-assertions | 1 | `311b735e4c79` | `fd928f76f8bd` |
| `test:crates/gpui/src/arena.rs::test_clear_deferred_while_scope_active` | gpui-test-assertions | 1 | `311b735e4c79` | `fd928f76f8bd` |
| `test:crates/gpui/src/arena.rs::test_clear_without_scope_is_immediate` | gpui-test-assertions | 1 | `311b735e4c79` | `fd928f76f8bd` |
| `test:crates/gpui/src/arena.rs::test_unbalanced_end_scope_panics` | gpui-test-assertions | 1 | `311b735e4c79` | `fd928f76f8bd` |
| `test:crates/gpui/src/bounds_tree.rs::test_insert` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_random_iterations` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_oracle_overlap` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_oracle_nested_shrinking` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_oracle_nested_growing` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_oracle_clusters` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_oracle_grid` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_oracle_stripes` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_oracle_overlay` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_oracle_random` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_union_keeps_exact_corners` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_nested_bounds_are_subsumed` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_touching_edges` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_zero_and_negative_sizes` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_negative_coordinates` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_clear_reuse` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/bounds_tree.rs::test_scaled_pixels_edge_values` | gpui-test-assertions | 1 | `b72ddf8b365c` | `3b2977fcc612` |
| `test:crates/gpui/src/debug_overlay.rs::all_rendered_characters_have_glyphs` | gpui-test-assertions | 1 | `7bdb716fd56f` | `79d8980a1c4b` |
| `test:crates/gpui/src/debug_overlay.rs::percentile_lows_are_reported_as_times` | gpui-test-assertions | 1 | `7bdb716fd56f` | `79d8980a1c4b` |
| `test:crates/gpui/src/debug_overlay.rs::reset_clears_durations_but_keeps_frame_count` | gpui-test-assertions | 1 | `7bdb716fd56f` | `79d8980a1c4b` |
| `test:crates/gpui/src/debug_overlay.rs::frame_count_accumulates_across_mode_changes` | gpui-test-assertions | 1 | `7bdb716fd56f` | `79d8980a1c4b` |
| `test:crates/gpui/src/debug_overlay.rs::frame_count_is_right_aligned_and_saturates` | gpui-test-assertions | 1 | `7bdb716fd56f` | `79d8980a1c4b` |
| `test:crates/gpui/src/debug_overlay.rs::toggling_on_shows_previous_frame_immediately` | gpui-test-assertions | 1 | `7bdb716fd56f` | `79d8980a1c4b` |
| `test:crates/gpui/src/app/entity_map.rs::test_accessed_entity_scopes` | gpui-test-assertions | 1 | `02f9f645c59d` | `2bbee23ca1fc` |
| `test:crates/gpui/src/app/entity_map.rs::test_entity_map_slot_assignment_before_cleanup` | gpui-test-assertions | 1 | `02f9f645c59d` | `2bbee23ca1fc` |
| `test:crates/gpui/src/app/entity_map.rs::test_entity_map_weak_upgrade_before_cleanup` | gpui-test-assertions | 1 | `02f9f645c59d` | `2bbee23ca1fc` |
| `test:crates/gpui/src/app/entity_map.rs::test_leak_detector_snapshot_no_leaks` | gpui-test-assertions | 1 | `02f9f645c59d` | `2bbee23ca1fc` |
| `test:crates/gpui/src/app/entity_map.rs::test_leak_detector_snapshot_detects_new_leak` | gpui-test-assertions | 1 | `02f9f645c59d` | `2bbee23ca1fc` |
| `test:crates/gpui/src/platform.rs::only_successful_inserts_are_cached` | gpui-test-assertions | 1 | `f8712dbc5a6f` | `8e01b5d26eb1` |
| `test:crates/gpui/src/platform.rs::remove_and_clear_invalidate_keys` | gpui-test-assertions | 1 | `f8712dbc5a6f` | `8e01b5d26eb1` |
| `test:crates/gpui/src/platform.rs::remove_where_evicts_matching_entries` | gpui-test-assertions | 1 | `f8712dbc5a6f` | `8e01b5d26eb1` |
| `test:crates/gpui/src/platform.rs::coalesced_signals_retain_the_earliest_until_drained` | gpui-test-assertions | 1 | `f8712dbc5a6f` | `8e01b5d26eb1` |
| `test:crates/gpui/src/platform.rs::disabled_profiling_does_not_capture_or_store_timestamps` | gpui-test-assertions | 1 | `f8712dbc5a6f` | `8e01b5d26eb1` |
| `test:crates/gpui/src/profiler.rs::frame_work_starts_at_the_later_of_signal_and_invalidation` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::interruptions_drop_latency_samples_but_hiding_keeps_draw_work` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::frames_are_split_by_refresh_interval_and_classified` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::records_draw_events_only_while_tracing` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::records_present_events_for_newly_drawn_frames` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::disabling_tracing_clears_frame_events` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::records_intervals_only_between_animation_frames` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::missed_frames_stretch_the_recorded_interval` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::ignores_re_presents_of_unchanged_frames` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::records_intervals_between_presents_of_gpu_scene_animations` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::skips_intervals_for_inactive_windows` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::records_dirty_to_present_durations` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::records_every_draw_duration` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::records_input_latency_at_the_frame_presentation_timestamp` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::excludes_input_that_arrives_during_a_draw` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/profiler.rs::overlapping_trace_scopes_keep_tracing_enabled` | gpui-test-assertions | 1 | `a49e33c523d5` | `f707b07946a8` |
| `test:crates/gpui/src/gestures.rs::ongoing_scroll_locks_to_dominant_axis` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::ongoing_scroll_unlocks_when_direction_changes` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::ongoing_scroll_starts_new_gesture_at_timeout_boundary` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::ongoing_scroll_ignores_zero_delta_and_resets_when_ended` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::ongoing_scroll_ignores_zero_delta_movement` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::ongoing_scroll_supports_moved_only_platforms` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::touch_within_slop_resolves_to_tap` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::consecutive_taps_accumulate_tap_count` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::touch_beyond_slop_resolves_to_pan` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::touch_pan_stays_locked_to_its_initial_dominant_axis` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::touch_pan_locks_to_horizontal_axis` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::predicted_positions_lead_the_pan_but_totals_converge_on_release` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::predicted_positions_do_not_emit_false_reversals` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::predicted_overshoot_folds_into_the_fling_without_scrolling_backwards` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::fast_release_starts_momentum_that_decays_to_a_stop` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::diagonal_release_flings_only_on_locked_axis` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::slow_release_does_not_start_momentum` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::new_touch_interrupts_momentum` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::catching_a_fling_pans_immediately_and_never_taps` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::catching_a_fling_takes_the_axis_from_the_new_touch` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::cancelled_pan_emits_cancelled_scroll_and_no_tap` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::concurrent_touches_are_ignored_while_one_is_active` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::spline_position_table_matches_the_bezier_curve` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::fling_curves_are_sane_for_both_physics` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::momentum_is_frame_rate_independent` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::flick_velocity_reflects_release_speed_not_window_average` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::samples_before_a_pause_do_not_contribute_velocity` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::claimed_touch_drag_emits_phased_stream_without_pan_or_tap` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::unclaimed_touch_drag_remains_a_pan_candidate` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::claimed_long_press_emits_phased_stream_without_tap` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::unclaimed_long_press_remains_a_tap_candidate` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::unclaimed_long_press_can_still_become_a_pan` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::long_press_offer_is_one_shot_and_specific_to_pending_touch` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::long_press_cannot_be_offered_after_pending_touch_resolves` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::claimed_long_press_emits_cancelled_for_its_touch_only` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::unrelated_touch_cannot_end_or_cancel_pending_touch` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/gestures.rs::completed_touch_id_cannot_claim_replacement_touch` | gpui-test-assertions | 1 | `579f7905566d` | `6b6486ec01ae` |
| `test:crates/gpui/src/subscription.rs::test_subscription_drop` | gpui-test-assertions | 1 | `134a1dd57057` | `872bd2cc9962` |
| `test:crates/gpui/src/subscription.rs::test_self_drop_during_callback` | gpui-test-assertions | 1 | `134a1dd57057` | `872bd2cc9962` |
| `test:crates/gpui/src/subscription.rs::test_callback_dropped_by_earlier_callback_does_not_fire` | gpui-test-assertions | 1 | `134a1dd57057` | `872bd2cc9962` |
| `test:crates/gpui/src/subscription.rs::test_unsubscribe_during_callback_with_insert` | gpui-test-assertions | 1 | `134a1dd57057` | `872bd2cc9962` |
| `test:crates/gpui/src/queue.rs::all_tasks_get_yielded` | gpui-test-assertions | 1 | `658bcfcdd1a7` | `c9e2dddff87d` |
| `test:crates/gpui/src/queue.rs::new_high_prio_task_get_scheduled_quickly` | gpui-test-assertions | 1 | `658bcfcdd1a7` | `c9e2dddff87d` |
| `test:crates/gpui/src/queue.rs::blocked_receivers_end_when_the_sender_drops` | gpui-test-assertions | 1 | `658bcfcdd1a7` | `c9e2dddff87d` |
| `test:crates/gpui/src/profiler/hang.rs::serialized_incident_reports_presented_seal_fields` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::serialized_incident_reports_idle_seal_fields` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::phase_is_startup_until_the_first_present` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::busy_fraction_excludes_small_polls_outside_the_active_window` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::an_interval_of_small_work_over_budget_is_an_incident` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::a_journal_gap_suppresses_budget_inference_but_retains_observed_hangs` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::a_slow_frame_with_little_foreground_spend_is_not_an_incident` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::active_use_counts_time_within_a_minute_of_deliberate_input` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::only_single_events_over_the_frame_budget_are_blocking_work` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::late_frames_are_budget_hangs` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::serialized_contributors_are_chronological_with_nesting_depths` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/profiler/hang.rs::first_present_at_latches_on_the_first_observed_presentation` | gpui-test-assertions | 1 | `13fd04aff1c7` | `648aca4b663f` |
| `test:crates/gpui/src/scene.rs::a_native_view_in_a_layer_is_covered_by_what_the_layer_paints_after_it` | gpui-test-assertions | 1 | `3c294a085e39` | `ac30124c987d` |
| `test:crates/gpui/src/scene.rs::a_native_view_painted_twice_is_kept_where_it_was_painted_first` | gpui-test-assertions | 1 | `3c294a085e39` | `ac30124c987d` |
| `test:crates/gpui/src/scene.rs::layers_are_drawn_in_paint_order` | gpui-test-assertions | 1 | `3c294a085e39` | `ac30124c987d` |
| `test:crates/gpui/src/scene.rs::nested_layers_are_drawn_above_their_parents` | gpui-test-assertions | 1 | `3c294a085e39` | `ac30124c987d` |
| `test:crates/gpui/src/randomized_element_tree.rs::bounds_sample_within_range_and_reproduce_from_the_seed` | gpui-test-assertions | 1 | `b0b2ede01ab4` | `e97101f8050a` |
| `test:crates/gpui/src/randomized_element_tree.rs::generated_topologies_include_wide_deep_narrow_and_empty_trees` | gpui-test-assertions | 1 | `b0b2ede01ab4` | `e97101f8050a` |
| `test:crates/gpui/src/randomized_element_tree.rs::randomized_element_ids_are_unique_and_stable` | gpui-test-assertions | 1 | `b0b2ede01ab4` | `e97101f8050a` |
| `test:crates/gpui/src/style.rs::test_basic_highlight_style_combination` | gpui-test-assertions | 1 | `db593b117a4c` | `ba7e1ae46174` |
| `test:crates/gpui/src/style.rs::test_combine_highlights` | gpui-test-assertions | 1 | `db593b117a4c` | `ba7e1ae46174` |
| `test:crates/gpui/src/style.rs::test_text_style_refinement` | gpui-test-assertions | 1 | `db593b117a4c` | `ba7e1ae46174` |
| `test:crates/gpui/src/text_system.rs::caches_resolved_font_fallbacks` | gpui-test-assertions | 1 | `97e2cca82f71` | `14aea3d3040d` |
| `test:crates/gpui/src/text_system.rs::pooled_line_wrappers_do_not_retain_text_system` | gpui-test-assertions | 1 | `97e2cca82f71` | `14aea3d3040d` |
| `test:crates/gpui/src/text_system.rs::bounds_retained_missing_glyphs` | gpui-test-assertions | 1 | `97e2cca82f71` | `14aea3d3040d` |
| `test:crates/gpui/src/text_system.rs::dropping_receiver_closes_and_clears_reports` | gpui-test-assertions | 1 | `97e2cca82f71` | `14aea3d3040d` |
| `test:crates/gpui/src/platform/app_menu.rs::test_menu` | gpui-test-assertions | 1 | `d4ed60f9da8b` | `e7f6ac7afc0e` |
| `test:crates/gpui/src/platform/app_menu.rs::test_menu_item_builder` | gpui-test-assertions | 1 | `d4ed60f9da8b` | `e7f6ac7afc0e` |
| `test:crates/gpui/src/seeds.rs::seeds_follow_iterations_explicit_seeds_and_seed_variable` | gpui-test-assertions | 1 | `d4ed60f9da8b` | `e7f6ac7afc0e` |
| `test:crates/gpui/src/taffy.rs::border_widths_to_taffy_use_stroke_snapping` | gpui-test-assertions | 1 | `d4ed60f9da8b` | `e7f6ac7afc0e` |
| `test:crates/gpui/src/profiler/journal.rs::collect_unseen_returns_each_entry_once_in_order` | gpui-test-assertions | 1 | `725c2a82a163` | `6d30c746d689` |
| `test:crates/gpui/src/profiler/journal.rs::concurrent_collection_preserves_the_complete_logical_sequence` | gpui-test-assertions | 1 | `725c2a82a163` | `6d30c746d689` |
| `test:crates/gpui/src/profiler/journal.rs::ring_matches_reference_model_under_wrap_collisions_and_independent_cursors` | gpui-test-assertions | 1 | `725c2a82a163` | `6d30c746d689` |
| `test:crates/gpui/src/svg_renderer.rs::test_is_emoji_presentation` | gpui-test-assertions | 1 | `cd08bd063407` | `6845f96280b2` |
| `test:crates/gpui/src/svg_renderer.rs::fix_generic_font_families_sets_all_families` | gpui-test-assertions | 1 | `cd08bd063407` | `6845f96280b2` |
| `test:crates/gpui/src/svg_renderer.rs::fix_generic_font_families_monospace_resolves_to_lilex` | gpui-test-assertions | 1 | `cd08bd063407` | `6845f96280b2` |
| `test:crates/gpui/src/svg_renderer.rs::test_select_emoji_font_skips_family_without_glyph` | gpui-test-assertions | 1 | `cd08bd063407` | `6845f96280b2` |
| `test:crates/gpui/src/profiler/journal.rs::platform_signals_are_journaled_without_sealing_or_occupying_time` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::completed_skips_seal_without_retiring_pending_demand` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::idle_refreshes_seal_nothing_and_keep_polls_folded` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::reentrant_skip_does_not_seal_the_enclosing_draw` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::outermost_turn_seals_no_frame_work_when_idle` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::nested_turns_only_seal_after_the_outermost_turn` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::an_immediately_ready_runnable_prevents_an_idle_boundary_between_polls` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::a_pending_frame_prevents_idle_until_presentation` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::a_present_without_a_draw_clears_the_window_pending_state` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::an_expired_frame_no_longer_blocks_idle_boundaries` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::closing_a_window_unblocks_idle_boundaries` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::presenting_one_window_does_not_clear_another_pending_window` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::small_polls_are_flushed_immediately_before_a_retained_event` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::small_polls_are_flushed_before_frame_state_changes` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::sparse_small_polls_are_discarded_when_the_foreground_returns_to_idle` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::a_presentation_after_the_deadline_seals_the_whole_interval` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::note_lost_is_reported_on_the_next_snapshot_only` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::losses_alone_seal_a_snapshot_at_the_next_boundary` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::interval_event_cap_counts_overflowing_events` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::draw_waits_for_its_presentation_boundary` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::visibility_and_power_changes_clear_pending_frames` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::power_interruption_drops_the_poll_before_small_poll_folding` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::a_poll_spanning_an_unnotified_suspend_is_dropped` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::suspend_clock_ignores_jitter_and_notified_suspends` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::a_presentation_seals_exactly_once_regardless_of_delay` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::occupancy_matches_interval_union_and_fold_apportionment` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/profiler/journal.rs::writer_matches_state_model_across_turn_frame_and_runnable_transitions` | gpui-test-assertions | 1 | `b5b3ebb405ca` | `b4eb037786ff` |
| `test:crates/gpui/src/path_winding.rs::rectangle_is_nine_tiles` | gpui-test-assertions | 1 | `e39284834f2d` | `9e5a105083f5` |
| `test:crates/gpui/src/path_winding.rs::huge_path_paints_only_visible_tiles` | gpui-test-assertions | 1 | `e39284834f2d` | `9e5a105083f5` |
| `test:crates/gpui/src/path_winding.rs::overflowing_paths_are_skipped` | gpui-test-assertions | 1 | `e39284834f2d` | `9e5a105083f5` |
| `test:crates/gpui/src/path_winding.rs::non_finite_point_fails_path` | gpui-test-assertions | 1 | `e39284834f2d` | `9e5a105083f5` |
| `test:crates/gpui/tests/eq_hash.rs::pixels_hash_agrees_with_equality_on_signed_zero` | gpui-test-assertions | 1 | `b48ce3f4877c` | `7502fafc2047` |
| `test:crates/gpui/tests/eq_hash.rs::render_glyph_params_hash_agrees_with_equality_on_signed_zero` | gpui-test-assertions | 1 | `b48ce3f4877c` | `7502fafc2047` |
| `test:crates/gpui/src/assets.rs::empty_render_image_does_not_panic` | gpui-test-assertions | 1 | `b48ce3f4877c` | `7502fafc2047` |
| `test:crates/gpui/src/profiler/hang.rs::delayed_platform_signals_without_work_are_not_hangs` | gpui-test-assertions | 1 | `d9a30a733aab` | `5e0412d800a1` |
| `test:crates/gpui/src/profiler/hang.rs::a_hang_outliving_the_frame_deadline_keeps_its_frame_association` | gpui-test-assertions | 1 | `d9a30a733aab` | `5e0412d800a1` |
| `test:crates/gpui/src/app/test_app.rs::test_basic_usage` | gpui-test-assertions | 1 | `ec1f7fd1bcca` | `91e58281d8bb` |
| `test:crates/gpui/src/app/test_app.rs::test_globals` | gpui-test-assertions | 1 | `ec1f7fd1bcca` | `91e58281d8bb` |
| `test:crates/gpui/src/app/test_app.rs::test_simulate_scale_factor_change` | gpui-test-assertions | 1 | `ec1f7fd1bcca` | `91e58281d8bb` |
| `test:crates/gpui/src/text_system/line_layout.rs::shape_line_shares_its_text_with_the_layout_cache` | gpui-test-assertions | 1 | `ba78789070b6` | `21674dec78b2` |
| `test:crates/gpui/src/text_system/line_layout.rs::layouts_held_outside_the_cache_outlive_frames_that_dont_use_them` | gpui-test-assertions | 1 | `ba78789070b6` | `21674dec78b2` |
| `test:crates/gpui/src/element.rs::equal_paths_are_equal_and_hash_alike` | gpui-test-assertions | 1 | `ba78789070b6` | `21674dec78b2` |
| `test:crates/gpui/src/profiler/journal.rs::completion_order_sealer_matches_reference_under_arbitrary_batching` | gpui-test-assertions | 1 | `cf53b38a59fb` | `28bb13d7e7e6` |
| `test:crates/gpui/src/profiler/hang.rs::detection_matches_threshold_and_blocking_work_model_at_boundaries` | gpui-test-assertions | 1 | `cf53b38a59fb` | `28bb13d7e7e6` |
| `test:crates/gpui/src/profiler/hang.rs::completed_skips_preserve_real_hangs_and_serialize_their_boundary` | gpui-test-assertions | 1 | `cf53b38a59fb` | `28bb13d7e7e6` |
| `test:crates/gpui/src/app.rs::test_sync_tab_group_follows_platform_grouping` | gpui-test-assertions | 1 | `fe30c08554bd` | `2e4cffde09a6` |
| `test:crates/gpui/src/app.rs::test_sync_tab_group_keeps_dragged_order` | gpui-test-assertions | 1 | `fe30c08554bd` | `2e4cffde09a6` |
| `test:crates/gpui/src/app.rs::test_add_tab_after_sync_keeps_existing_groups` | gpui-test-assertions | 1 | `fe30c08554bd` | `2e4cffde09a6` |
| `test:crates/gpui/src/app.rs::test_restart_preserves_path_and_arguments` | gpui-test-assertions | 1 | `fe30c08554bd` | `2e4cffde09a6` |
| `test:crates/gpui/src/app.rs::test_restart_arguments_can_be_set_after_launch` | gpui-test-assertions | 1 | `fe30c08554bd` | `2e4cffde09a6` |
| `test:crates/gpui/src/app.rs::app_borrow_diagnostics` | gpui-test-assertions | 1 | `fe30c08554bd` | `2e4cffde09a6` |
| `test:crates/gpui/src/app.rs::test_gpui_borrow` | gpui-test-assertions | 1 | `fe30c08554bd` | `2e4cffde09a6` |
| `test:crates/gpui/src/app.rs::missing_glyph_callbacks_follow_subscription_lifetime` | gpui-test-assertions | 1 | `fe30c08554bd` | `2e4cffde09a6` |
| `test:crates/gpui/src/elements/animation.rs::test_spring_animation_preserves_velocity_when_retargeted` | gpui-test-assertions | 1 | `405339ab222f` | `8467f789f01e` |
| `test:crates/gpui/src/elements/animation.rs::test_paused_spring_resumes_with_its_velocity` | gpui-test-assertions | 1 | `405339ab222f` | `8467f789f01e` |
| `test:crates/gpui/src/elements/animation.rs::test_stopped_spring_resumes_without_velocity` | gpui-test-assertions | 1 | `405339ab222f` | `8467f789f01e` |
| `test:crates/gpui/src/elements/animation.rs::test_cancelled_and_completed_springs_resolve_their_endpoints` | gpui-test-assertions | 1 | `405339ab222f` | `8467f789f01e` |
| `test:crates/gpui/src/elements/animation.rs::test_spring_animation_respects_reduced_motion` | gpui-test-assertions | 1 | `405339ab222f` | `8467f789f01e` |
| `test:crates/gpui/src/elements/animation.rs::test_reduce_motion_renders_single_static_frame` | gpui-test-assertions | 1 | `405339ab222f` | `8467f789f01e` |
| `test:crates/gpui/src/elements/animation.rs::test_repeating_animation_schedules_animation_frames` | gpui-test-assertions | 1 | `405339ab222f` | `8467f789f01e` |
| `test:crates/gpui/src/elements/animation.rs::test_max_fps_schedules_timer_driven_frames` | gpui-test-assertions | 1 | `ca6e05954645` | `06e5cc8d6c0d` |
| `test:crates/gpui/src/elements/animation.rs::test_steps_finish_and_repeat_on_time` | gpui-test-assertions | 1 | `ca6e05954645` | `06e5cc8d6c0d` |
| `test:crates/gpui/src/elements/animation.rs::test_chain_can_get_shorter_after_a_hand_off` | gpui-test-assertions | 1 | `ca6e05954645` | `06e5cc8d6c0d` |
| `test:crates/gpui/src/elements/animation.rs::test_synced_animations_share_phase_across_elements` | gpui-test-assertions | 1 | `ca6e05954645` | `06e5cc8d6c0d` |
| `test:crates/gpui/src/app/test_context.rs::test_mobile_lifecycle_subscriptions` | gpui-test-assertions | 1 | `a75d474c1f4a` | `66a82359e9d6` |
| `test:crates/gpui/src/app/test_context.rs::test_memory_warning_subscriptions` | gpui-test-assertions | 1 | `a75d474c1f4a` | `66a82359e9d6` |
| `test:crates/gpui/src/app/test_context.rs::test_system_notifications_require_identity_and_replace_matching_tags` | gpui-test-assertions | 1 | `a75d474c1f4a` | `66a82359e9d6` |
| `test:crates/gpui/src/app/test_context.rs::test_system_notification_body_and_action_responses` | gpui-test-assertions | 1 | `a75d474c1f4a` | `66a82359e9d6` |
| `test:crates/gpui/src/app/test_context.rs::test_system_notification_response_handler_can_be_replaced` | gpui-test-assertions | 1 | `a75d474c1f4a` | `66a82359e9d6` |
| `test:crates/gpui/src/app/test_context.rs::test_system_notification_response_handler_can_reenter_app` | gpui-test-assertions | 1 | `a75d474c1f4a` | `66a82359e9d6` |
| `test:crates/gpui/src/app/test_context.rs::test_simulate_path_prompt_response` | gpui-test-assertions | 1 | `a75d474c1f4a` | `66a82359e9d6` |
| `test:crates/gpui/src/app/test_context.rs::test_simulate_path_prompt_cancellation` | gpui-test-assertions | 1 | `a75d474c1f4a` | `66a82359e9d6` |
| `test:crates/gpui/src/window.rs::frame_throttle_tracks_display_refreshes` | gpui-test-assertions | 1 | `283100607a8f` | `9bc6023d5fb8` |
| `test:crates/gpui/src/window.rs::frame_throttle_preserves_cadence_without_catching_up_after_stalls` | gpui-test-assertions | 1 | `283100607a8f` | `9bc6023d5fb8` |
| `test:crates/gpui/src/window.rs::power_modes_preserve_frame_limits` | gpui-test-assertions | 1 | `283100607a8f` | `9bc6023d5fb8` |
| `test:crates/gpui/src/window.rs::frame_limits_combine_enabled_intervals` | gpui-test-assertions | 1 | `283100607a8f` | `9bc6023d5fb8` |
| `test:crates/gpui/src/window.rs::test_frame_waker_fires_on_frame_demand` | gpui-test-assertions | 1 | `bb9c68104e2f` | `4d17febdea53` |
| `test:crates/gpui/src/window.rs::queued_frame_callback_wakes_a_parked_render_loop` | gpui-test-assertions | 1 | `bb9c68104e2f` | `4d17febdea53` |
| `test:crates/gpui/src/window.rs::pending_presentation_wakes_a_parked_render_loop` | gpui-test-assertions | 1 | `bb9c68104e2f` | `4d17febdea53` |
| `test:crates/gpui/src/window.rs::callback_queued_during_a_frame_requests_a_follow_up` | gpui-test-assertions | 1 | `bb9c68104e2f` | `4d17febdea53` |
| `test:crates/gpui/src/window.rs::test_debug_state_reports_cached_and_platform_values` | gpui-test-assertions | 1 | `4e1c1b774955` | `c340907221f6` |
| `test:crates/gpui/src/window.rs::test_window_visibility` | gpui-test-assertions | 1 | `4e1c1b774955` | `c340907221f6` |
| `test:crates/gpui/src/window.rs::test_fullscreen_toggle_reports_current_bounds` | gpui-test-assertions | 1 | `4e1c1b774955` | `c340907221f6` |
| `test:crates/gpui/src/window.rs::test_scale_factor_change_preserves_bounds_and_survives_resize` | gpui-test-assertions | 1 | `4e1c1b774955` | `c340907221f6` |
| `test:crates/gpui/src/window.rs::test_appearance_change_runs_after_app_update` | gpui-test-assertions | 1 | `4e1c1b774955` | `c340907221f6` |
| `test:crates/gpui/src/window.rs::test_window_reports_no_raw_handle_instead_of_panicking` | gpui-test-assertions | 1 | `4e1c1b774955` | `c340907221f6` |
| `test:crates/gpui/src/window.rs::test_display_tracking` | gpui-test-assertions | 1 | `05a5707f6471` | `6b02e2365f2b` |
| `test:crates/gpui/src/window.rs::test_window_opened_from_bounds_observer_uses_new_bounds` | gpui-test-assertions | 1 | `05a5707f6471` | `6b02e2365f2b` |
| `test:crates/gpui/src/window.rs::test_native_close_defers_app_access` | gpui-test-assertions | 1 | `05a5707f6471` | `6b02e2365f2b` |
| `test:crates/gpui/src/window.rs::test_drag_cursor_applies_before_next_paint` | gpui-test-assertions | 1 | `05a5707f6471` | `6b02e2365f2b` |
| `test:crates/gpui/src/window.rs::test_standalone_modifier_sequence_dispatches_before_timeout` | gpui-test-assertions | 1 | `05a5707f6471` | `6b02e2365f2b` |
| `test:crates/gpui/src/window.rs::test_standalone_modifier_sequence_timeout_and_recovery` | gpui-test-assertions | 1 | `05a5707f6471` | `6b02e2365f2b` |
| `test:crates/gpui/src/window.rs::claimed_touch_drag_receives_movement_and_release` | gpui-test-assertions | 1 | `d7cde7260cbb` | `ae54ce7a048c` |
| `test:crates/gpui/src/window.rs::back_gesture_is_claimed_by_the_innermost_listener` | gpui-test-assertions | 1 | `d7cde7260cbb` | `ae54ce7a048c` |
| `test:crates/gpui/src/window.rs::long_press_is_claimed_only_when_started_prevents_default` | gpui-test-assertions | 1 | `d7cde7260cbb` | `ae54ce7a048c` |
| `test:crates/gpui/src/window.rs::stale_default_prevention_does_not_claim_long_press` | gpui-test-assertions | 1 | `d7cde7260cbb` | `ae54ce7a048c` |
| `test:crates/gpui/src/window.rs::resolved_touch_cancels_scheduled_long_press` | gpui-test-assertions | 1 | `d7cde7260cbb` | `ae54ce7a048c` |
| `test:crates/gpui/src/window.rs::stale_long_press_timer_cannot_affect_replacement_touch` | gpui-test-assertions | 1 | `d7cde7260cbb` | `ae54ce7a048c` |
| `test:crates/gpui/src/window.rs::test_underline_exclusions_adversarial_permutations` | gpui-test-assertions | 1 | `a04f4bebfe1d` | `4d6c00573521` |
| `test:crates/gpui/src/window.rs::test_underline_exclusions_preserve_content_mask_and_opacity` | gpui-test-assertions | 1 | `a86961544827` | `70a15a37ae5e` |
| `test:crates/gpui/src/window.rs::test_empty_content_masks_remain_empty_when_snapped` | gpui-test-assertions | 1 | `a04f4bebfe1d` | `4d6c00573521` |
| `test:crates/gpui/src/window.rs::test_underline_exclusions_preserve_device_geometry` | gpui-test-assertions | 1 | `a04f4bebfe1d` | `4d6c00573521` |
| `test:crates/gpui/src/window.rs::test_large_animated_image_evicts_inactive_frames` | gpui-test-assertions | 1 | `2292e6a2eb80` | `1624f6090c10` |
| `test:crates/gpui/src/window.rs::test_small_animated_image_retains_frames_within_budget` | gpui-test-assertions | 1 | `2292e6a2eb80` | `1624f6090c10` |
| `test:crates/gpui/src/window.rs::test_inactive_static_images_evict_lru_above_budget` | gpui-test-assertions | 1 | `2292e6a2eb80` | `1624f6090c10` |
| `test:crates/gpui/src/window.rs::test_inactive_budget_accounts_for_retained_texture_bytes` | gpui-test-assertions | 1 | `2292e6a2eb80` | `1624f6090c10` |
| `test:crates/gpui/src/window.rs::test_dropping_last_render_image_arc_reaps_atlas_entry` | gpui-test-assertions | 1 | `2292e6a2eb80` | `1624f6090c10` |
| `test:crates/gpui/src/window.rs::test_app_drop_image_with_none_reaches_current_window_and_respects_cached_paint` | gpui-test-assertions | 1 | `2292e6a2eb80` | `1624f6090c10` |
| `test:crates/gpui/src/window.rs::test_scale_factor_change_evicts_stale_glyphs_and_svgs` | gpui-test-assertions | 1 | `2292e6a2eb80` | `1624f6090c10` |
| `test:crates/gpui/src/elements/list.rs::test_item_viewport_queries_return_none_before_layout` | gpui-test-assertions | 1 | `8b2f11e76a26` | `d6ce577c4b39` |
| `test:crates/gpui/src/elements/list.rs::test_item_viewport_queries_before_logical_scroll_top` | gpui-test-assertions | 1 | `8b2f11e76a26` | `d6ce577c4b39` |
| `test:crates/gpui/src/elements/list.rs::test_item_viewport_queries_measured_item_inside_viewport` | gpui-test-assertions | 1 | `8b2f11e76a26` | `d6ce577c4b39` |
| `test:crates/gpui/src/elements/list.rs::test_item_viewport_queries_measured_item_above_viewport` | gpui-test-assertions | 1 | `8b2f11e76a26` | `d6ce577c4b39` |
| `test:crates/gpui/src/elements/list.rs::test_item_viewport_queries_measured_item_below_viewport` | gpui-test-assertions | 1 | `8b2f11e76a26` | `d6ce577c4b39` |
| `test:crates/gpui/src/elements/list.rs::test_item_viewport_queries_remain_stable_with_zero_height_viewport` | gpui-test-assertions | 1 | `8b2f11e76a26` | `d6ce577c4b39` |
| `test:crates/gpui/src/elements/list.rs::test_item_viewport_queries_after_scroll_to_end_before_layout` | gpui-test-assertions | 1 | `8b2f11e76a26` | `d6ce577c4b39` |
| `test:crates/gpui/src/elements/list.rs::test_follow_tail_stays_at_bottom_as_items_grow` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_pause_following_tail_reengages_when_still_at_bottom` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_pause_following_tail_freezes_off_bottom` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_follow_tail_disengages_on_user_scroll` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_follow_tail_disengages_on_scrollbar_reposition` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_set_follow_tail_snaps_to_bottom` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_follow_tail_reengages_when_scrolled_back_to_bottom` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_follow_tail_reengagement_not_fooled_by_unmeasured_items` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_follow_tail_reengages_after_scrollbar_disengagement` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_follow_tail_reengages_after_scrollbar_drag_to_bottom_while_growing` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_bottom_aligned_scrollbar_offset_at_end` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_scroll_by_positive_and_negative_distance` | gpui-test-assertions | 1 | `bd74031fc53d` | `05a626bbd5c8` |
| `test:crates/gpui/src/elements/list.rs::test_remeasure` | gpui-test-assertions | 1 | `a2dc755db906` | `a22e52ceca05` |
| `test:crates/gpui/src/elements/list.rs::test_remeasure_item_preserves_scroll_offset` | gpui-test-assertions | 1 | `a2dc755db906` | `a22e52ceca05` |
| `test:crates/gpui/src/elements/list.rs::test_remeasure_then_scroll_does_not_revert_scroll_position` | gpui-test-assertions | 1 | `a2dc755db906` | `a22e52ceca05` |
| `test:crates/gpui/src/elements/list.rs::test_scroll_after_remeasure_clamps_to_shrunk_item_height` | gpui-test-assertions | 1 | `a2dc755db906` | `a22e52ceca05` |
| `test:crates/gpui/src/elements/list.rs::test_measure_all_after_width_change` | gpui-test-assertions | 1 | `a2dc755db906` | `a22e52ceca05` |
| `test:crates/gpui/src/elements/list.rs::test_scrollbar_drag_with_growing_content` | gpui-test-assertions | 1 | `a2dc755db906` | `a22e52ceca05` |
| `test:crates/gpui/src/elements/list.rs::test_horizontal_padding_insets_items` | gpui-test-assertions | 1 | `a36be3cd75ac` | `9a76c33137a9` |
| `test:crates/gpui/src/elements/list.rs::test_inferred_width_includes_horizontal_padding` | gpui-test-assertions | 1 | `a36be3cd75ac` | `9a76c33137a9` |
| `test:crates/gpui/src/elements/list.rs::test_autoscroll_above_item_top_with_horizontal_padding` | gpui-test-assertions | 1 | `a36be3cd75ac` | `9a76c33137a9` |
| `test:crates/gpui/src/elements/list.rs::test_horizontal_padding_change_remeasures_items` | gpui-test-assertions | 1 | `a36be3cd75ac` | `9a76c33137a9` |
| `test:crates/gpui/src/elements/list.rs::test_border_and_padding_inset_items` | gpui-test-assertions | 1 | `a36be3cd75ac` | `9a76c33137a9` |
| `test:crates/gpui/src/elements/list.rs::test_reset_after_paint_before_scroll` | gpui-test-assertions | 1 | `a36be3cd75ac` | `9a76c33137a9` |
| `test:crates/gpui/src/elements/list.rs::test_child_scroll_handler_can_stop_list_scroll` | gpui-test-assertions | 1 | `a36be3cd75ac` | `9a76c33137a9` |
| `test:crates/gpui/src/elements/div.rs::keyboard_activation_fires_click_on_same_element` | gpui-test-assertions | 1 | `c01e26612fa2` | `d959e838eb78` |
| `test:crates/gpui/src/elements/div.rs::keyboard_activation_does_not_leak_across_focus_change` | gpui-test-assertions | 1 | `c01e26612fa2` | `d959e838eb78` |
| `test:crates/gpui/src/elements/div.rs::keyboard_activation_does_not_leak_when_focus_returns` | gpui-test-assertions | 1 | `c01e26612fa2` | `d959e838eb78` |
| `test:crates/gpui/src/elements/div.rs::keyboard_activation_cleared_by_intervening_key_release` | gpui-test-assertions | 1 | `c01e26612fa2` | `d959e838eb78` |
| `test:crates/gpui/src/elements/div.rs::keyboard_activation_does_not_distinguish_space_and_enter` | gpui-test-assertions | 1 | `c01e26612fa2` | `d959e838eb78` |
| `test:crates/gpui/src/elements/div.rs::keyboard_activation_cleared_by_intervening_keydown` | gpui-test-assertions | 1 | `c01e26612fa2` | `d959e838eb78` |
| `test:crates/gpui/src/elements/div.rs::keyboard_activation_ignores_modified_keys` | gpui-test-assertions | 1 | `c01e26612fa2` | `d959e838eb78` |
| `test:crates/gpui/src/elements/div.rs::default_hover_listener_updates_when_layout_changes_under_stationary_mouse` | gpui-test-assertions | 1 | `2ebc92b0fa7e` | `7c4ea17f1f31` |
| `test:crates/gpui/src/elements/div.rs::default_hover_listener_ends_after_key_press` | gpui-test-assertions | 1 | `2ebc92b0fa7e` | `7c4ea17f1f31` |
| `test:crates/gpui/src/elements/div.rs::input_modality_independent_hover_listener_updates_after_key_press` | gpui-test-assertions | 1 | `2ebc92b0fa7e` | `7c4ea17f1f31` |
| `test:crates/gpui/src/elements/div.rs::default_hover_listener_remains_hovered_during_stationary_mouse_press` | gpui-test-assertions | 1 | `2ebc92b0fa7e` | `7c4ea17f1f31` |
| `test:crates/gpui/src/elements/div.rs::group_hover_styles_update_only_on_transitions` | gpui-test-assertions | 1 | `2ebc92b0fa7e` | `7c4ea17f1f31` |
| `test:crates/gpui/src/elements/div.rs::grid_cols_max_content_sizes_columns_to_their_content` | gpui-test-assertions | 1 | `2ebc92b0fa7e` | `7c4ea17f1f31` |
| `test:crates/gpui/src/elements/div.rs::focus_next_from_tab_group_container_enters_that_group` | gpui-test-assertions | 1 | `2ebc92b0fa7e` | `7c4ea17f1f31` |
| `test:crates/gpui/src/elements/div.rs::test_fractional_padding_does_not_make_a_fitting_container_scrollable` | gpui-test-assertions | 1 | `2ebc92b0fa7e` | `7c4ea17f1f31` |
| `test:crates/gpui/src/elements/div.rs::test_scrolls_to_an_item_requested_before_the_first_frame` | gpui-test-assertions | 1 | `2ebc92b0fa7e` | `7c4ea17f1f31` |
| `test:crates/gpui/src/taffy.rs::stretched_root_style_is_restored_when_its_node_is_reused` | gpui-test-assertions | 1 | `607d5be5a807` | `55c14741c1bb` |
| `test:crates/gpui/src/taffy.rs::root_is_detached_from_a_parent_no_longer_requested` | gpui-test-assertions | 1 | `607d5be5a807` | `55c14741c1bb` |
| `test:crates/gpui/src/taffy.rs::hidden_element_is_laid_out_again_when_shown` | gpui-test-assertions | 1 | `607d5be5a807` | `55c14741c1bb` |
| `test:crates/gpui/src/taffy.rs::measured_leaf_is_measured_again_only_when_its_key_changes` | gpui-test-assertions | 1 | `607d5be5a807` | `55c14741c1bb` |
| `test:crates/gpui/src/taffy.rs::rem_size_changes_resolve_lengths_again` | gpui-test-assertions | 1 | `607d5be5a807` | `55c14741c1bb` |
| `test:crates/gpui/src/taffy.rs::element_ids_reused_by_different_elements` | gpui-test-assertions | 1 | `607d5be5a807` | `55c14741c1bb` |
| `test:crates/gpui/src/taffy.rs::text_is_measured_again_only_when_it_changes` | gpui-test-assertions | 1 | `607d5be5a807` | `55c14741c1bb` |
| `test:crates/gpui/src/taffy.rs::measured_leaf_updates_when_scale_factor_changes` | gpui-test-assertions | 1 | `607d5be5a807` | `55c14741c1bb` |
| `test:crates/gpui/src/taffy.rs::text_is_measured_again_when_fonts_are_added` | gpui-test-assertions | 1 | `607d5be5a807` | `55c14741c1bb` |
| `test:crates/gpui/src/taffy.rs::evicted_nodes_do_not_accumulate_when_ids_change_every_frame` | gpui-test-assertions | 1 | `607d5be5a807` | `55c14741c1bb` |
| `test:crates/gpui/src/window/native_view.rs::focusing_a_native_view_gives_it_keyboard_input` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window/native_view.rs::platform_focus_of_a_native_view_focuses_its_handle` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window/native_view.rs::only_reserved_and_pending_bindings_apply_before_a_native_view` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window/native_view.rs::mouse_reaches_a_native_view_only_where_nothing_blocks_it` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window/native_view.rs::mouse_press_on_a_native_view_reaches_nothing_behind_it` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window/native_view.rs::changing_the_background_repaints_the_native_view` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window/native_view.rs::native_view_painted_twice_shows_where_it_was_painted_first` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window/native_view.rs::native_view_is_drawn_in_paint_order` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window/native_view.rs::native_view_stays_attached_until_its_last_handle_is_dropped` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window/native_view.rs::native_view_shows_nothing_in_another_window` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window/native_view.rs::focusing_a_native_view_ends_a_composition` | gpui-test-assertions | 1 | `3ec1f1b3e241` | `f3e8e7b1cb38` |
| `test:crates/gpui/src/window.rs::test_focus_handle_release` | gpui-test-assertions | 1 | `49b15e59b634` | `90a74a3b060d` |
| `test:crates/gpui/src/window.rs::test_dropped_focus_handle_blurs_only_its_windows` | gpui-test-assertions | 1 | `49b15e59b634` | `90a74a3b060d` |
| `test:crates/gpui/src/window.rs::test_focus_moved_by_focus_listener_is_dispatched` | gpui-test-assertions | 1 | `49b15e59b634` | `90a74a3b060d` |
| `test:crates/gpui/src/window.rs::auto_sized_window_root_fills_the_window` | gpui-test-assertions | 1 | `49b15e59b634` | `90a74a3b060d` |
| `test:crates/gpui/src/window.rs::explicitly_sized_window_root_keeps_its_size` | gpui-test-assertions | 1 | `49b15e59b634` | `90a74a3b060d` |
| `test:crates/gpui/src/window.rs::test_fully_visible_bounds_preserve_layout_viewport` | gpui-test-assertions | 1 | `49b15e59b634` | `90a74a3b060d` |
| `test:crates/gpui/src/window.rs::test_empty_shadow_bounds_are_not_painted` | gpui-test-assertions | 1 | `a86961544827` | `70a15a37ae5e` |
| `test:crates/gpui/src/window.rs::test_collapsed_inset_shadow_hole_is_an_empty_point_on_the_pixel_grid` | gpui-test-assertions | 1 | `a86961544827` | `70a15a37ae5e` |
| `test:crates/gpui/src/window.rs::test_nonempty_content_masks_keep_covering_fractional_edges` | gpui-test-assertions | 1 | `a86961544827` | `70a15a37ae5e` |
| `test:crates/gpui/src/window.rs::test_underline_exclusions_preserve_helvetica_warning_edge` | gpui-test-assertions | 1 | `a86961544827` | `70a15a37ae5e` |
| `test:crates/gpui/src/key_dispatch.rs::test_printable_pending_input_replays_on_timeout` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_consumed_modifier_preserves_pending_input` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_pending_input_timeout_dispatches_shorter_binding` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_running_pending_input_timeout_resets_when_binding_advances` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_pending_input_timeout_starts_when_binding_becomes_ambiguous` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_invalid_continuation_while_timeout_paused_replays_pending_input` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_pending_input_timeout_pauses_and_resumes` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_pending_input_timeout_resumes_when_owner_is_released` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_pending_input_timeout_resets_when_binding_advances` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_clearing_pending_input_invalidates_timeout_pause` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_input_handler_pending` | gpui-test-assertions | 1 | `725558294323` | `d8e8c247ec76` |
| `test:crates/gpui/src/key_dispatch.rs::test_standalone_modifier_dispatch` | gpui-test-assertions | 1 | `5729b329462d` | `5ab959847cf6` |
| `test:crates/gpui/src/key_dispatch.rs::test_unbound_standalone_modifier_observation` | gpui-test-assertions | 1 | `5729b329462d` | `5ab959847cf6` |
| `test:crates/gpui/src/key_dispatch.rs::test_raw_modifier_handler_can_suppress_observation` | gpui-test-assertions | 1 | `5729b329462d` | `5ab959847cf6` |
| `test:crates/gpui/src/key_dispatch.rs::test_pending_modifier_observed_when_binding_resolves` | gpui-test-assertions | 1 | `5729b329462d` | `5ab959847cf6` |
| `test:crates/gpui/src/key_dispatch.rs::test_combined_shortcut_has_no_standalone_modifier` | gpui-test-assertions | 1 | `5729b329462d` | `5ab959847cf6` |
| `test:crates/gpui/src/key_dispatch.rs::test_pending_input_observers_notified_on_focus_change_and_blur` | gpui-test-assertions | 1 | `5729b329462d` | `5ab959847cf6` |
| `test:crates/gpui/src/platform/threaded_dispatcher.rs::is_idle_tracks_queued_work_but_ignores_undue_timers` | gpui-test-assertions | 1 | `cd9fe6cdf733` | `8dfb577e634e` |
| `test:crates/gpui/src/platform/threaded_dispatcher.rs::run_ready_main_tasks_does_not_wait_for_background_handoffs` | gpui-test-assertions | 1 | `cd9fe6cdf733` | `8dfb577e634e` |
| `test:crates/gpui/src/platform/threaded_dispatcher.rs::run_until_idle_completes_background_to_main_handoffs` | gpui-test-assertions | 1 | `cd9fe6cdf733` | `8dfb577e634e` |
| `test:crates/gpui/src/platform/threaded_dispatcher.rs::run_until_waits_for_untracked_external_wakes` | gpui-test-assertions | 1 | `cd9fe6cdf733` | `8dfb577e634e` |
| `test:crates/gpui/src/platform/threaded_dispatcher.rs::run_until_returns_at_readiness_despite_requeuing_main_work` | gpui-test-assertions | 1 | `cd9fe6cdf733` | `8dfb577e634e` |
| `test:crates/gpui/src/platform/threaded_dispatcher.rs::run_ready_main_tasks_advances_requeuing_work_one_batch_per_call` | gpui-test-assertions | 1 | `cd9fe6cdf733` | `8dfb577e634e` |
| `test:crates/gpui/src/platform/threaded_dispatcher.rs::timers_fire_in_real_time` | gpui-test-assertions | 1 | `cd9fe6cdf733` | `8dfb577e634e` |
| `test:crates/gpui/src/platform/threaded_dispatcher.rs::cancel_pending_timers_wakes_waiters_without_waiting_for_deadline` | gpui-test-assertions | 1 | `cd9fe6cdf733` | `8dfb577e634e` |
| `test:crates/gpui/src/elements/animation.rs::test_animation_parent` | gpui-test-assertions | 1 | `15991093b7f8` | `1d096d86cd3e` |
| `test:crates/gpui/src/elements/animation.rs::test_spring_animation_parent` | gpui-test-assertions | 1 | `15991093b7f8` | `1d096d86cd3e` |
| `test:crates/gpui/src/elements/animation.rs::test_capped_animation_hands_off_without_its_cap` | gpui-test-assertions | 1 | `15991093b7f8` | `1d096d86cd3e` |
| `test:crates/gpui/src/elements/animation.rs::test_sooner_cap_replaces_the_pending_one` | gpui-test-assertions | 1 | `15991093b7f8` | `1d096d86cd3e` |
| `test:crates/gpui/src/elements/animation.rs::test_synced_steps_render_once_each` | gpui-test-assertions | 1 | `15991093b7f8` | `1d096d86cd3e` |
| `test:crates/gpui/src/elements/animation.rs::test_sooner_step_replaces_the_pending_one` | gpui-test-assertions | 1 | `15991093b7f8` | `1d096d86cd3e` |
| `test:crates/gpui/src/elements/div.rs::scroll_handle_aligns_wide_children_to_left_edge` | gpui-test-assertions | 1 | `4c678d0df453` | `410bd64c7820` |
| `test:crates/gpui/src/elements/div.rs::scroll_handle_aligns_tall_children_to_top_edge` | gpui-test-assertions | 1 | `4c678d0df453` | `410bd64c7820` |
| `test:crates/gpui/src/elements/div.rs::mouse_down_out_is_suppressed_while_window_prompt_is_active` | gpui-test-assertions | 1 | `4c678d0df453` | `410bd64c7820` |
| `test:crates/gpui/src/elements/div.rs::touch_tap_out_fires_once_after_release` | gpui-test-assertions | 1 | `4c678d0df453` | `410bd64c7820` |
| `test:crates/gpui/src/elements/div.rs::touch_pan_and_cancel_do_not_fire_mouse_down_out` | gpui-test-assertions | 1 | `4c678d0df453` | `410bd64c7820` |
| `test:crates/gpui/src/elements/div.rs::long_press_shows_tooltip_until_touch_ends` | gpui-test-assertions | 1 | `4c678d0df453` | `410bd64c7820` |
| `test:crates/gpui/src/elements/anchored.rs::test_anchored_position_without_scroll` | gpui-test-assertions | 1 | `35a9aca24313` | `e540352f7522` |
| `test:crates/gpui/src/elements/anchored.rs::test_anchored_position_when_scrolled` | gpui-test-assertions | 1 | `35a9aca24313` | `e540352f7522` |
| `test:crates/gpui/src/elements/anchored.rs::test_anchored_snaps_to_window` | gpui-test-assertions | 1 | `35a9aca24313` | `e540352f7522` |
| `test:crates/gpui/src/elements/anchored.rs::test_anchored_attach_moves_to_the_side_with_room` | gpui-test-assertions | 1 | `35a9aca24313` | `e540352f7522` |
| `test:crates/gpui/src/window.rs::test_window_opened_during_draw_defers_arena_clear` | gpui-test-assertions | 1 | `7c90fae064f4` | `cb6856152d87` |
| `test:crates/gpui/src/window.rs::test_pending_next_frame_callbacks_are_not_stranded` | gpui-test-assertions | 1 | `7c90fae064f4` | `cb6856152d87` |
| `test:crates/gpui/src/window.rs::inspector_only_tracks_its_open_window` | gpui-test-assertions | 1 | `7c90fae064f4` | `cb6856152d87` |
| `test:crates/gpui/src/svg_renderer.rs::renders_parsed_svg_at_requested_size` | gpui-test-assertions | 1 | `7250ac85b129` | `6e8a0d1b9f24` |
| `test:crates/gpui/src/svg_renderer.rs::preserves_aspect_ratio_for_width_constrained_size` | gpui-test-assertions | 1 | `7250ac85b129` | `6e8a0d1b9f24` |
| `test:crates/gpui/src/svg_renderer.rs::displacement_map_with_layer_wider_than_filter_region_does_not_panic` | gpui-test-assertions | 1 | `7250ac85b129` | `6e8a0d1b9f24` |
| `test:crates/gpui/src/svg_renderer.rs::renders_gzip_compressed_svg` | gpui-test-assertions | 1 | `7250ac85b129` | `6e8a0d1b9f24` |
| `test:crates/gpui/src/svg_renderer.rs::measured_text_width_matches_rasterized_advance` | gpui-test-assertions | 1 | `7250ac85b129` | `6e8a0d1b9f24` |
| `test:crates/gpui/src/svg_renderer.rs::owns_font_bytes_within_budget` | gpui-test-assertions | 1 | `7250ac85b129` | `6e8a0d1b9f24` |
| `test:crates/gpui/src/svg_renderer.rs::fallback_faces_are_remembered_until_excluded` | gpui-test-assertions | 1 | `7250ac85b129` | `6e8a0d1b9f24` |
| `test:crates/gpui/src/svg_renderer.rs::text_with_split_glyph_clusters_in_mixed_fonts_does_not_panic` | gpui-test-assertions | 1 | `7250ac85b129` | `6e8a0d1b9f24` |
| `test:crates/gpui/src/elements/svg.rs::test_rotation_advances_without_rerendering` | gpui-test-assertions | 1 | `3e4e7d5a7d19` | `755001538d2d` |
| `test:crates/gpui/src/elements/svg.rs::test_timed_transformation_eases_each_value_separately` | gpui-test-assertions | 1 | `3e4e7d5a7d19` | `755001538d2d` |
| `test:crates/gpui/src/elements/svg.rs::test_heartbeat_returns_to_its_start` | gpui-test-assertions | 1 | `3e4e7d5a7d19` | `755001538d2d` |
| `test:crates/gpui/src/elements/svg.rs::test_scene_presents_as_often_as_its_least_capped_animation` | gpui-test-assertions | 1 | `3e4e7d5a7d19` | `755001538d2d` |
| `test:crates/gpui/src/util.rs::test_with_timeout` | gpui-test-assertions | 1 | `fbd1d370c0dd` | `011d8369ebf2` |
| `test:crates/gpui/src/path_winding.rs::endpoints_balance` | gpui-test-assertions | 1 | `fbd1d370c0dd` | `011d8369ebf2` |
| `test:crates/gpui/src/elements/text.rs::text_measurement_depends_only_on_its_inputs` | gpui-test-assertions | 1 | `fbd1d370c0dd` | `011d8369ebf2` |
| `test:crates/gpui/src/elements/text.rs::test_into_element_for` | gpui-test-assertions | 1 | `fbd1d370c0dd` | `011d8369ebf2` |
| `test:crates/gpui/src/elements/text.rs::text_macro_id` | gpui-test-assertions | 1 | `fbd1d370c0dd` | `011d8369ebf2` |
| `test:crates/gpui/src/keymap/context.rs::test_actions_definition` | gpui-test-assertions | 1 | `fbd1d370c0dd` | `011d8369ebf2` |
| `test:crates/gpui/src/elements/uniform_list.rs::test_item_positions_far_down_long_list` | gpui-test-assertions | 1 | `fe7b82e29bbb` | `30841523ed58` |
| `test:crates/gpui/src/elements/uniform_list.rs::test_scroll_strategy_nearest` | gpui-test-assertions | 1 | `fe7b82e29bbb` | `30841523ed58` |
| `test:crates/gpui/src/executor.rs::sanity_test_tasks_run` | gpui-test-assertions | 1 | `fe7b82e29bbb` | `30841523ed58` |
| `test:crates/gpui/src/executor.rs::send_foreground_executor_submits_from_worker` | gpui-test-assertions | 1 | `fe7b82e29bbb` | `30841523ed58` |
| `test:crates/gpui/src/platform.rs::test_image_to_image_data_applies_exif_orientation` | gpui-test-assertions | 1 | `fe7b82e29bbb` | `30841523ed58` |
| `test:crates/gpui/src/platform.rs::test_svg_image_to_image_data_converts_to_bgra` | gpui-test-assertions | 1 | `fe7b82e29bbb` | `30841523ed58` |
| `test:crates/gpui/src/platform.rs::test_animated_webp_image_to_image_data_decodes_frames` | gpui-test-assertions | 1 | `fe7b82e29bbb` | `30841523ed58` |
| `test:crates/gpui/src/interactive.rs::test_on_events` | gpui-test-assertions | 1 | `30a4d7e7e975` | `1a43ab02d2d6` |
| `test:crates/gpui/src/interactive.rs::test_multi_modifier_gesture_does_not_dispatch_standalone_modifier_binding` | gpui-test-assertions | 1 | `30a4d7e7e975` | `1a43ab02d2d6` |
| `test:crates/gpui/src/input.rs::text_input_configuration_and_focus_state_are_forwarded_on_change` | gpui-test-assertions | 1 | `30a4d7e7e975` | `1a43ab02d2d6` |
| `test:crates/gpui/src/input.rs::text_notifications_require_a_focused_input_and_track_field_changes` | gpui-test-assertions | 1 | `30a4d7e7e975` | `1a43ab02d2d6` |
| `test:crates/gpui/src/key_dispatch.rs::test_keystroke_input_preference` | gpui-test-assertions | 1 | `a4e052dd4d84` | `ede2fe6aad5a` |
| `test:crates/gpui/src/key_dispatch.rs::test_input_preference_rechecked_after_interception` | gpui-test-assertions | 1 | `a4e052dd4d84` | `ede2fe6aad5a` |
| `test:crates/gpui/src/key_dispatch.rs::test_keystroke_interceptors_can_consume_preferred_character_input` | gpui-test-assertions | 1 | `a4e052dd4d84` | `ede2fe6aad5a` |
| `test:crates/gpui/src/elements/div.rs::tooltip_waiting_for_show_is_released_when_its_owner_disappears` | gpui-test-assertions | 1 | `3532b385c0dc` | `39f35e85d817` |
| `test:crates/gpui/src/elements/div.rs::tooltip_respects_custom_show_delay` | gpui-test-assertions | 1 | `3532b385c0dc` | `39f35e85d817` |
| `test:crates/gpui/src/elements/div.rs::tooltip_is_released_when_its_owner_disappears` | gpui-test-assertions | 1 | `3532b385c0dc` | `39f35e85d817` |
| `test:crates/gpui/src/elements/div.rs::tooltip_waiting_for_show_is_cancelled_by_scroll` | gpui-test-assertions | 1 | `3532b385c0dc` | `39f35e85d817` |
| `test:crates/gpui/src/elements/div.rs::tooltip_hides_when_parent_clips_the_pointer` | gpui-test-assertions | 1 | `3532b385c0dc` | `39f35e85d817` |
| `test:crates/gpui/src/elements/div.rs::pending_hoverable_tooltip_does_not_show_after_target_moves` | gpui-test-assertions | 1 | `3532b385c0dc` | `39f35e85d817` |
| `test:crates/gpui/src/elements/div.rs::tooltip_hides_after_mouse_leaves_origin` | gpui-test-assertions | 1 | `3532b385c0dc` | `39f35e85d817` |
| `test:crates/gpui/src/elements/img.rs::image_object_fit_cover_crops_to_element_bounds` | gpui-test-assertions | 1 | `28e0b73d882c` | `fce9de298384` |
| `test:crates/gpui/src/elements/img.rs::explicit_aspect_ratio_is_not_overridden_by_intrinsic_ratio` | gpui-test-assertions | 1 | `28e0b73d882c` | `fce9de298384` |
| `test:crates/gpui/src/elements/img.rs::image_object_fit_cover_clamps_corner_radii_to_visible_bounds` | gpui-test-assertions | 1 | `28e0b73d882c` | `fce9de298384` |
| `test:crates/gpui/src/elements/img.rs::stale_frame_index_is_clamped_when_image_changes` | gpui-test-assertions | 1 | `28e0b73d882c` | `fce9de298384` |
| `test:crates/gpui/src/elements/img.rs::zero_frame_image_does_not_panic_on_paint` | gpui-test-assertions | 1 | `28e0b73d882c` | `fce9de298384` |
| `test:crates/gpui/src/asset_cache.rs::cached_load_caches_success_and_error` | gpui-test-assertions | 1 | `59db6c4a2f13` | `df00ce0718b9` |
| `test:crates/gpui/src/asset_cache.rs::completed_load_without_subscribers_is_cached_and_deduplicated` | gpui-test-assertions | 1 | `59db6c4a2f13` | `df00ce0718b9` |
| `test:crates/gpui/src/asset_cache.rs::load_completion_notifies_each_observing_entity_once` | gpui-test-assertions | 1 | `59db6c4a2f13` | `df00ce0718b9` |
| `test:crates/gpui/src/asset_cache.rs::removing_pending_asset_cancels_it_and_replacement_ignores_stale_completion` | gpui-test-assertions | 1 | `59db6c4a2f13` | `df00ce0718b9` |
| `test:crates/gpui/src/asset_cache.rs::eviction_after_worker_completion_does_not_publish_into_replacement` | gpui-test-assertions | 1 | `59db6c4a2f13` | `df00ce0718b9` |

Evidence: probe 79, test-assertions 491
Compatibility-family probes per target: 594. Supplemental symbol probes: 7 (excluded from compatibility).
The full inventory has 637 test declarations and 47 examples; this table is the executed subset.


## Supplemental symbol probes (excluded from compatibility)

| Probe | Status | Probes per target |
|---|---|---:|
| symbol:crates/gpui/src/geometry.rs::Bounds::contains | PASS | 7 |

Corpus manifest: `frontier/upstream.json` (`8590910d3400297e0b9d87b831957e31db3ae9bd3ce5eaadddaa30f6bdd966f8`).
