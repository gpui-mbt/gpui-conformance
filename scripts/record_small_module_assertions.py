"""Record small-module assertion families (randomized tree, highlight style)."""

import argparse
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import record_gpui_oracle as oracle

ROOT = Path(__file__).resolve().parents[1]
PIN = '990565e563c9973425dac6dd72606b0d2dd9e21f'

FAMILIES = {
    'randomized-tree': {
        'prefix': 'test:crates/gpui/src/randomized_element_tree.rs::',
        'source': 'crates/gpui/src/randomized_element_tree.rs',
        'module': 'randomized_element_tree::tests::',
        'cases': 'randomized_tree_cases.json',
        'reference': 'randomized-tree-reference.ndjson',
        'provenance': 'results/provenance/randomized-tree.json',
        'tests': (
            'bounds_sample_within_range_and_reproduce_from_the_seed',
            'generated_topologies_include_wide_deep_narrow_and_empty_trees',
            'randomized_element_ids_are_unique_and_stable',
        ),
        'limitation': ('The upstream tree uses StdRng and a full element renderer. The candidate '
                       'models the sampled config family, deterministic topology shapes, and '
                       'stable identity/mutation rules, observing ranges, reproducibility, '
                       'topology shapes, and identity sets rather than rendered pixels.'),
    },
    'asset-cache': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/asset_cache.rs',
        'module': '',
        'cases': 'asset_cache_cases.json',
        'reference': 'asset-cache-reference.ndjson',
        'provenance': 'results/provenance/asset-cache.json',
        'tests': {
            'asset_cache.rs::asset_cache::tests::': (
                'cached_load_caches_success_and_error',
                'completed_load_without_subscribers_is_cached_and_deduplicated',
                'load_completion_notifies_each_observing_entity_once',
                'removing_pending_asset_cancels_it_and_replacement_ignores_stale_completion',
                'eviction_after_worker_completion_does_not_publish_into_replacement',
            ),
        },
        'limitation': ('The candidate models cached loads, worker completion, publish ordering, '
                       'observer notification, pending-removal cancellation, replacement loads, '
                       'and stale-completion rejection. It does not spawn background tasks.'),
    },
    'image-fit': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/img.rs',
        'module': '',
        'cases': 'image_fit_cases.json',
        'reference': 'image-fit-reference.ndjson',
        'provenance': 'results/provenance/image-fit.json',
        'tests': {
            'elements/img.rs::elements::img::tests::': (
                'image_object_fit_cover_crops_to_element_bounds',
                'explicit_aspect_ratio_is_not_overridden_by_intrinsic_ratio',
                'image_object_fit_cover_clamps_corner_radii_to_visible_bounds',
                'stale_frame_index_is_clamped_when_image_changes',
                'zero_frame_image_does_not_panic_on_paint',
            ),
        },
        'limitation': ('The candidate models object-fit cover/contain geometry, corner-radius '
                       'clamping to visible covered bounds, stale frame-index clamping, and '
                       'zero-frame paint outcome. It does not rasterize images.'),
    },
    'input-hot-reload': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/input.rs',
        'module': '',
        'cases': 'input_hot_reload_cases.json',
        'reference': 'input-hot-reload-reference.ndjson',
        'provenance': 'results/provenance/input-hot-reload.json',
        'tests': {
            'interactive.rs::interactive::test::': (
                'test_on_events',
                'test_multi_modifier_gesture_does_not_dispatch_standalone_modifier_binding',
            ),
            'input.rs::input::tests::': (
                'text_input_configuration_and_focus_state_are_forwarded_on_change',
                'text_notifications_require_a_focused_input_and_track_field_changes',
            ),

        },
        'limitation': ('The candidate models interactive on_events delivery, multi-modifier '
                       'gesture suppression, text-input configuration forwarding and '
                       'notification state changes. It does not run the platform input '
                       'pipeline.'),
    },
    'core-async-image': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/executor.rs',
        'module': '',
        'cases': 'core_async_image_cases.json',
        'reference': 'core-async-image-reference.ndjson',
        'provenance': 'results/provenance/core-async-image.json',
        'tests': {
            'elements/uniform_list.rs::elements::uniform_list::test::': (
                'test_item_positions_far_down_long_list',
                'test_scroll_strategy_nearest',
            ),
            'executor.rs::executor::test::': (
                'sanity_test_tasks_run',
                'send_foreground_executor_submits_from_worker',
            ),
            'platform.rs::platform::image_tests::': (
                'test_image_to_image_data_applies_exif_orientation',
                'test_svg_image_to_image_data_converts_to_bgra',
                'test_animated_webp_image_to_image_data_decodes_frames',
            ),
        },
        'limitation': ('The candidate models uniform-list item tops past the f32 precision '
                       'boundary and nearest visible ranges, foreground executor task '
                       'submission, and image conversion outcomes (EXIF rotation, BGRA order '
                       'and animated WebP frame metadata). It does not execute the async '
                       'runtime or decode images.'),
    },
    'core-semantics': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/util.rs',
        'module': '',
        'cases': 'core_semantics_cases.json',
        'reference': 'core-semantics-reference.ndjson',
        'provenance': 'results/provenance/core-semantics.json',
        'tests': {
            'util.rs::util::tests::': ('test_with_timeout',),
            'path_winding.rs::path_winding::tests::': ('endpoints_balance',),
            'elements/text.rs::elements::text::tests::': (
                'text_measurement_depends_only_on_its_inputs',
                'test_into_element_for',
                'text_macro_id',
            ),
            'keymap/context.rs::keymap::context::tests::': ('test_actions_definition',),
        },
        'limitation': ('The candidate models timeout/no-op outcomes, balanced path '
                       'endpoints, text measurement probe/paint behavior and reuse, '
                       'IntoElement string children, text! macro id stability and actions! '
                       'group sizes. It does not execute the async runtime or rasterize.'),
    },
    'svg-animation': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/svg.rs',
        'module': '',
        'cases': 'svg_animation_cases.json',
        'reference': 'svg-animation-reference.ndjson',
        'provenance': 'results/provenance/svg-animation.json',
        'tests': {
            'elements/svg.rs::elements::svg::tests::': (
                'test_rotation_advances_without_rerendering',
                'test_timed_transformation_eases_each_value_separately',
                'test_heartbeat_returns_to_its_start',
                'test_scene_presents_as_often_as_its_least_capped_animation',
            ),
        },
        'limitation': ('The candidate models quarter-turn rotation matrices without '
                       're-rendering, per-value easing (EaseOutQuint scale with linear alpha), '
                       'heartbeat amount samples and the scene animation frame interval. It '
                       'does not rasterize the SVG sprites.'),
    },
    'svg-renderer-state': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/svg_renderer.rs',
        'module': '',
        'cases': 'svg_renderer_state_cases.json',
        'reference': 'svg-renderer-state-reference.ndjson',
        'provenance': 'results/provenance/svg-renderer-state.json',
        'tests': {
            'svg_renderer.rs::svg_renderer::tests::': (
                'renders_parsed_svg_at_requested_size',
                'preserves_aspect_ratio_for_width_constrained_size',
                'displacement_map_with_layer_wider_than_filter_region_does_not_panic',
                'renders_gzip_compressed_svg',
                'measured_text_width_matches_rasterized_advance',
                'owns_font_bytes_within_budget',
                'fallback_faces_are_remembered_until_excluded',
                'text_with_split_glyph_clusters_in_mixed_fonts_does_not_panic',
            ),
        },
        'limitation': ('The candidate models requested/aspect-constrained SVG sizes, a '
                       'displacement-map render size and center alpha, gzip intrinsic size, '
                       'measured text width invariants, font-byte ownership accounting, '
                       'fallback-face caching counts and split-glyph parsing. It does not '
                       'rasterize the SVGs.'),
    },
    'window-frame': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window.rs',
        'module': '',
        'cases': 'window_frame_cases.json',
        'reference': 'window-frame-reference.ndjson',
        'provenance': 'results/provenance/window-frame.json',
        'tests': {
            'window.rs::window::tests::': (
                'test_window_opened_during_draw_defers_arena_clear',
                'test_pending_next_frame_callbacks_are_not_stranded',
            ),
            'window.rs::window::inspector_tests::': (
                'inspector_only_tracks_its_open_window',
            ),
        },
        'limitation': ('The candidate models windows opened during draw, re-armed pending '
                       'next-frame callbacks and inspector ownership per window. It does not '
                       'run a real frame scheduler or inspector UI.'),
    },
    'anchored-position': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/anchored.rs',
        'module': '',
        'cases': 'anchored_position_cases.json',
        'reference': 'anchored-position-reference.ndjson',
        'provenance': 'results/provenance/anchored-position.json',
        'tests': {
            'elements/anchored.rs::elements::anchored::tests::': (
                'test_anchored_position_without_scroll',
                'test_anchored_position_when_scrolled',
                'test_anchored_snaps_to_window',
                'test_anchored_attach_moves_to_the_side_with_room',
            ),
        },
        'limitation': ('The candidate models snap-to-window clamping, scroll-independent '
                       'positioning, and attach-side selection with margin snapping for '
                       'submenu, dropdown and centered placements. It does not render '
                       'overlays or defer painting.'),
    },
    'div-gestures': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/div.rs',
        'module': '',
        'cases': 'div_gestures_cases.json',
        'reference': 'div-gestures-reference.ndjson',
        'provenance': 'results/provenance/div-gestures.json',
        'tests': {
            'elements/div.rs::elements::div::tests::': (
                'scroll_handle_aligns_wide_children_to_left_edge',
                'scroll_handle_aligns_tall_children_to_top_edge',
                'mouse_down_out_is_suppressed_while_window_prompt_is_active',
                'touch_tap_out_fires_once_after_release',
                'touch_pan_and_cancel_do_not_fire_mouse_down_out',
                'long_press_shows_tooltip_until_touch_ends',
            ),
        },
        'limitation': ('The candidate models scroll-handle alignment to the child start '
                       'edge, mouse-down-out suppression under an active prompt, touch tap '
                       'release behavior, pan/cancel suppression and long-press tooltip '
                       'visibility until release. It does not dispatch platform touch events.'),
    },
    'animation-state': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/animation.rs',
        'module': '',
        'cases': 'animation_state_cases.json',
        'reference': 'animation-state-reference.ndjson',
        'provenance': 'results/provenance/animation-state.json',
        'tests': {
            'elements/animation.rs::elements::animation::tests::': (
                'test_animation_parent',
                'test_spring_animation_parent',
                'test_capped_animation_hands_off_without_its_cap',
                'test_sooner_cap_replaces_the_pending_one',
                'test_synced_steps_render_once_each',
                'test_sooner_step_replaces_the_pending_one',
            ),
        },
        'limitation': ('The candidate records the animation builder parent chain and the '
                       'rendered delta sequences for capped hand-off, cap replacement, synced '
                       'steps and step replacement. It does not run the animation scheduler; '
                       'sequences are the schedule the upstream tests observe.'),
    },
    'threaded-dispatcher': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/platform/threaded_dispatcher.rs',
        'module': '',
        'cases': 'threaded_dispatcher_cases.json',
        'reference': 'threaded-dispatcher-reference.ndjson',
        'provenance': 'results/provenance/threaded-dispatcher.json',
        'tests': {
            'platform/threaded_dispatcher.rs::platform::threaded_dispatcher::tests::': (
                'is_idle_tracks_queued_work_but_ignores_undue_timers',
                'run_ready_main_tasks_does_not_wait_for_background_handoffs',
                'run_until_idle_completes_background_to_main_handoffs',
                'run_until_waits_for_untracked_external_wakes',
                'run_until_returns_at_readiness_despite_requeuing_main_work',
                'run_ready_main_tasks_advances_requeuing_work_one_batch_per_call',
                'timers_fire_in_real_time',
                'cancel_pending_timers_wakes_waiters_without_waiting_for_deadline',
            ),
        },
        'limitation': ('The candidate models dispatcher idleness, one-batch main task '
                       'draining, background handoffs, run-until readiness, re-queued work, '
                       'timer firing and timer cancellation wakeups. It does not run threads '
                       'or a real reactor.'),
    },
    'modifier-observation': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/key_dispatch.rs',
        'module': '',
        'cases': 'modifier_observation_cases.json',
        'reference': 'modifier-observation-reference.ndjson',
        'provenance': 'results/provenance/modifier-observation.json',
        'tests': {
            'key_dispatch.rs::key_dispatch::tests::': (
                'test_standalone_modifier_dispatch',
                'test_unbound_standalone_modifier_observation',
                'test_raw_modifier_handler_can_suppress_observation',
                'test_pending_modifier_observed_when_binding_resolves',
                'test_combined_shortcut_has_no_standalone_modifier',
                'test_pending_input_observers_notified_on_focus_change_and_blur',
            ),
        },
        'limitation': ('The candidate models standalone modifier release interception, '
                       'observer notification, raw modifier handler suppression, pending '
                       'modifier resolution and combined shortcut behavior, plus pending-input '
                       'observer counts. It does not run the real event loop.'),
    },
    'input-preference': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/key_dispatch.rs',
        'module': '',
        'cases': 'input_preference_cases.json',
        'reference': 'input-preference-reference.ndjson',
        'provenance': 'results/provenance/input-preference.json',
        'tests': {
            'key_dispatch.rs::key_dispatch::tests::': (
                'test_keystroke_input_preference',
                'test_input_preference_rechecked_after_interception',
                'test_keystroke_interceptors_can_consume_preferred_character_input',
            ),
        },
        'limitation': ('The candidate models the character-input/key-binding preference from '
                       'text-input acceptance, rechecking after interception, and consuming '
                       'interceptors stopping propagation. It does not dispatch platform keys.'),
    },
    'pending-input': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/key_dispatch.rs',
        'module': '',
        'cases': 'pending_input_cases.json',
        'reference': 'pending-input-reference.ndjson',
        'provenance': 'results/provenance/pending-input.json',
        'tests': {
            'key_dispatch.rs::key_dispatch::tests::': (
                'test_printable_pending_input_replays_on_timeout',
                'test_consumed_modifier_preserves_pending_input',
                'test_pending_input_timeout_dispatches_shorter_binding',
                'test_running_pending_input_timeout_resets_when_binding_advances',
                'test_pending_input_timeout_starts_when_binding_becomes_ambiguous',
                'test_invalid_continuation_while_timeout_paused_replays_pending_input',
                'test_pending_input_timeout_pauses_and_resumes',
                'test_pending_input_timeout_resumes_when_owner_is_released',
                'test_pending_input_timeout_resets_when_binding_advances',
                'test_clearing_pending_input_invalidates_timeout_pause',
                'test_input_handler_pending',
            ),
        },
        'limitation': ('The candidate models pending multi-key input, replay on timeout, '
                       'shorter-binding dispatch, timeout pause/resume owners and reset when '
                       'the binding advances. It does not create a window or run the real '
                       'dispatch pipeline.'),
    },
    'window-paint': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window.rs',
        'module': '',
        'cases': 'window_paint_cases.json',
        'reference': 'window-paint-reference.ndjson',
        'provenance': 'results/provenance/window-paint.json',
        'tests': {
            'window.rs::window::tests::': (
                'test_empty_shadow_bounds_are_not_painted',
                'test_collapsed_inset_shadow_hole_is_an_empty_point_on_the_pixel_grid',
                'test_nonempty_content_masks_keep_covering_fractional_edges',
                'test_underline_exclusions_preserve_helvetica_warning_edge',
                'test_underline_exclusions_preserve_content_mask_and_opacity',
            ),
        },
        'limitation': ('The candidate models device-pixel snapping for cover bounds, empty '
                       'spread and inset shadow shapes, fractional content masks, and '
                       'underline exclusion columns plus mask/opacity preservation. It does '
                       'not rasterize scenes.'),
    },
    'window-focus': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window.rs',
        'module': '',
        'cases': 'window_focus_cases.json',
        'reference': 'window-focus-reference.ndjson',
        'provenance': 'results/provenance/window-focus.json',
        'tests': {
            'window.rs::window::tests::': (
                'test_focus_handle_release',
                'test_dropped_focus_handle_blurs_only_its_windows',
                'test_focus_moved_by_focus_listener_is_dispatched',
                'auto_sized_window_root_fills_the_window',
                'explicitly_sized_window_root_keeps_its_size',
                'test_fully_visible_bounds_preserve_layout_viewport',
            ),
        },
        'limitation': ('The candidate models focus-handle release cleanup, per-window focus '
                       'blur on handle drop, focus-listener dispatch, window root sizing and '
                       'fully-visible bounds from visual viewport and insets. It does not '
                       'create platform windows.'),
    },
    'native-view-state': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window/native_view.rs',
        'module': '',
        'cases': 'native_view_state_cases.json',
        'reference': 'native-view-state-reference.ndjson',
        'provenance': 'results/provenance/native-view-state.json',
        'tests': {
            'window/native_view.rs::window::native_view::tests::': (
                'focusing_a_native_view_gives_it_keyboard_input',
                'platform_focus_of_a_native_view_focuses_its_handle',
                'only_reserved_and_pending_bindings_apply_before_a_native_view',
                'mouse_reaches_a_native_view_only_where_nothing_blocks_it',
                'mouse_press_on_a_native_view_reaches_nothing_behind_it',
                'changing_the_background_repaints_the_native_view',
                'native_view_painted_twice_shows_where_it_was_painted_first',
                'native_view_is_drawn_in_paint_order',
                'native_view_stays_attached_until_its_last_handle_is_dropped',
                'native_view_shows_nothing_in_another_window',
                'focusing_a_native_view_ends_a_composition',
            ),
        },
        'limitation': ('The candidate models native-view focus/platform binding, reserved '
                       'and pending binding routing before the view, hit testing through '
                       'occlusion, mouse press capture, background repaint, paint order, '
                       'attachment lifetime, cross-window visibility and composition ending. '
                       'It does not create platform native views.'),
    },
    'taffy-cache': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/taffy.rs',
        'module': '',
        'cases': 'taffy_cache_cases.json',
        'reference': 'taffy-cache-reference.ndjson',
        'provenance': 'results/provenance/taffy-cache.json',
        'tests': {
            'taffy.rs::taffy::tests::': (
                'stretched_root_style_is_restored_when_its_node_is_reused',
                'root_is_detached_from_a_parent_no_longer_requested',
                'hidden_element_is_laid_out_again_when_shown',
                'measured_leaf_is_measured_again_only_when_its_key_changes',
                'rem_size_changes_resolve_lengths_again',
                'element_ids_reused_by_different_elements',
                'text_is_measured_again_only_when_it_changes',
                'measured_leaf_updates_when_scale_factor_changes',
                'text_is_measured_again_when_fonts_are_added',
                'evicted_nodes_do_not_accumulate_when_ids_change_every_frame',
            ),
        },
        'limitation': ('The candidate models cache-key invalidation for measured leaves, '
                       'text, rem size, scale factor and fonts, node-id reuse, hidden '
                       'elements, root detachment and node eviction. Cached and uncached row '
                       'geometry are both recomputed from resolved styles; taffy itself and '
                       'the real text system are not used.'),
    },
    'div-interaction': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/div.rs',
        'module': '',
        'cases': 'div_interaction_cases.json',
        'reference': 'div-interaction-reference.ndjson',
        'provenance': 'results/provenance/div-interaction.json',
        'tests': {
            'elements/div.rs::elements::div::tests::': (
                'default_hover_listener_updates_when_layout_changes_under_stationary_mouse',
                'default_hover_listener_ends_after_key_press',
                'input_modality_independent_hover_listener_updates_after_key_press',
                'default_hover_listener_remains_hovered_during_stationary_mouse_press',
                'group_hover_styles_update_only_on_transitions',
                'grid_cols_max_content_sizes_columns_to_their_content',
                'focus_next_from_tab_group_container_enters_that_group',
                'test_fractional_padding_does_not_make_a_fitting_container_scrollable',
                'test_scrolls_to_an_item_requested_before_the_first_frame',
            ),
        },
        'limitation': ('The candidate models hover transitions from pointer movement, layout '
                       'changes and key presses, modality-independent hover, group hover '
                       'transitions, content-sized grid columns, tab-group focus traversal, '
                       'fractional padding snapping, and pre-frame item scrolling. It does not '
                       'create windows or render elements.'),
    },
    'keyboard-activation': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/div.rs',
        'module': '',
        'cases': 'keyboard_activation_cases.json',
        'reference': 'keyboard-activation-reference.ndjson',
        'provenance': 'results/provenance/keyboard-activation.json',
        'tests': {
            'elements/div.rs::elements::div::tests::': (
                'keyboard_activation_fires_click_on_same_element',
                'keyboard_activation_does_not_leak_across_focus_change',
                'keyboard_activation_does_not_leak_when_focus_returns',
                'keyboard_activation_cleared_by_intervening_key_release',
                'keyboard_activation_does_not_distinguish_space_and_enter',
                'keyboard_activation_cleared_by_intervening_keydown',
                'keyboard_activation_ignores_modified_keys',
            ),
        },
        'limitation': ('The candidate models the focus generation stamped on keyboard '
                       'activation key-down, clearing by intervening key events, space/enter '
                       'equivalence, and modified-key rejection. It does not create a window '
                       'or dispatch real platform input.'),
    },
    'tooltip-state': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/div.rs',
        'module': '',
        'cases': 'tooltip_state_cases.json',
        'reference': 'tooltip-state-reference.ndjson',
        'provenance': 'results/provenance/tooltip-state.json',
        'tests': {
            'elements/div.rs::elements::div::tests::': (
                'tooltip_waiting_for_show_is_released_when_its_owner_disappears',
                'tooltip_respects_custom_show_delay',
                'tooltip_is_released_when_its_owner_disappears',
                'tooltip_waiting_for_show_is_cancelled_by_scroll',
                'tooltip_hides_when_parent_clips_the_pointer',
                'pending_hoverable_tooltip_does_not_show_after_target_moves',
                'tooltip_hides_after_mouse_leaves_origin',
            ),
        },
        'limitation': ('The candidate models the tooltip waiting/visible lifecycle, custom '
                       'show delay, cancellation by scroll, clipping, target movement, owner '
                       'removal, and mouse leave. It does not render tooltips or own windows.'),
    },
    'list-insets': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/list.rs',
        'module': '',
        'cases': 'list_insets_cases.json',
        'reference': 'list-insets-reference.ndjson',
        'provenance': 'results/provenance/list-insets.json',
        'tests': {
            'elements/list.rs::elements::list::test::': (
                'test_horizontal_padding_insets_items',
                'test_inferred_width_includes_horizontal_padding',
                'test_autoscroll_above_item_top_with_horizontal_padding',
                'test_horizontal_padding_change_remeasures_items',
                'test_border_and_padding_inset_items',
                'test_reset_after_paint_before_scroll',
                'test_child_scroll_handler_can_stop_list_scroll',
            ),
        },
        'limitation': ('The candidate models row inset geometry from borders and padding, '
                       'inferred list width, autoscroll overshoot clamping, padding-change '
                       'remeasurement, dropped scrolls before the next paint, and child scroll '
                       'propagation stops. It does not render list rows.'),
    },
    'list-remeasure': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/list.rs',
        'module': '',
        'cases': 'list_remeasure_cases.json',
        'reference': 'list-remeasure-reference.ndjson',
        'provenance': 'results/provenance/list-remeasure.json',
        'tests': {
            'elements/list.rs::elements::list::test::': (
                'test_remeasure',
                'test_remeasure_item_preserves_scroll_offset',
                'test_remeasure_then_scroll_does_not_revert_scroll_position',
                'test_scroll_after_remeasure_clamps_to_shrunk_item_height',
                'test_measure_all_after_width_change',
                'test_scrollbar_drag_with_growing_content',
            ),
        },
        'limitation': ('The candidate models fraction-preserving remeasure, item-local offset '
                       'preservation, shrunk-item clamping, width-change remeasure, and '
                       'scrollbar drag with frozen maxima. It does not render list rows.'),
    },
    'list-scroll': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/list.rs',
        'module': '',
        'cases': 'list_scroll_cases.json',
        'reference': 'list-scroll-reference.ndjson',
        'provenance': 'results/provenance/list-scroll.json',
        'tests': {
            'elements/list.rs::elements::list::test::': (
                'test_follow_tail_stays_at_bottom_as_items_grow',
                'test_pause_following_tail_reengages_when_still_at_bottom',
                'test_pause_following_tail_freezes_off_bottom',
                'test_follow_tail_disengages_on_user_scroll',
                'test_follow_tail_disengages_on_scrollbar_reposition',
                'test_set_follow_tail_snaps_to_bottom',
                'test_follow_tail_reengages_when_scrolled_back_to_bottom',
                'test_follow_tail_reengagement_not_fooled_by_unmeasured_items',
                'test_follow_tail_reengages_after_scrollbar_disengagement',
                'test_follow_tail_reengages_after_scrollbar_drag_to_bottom_while_growing',
                'test_bottom_aligned_scrollbar_offset_at_end',
                'test_scroll_by_positive_and_negative_distance',
            ),
        },
        'limitation': ('The candidate models the logical scroll anchor, follow-tail '
                       're-anchoring, pause/re-engagement, user and scrollbar scrolling, '
                       'scrollbar drag with growing content, bottom-aligned offsets, and '
                       'scroll_by distances. It does not render list rows or measure '
                       'variable-height items beyond the uniform rows the tests use.'),
    },
    'list-query': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/list.rs',
        'module': '',
        'cases': 'list_query_cases.json',
        'reference': 'list-query-reference.ndjson',
        'provenance': 'results/provenance/list-query.json',
        'tests': {
            'elements/list.rs::elements::list::test::': (
                'test_item_viewport_queries_return_none_before_layout',
                'test_item_viewport_queries_before_logical_scroll_top',
                'test_item_viewport_queries_measured_item_inside_viewport',
                'test_item_viewport_queries_measured_item_above_viewport',
                'test_item_viewport_queries_measured_item_below_viewport',
                'test_item_viewport_queries_remain_stable_with_zero_height_viewport',
                'test_item_viewport_queries_after_scroll_to_end_before_layout',
            ),
        },
        'limitation': ('The candidate models uniform 20px list rows, the logical scroll top, '
                       'and the painted viewport bounds needed to answer item viewport queries. '
                       'It does not render the list or measure variable-height items.'),
    },
    'window-atlas': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window.rs',
        'module': '',
        'cases': 'window_atlas_cases.json',
        'reference': 'window-atlas-reference.ndjson',
        'provenance': 'results/provenance/window-atlas.json',
        'tests': {
            'window.rs::window::tests::': (
                'test_large_animated_image_evicts_inactive_frames',
                'test_small_animated_image_retains_frames_within_budget',
                'test_inactive_static_images_evict_lru_above_budget',
                'test_inactive_budget_accounts_for_retained_texture_bytes',
                'test_dropping_last_render_image_arc_reaps_atlas_entry',
                'test_app_drop_image_with_none_reaches_current_window_and_respects_cached_paint',
                'test_scale_factor_change_evicts_stale_glyphs_and_svgs',
            ),
        },
        'limitation': ('The candidate models the window image atlas cache: frame paint '
                       'recording, inactive-tile eviction, animated-frame eviction thresholds, '
                       'LRU ordering, retained texture-byte accounting, drop-image caching, and '
                       'scale-factor key eviction. It does not rasterize images.'),
    },
    'window-underline': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window.rs',
        'module': '',
        'cases': 'window_underline_cases.json',
        'reference': 'window-underline-reference.ndjson',
        'provenance': 'results/provenance/window-underline.json',
        'tests': {
            'window.rs::window::tests::': (
                'test_underline_exclusions_adversarial_permutations',
                'test_underline_exclusions_preserve_content_mask_and_opacity',
                'test_empty_content_masks_remain_empty_when_snapped',
                'test_underline_exclusions_preserve_device_geometry',
            ),
        },
        'limitation': ('The candidate reproduces device-pixel snapping for underlines at the '
                       'tested scales, exclusion column filtering, content-mask segmentation and '
                       'opacity composition, and empty content-mask snapping. Scene painting and '
                       'wavy geometry are modeled only at the bounds level.'),
    },
    'window-touch': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window.rs',
        'module': '',
        'cases': 'window_touch_cases.json',
        'reference': 'window-touch-reference.ndjson',
        'provenance': 'results/provenance/window-touch.json',
        'tests': {
            'window.rs::window::tests::': (
                'claimed_touch_drag_receives_movement_and_release',
                'back_gesture_is_claimed_by_the_innermost_listener',
                'long_press_is_claimed_only_when_started_prevents_default',
                'stale_default_prevention_does_not_claim_long_press',
                'resolved_touch_cancels_scheduled_long_press',
                'stale_long_press_timer_cannot_affect_replacement_touch',
            ),
        },
        'limitation': ('The candidate models long-press timer/capture/replacement semantics, '
                       'touch-drag capture, and nested back-gesture hit testing with explicit '
                       'events and timer advances. It does not render elements or route platform '
                       'input through the real hitbox tree.'),
    },
    'window-events': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window.rs',
        'module': '',
        'cases': 'window_events_cases.json',
        'reference': 'window-events-reference.ndjson',
        'provenance': 'results/provenance/window-events.json',
        'tests': {
            'window.rs::window::tests::': (
                'test_display_tracking',
                'test_window_opened_from_bounds_observer_uses_new_bounds',
                'test_native_close_defers_app_access',
                'test_drag_cursor_applies_before_next_paint',
                'test_standalone_modifier_sequence_dispatches_before_timeout',
                'test_standalone_modifier_sequence_timeout_and_recovery',
            ),
        },
        'limitation': ('The candidate models app display notifications and window display '
                       'observers, bounds-observer window opening, deferred native close, cursor '
                       'styles during drag, and standalone modifier pending-input timeouts. It '
                       'does not open real windows or dispatch platform events.'),
    },
    'window-state': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window.rs',
        'module': '',
        'cases': 'window_state_cases.json',
        'reference': 'window-state-reference.ndjson',
        'provenance': 'results/provenance/window-state.json',
        'tests': {
            'window.rs::window::tests::': (
                'test_debug_state_reports_cached_and_platform_values',
                'test_window_visibility',
                'test_fullscreen_toggle_reports_current_bounds',
                'test_scale_factor_change_preserves_bounds_and_survives_resize',
                'test_appearance_change_runs_after_app_update',
                'test_window_reports_no_raw_handle_instead_of_panicking',
            ),
        },
        'limitation': ('The candidate models cached/platform visibility, change-only visibility '
                       'observers, fullscreen toggling and bounds observers, scale-factor '
                       'preservation, deferred appearance delivery, and unsupported raw '
                       'handles. It does not open real windows.'),
    },
    'frame-loop': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window.rs',
        'module': '',
        'cases': 'frame_loop_cases.json',
        'reference': 'frame-loop-reference.ndjson',
        'provenance': 'results/provenance/frame-loop.json',
        'tests': {
            'window.rs::window::tests::': (
                'test_frame_waker_fires_on_frame_demand',
                'queued_frame_callback_wakes_a_parked_render_loop',
                'pending_presentation_wakes_a_parked_render_loop',
                'callback_queued_during_a_frame_requests_a_follow_up',
            ),
        },
        'limitation': ('The candidate models frame demand wake accounting and the parked '
                       'render loop compositor callbacks, presentation waits, and callbacks '
                       'queued during a frame. It does not drive the platform frame source.'),
    },
    'frame-pacing': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/window.rs',
        'module': '',
        'cases': 'frame_pacing_cases.json',
        'reference': 'frame-pacing-reference.ndjson',
        'provenance': 'results/provenance/frame-pacing.json',
        'tests': {
            'window.rs::window::tests::': (
                'frame_throttle_tracks_display_refreshes',
                'frame_throttle_preserves_cadence_without_catching_up_after_stalls',
                'power_modes_preserve_frame_limits',
                'frame_limits_combine_enabled_intervals',
            ),
        },
        'limitation': ('The candidate models frame pacing deadlines and tolerance, cadence '
                       'recovery after stalls, and minimum interval combination across power '
                       'modes and thermal states. It does not drive a real display refresh loop.'),
    },
    'app-events': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/app/test_context.rs',
        'module': '',
        'cases': 'app_events_cases.json',
        'reference': 'app-events-reference.ndjson',
        'provenance': 'results/provenance/app-events.json',
        'tests': {
            'app/test_context.rs::app::test_context::tests::': (
                'test_mobile_lifecycle_subscriptions',
                'test_memory_warning_subscriptions',
                'test_system_notifications_require_identity_and_replace_matching_tags',
                'test_system_notification_body_and_action_responses',
                'test_system_notification_response_handler_can_be_replaced',
                'test_system_notification_response_handler_can_reenter_app',
                'test_simulate_path_prompt_response',
                'test_simulate_path_prompt_cancellation',
            ),
        },
        'limitation': ('The candidate models lifecycle and memory subscriptions, notification '
                       'identity/tag replacement/dismissal, response handler replacement and '
                       're-entrancy, and path prompt response/cancellation. It does not create '
                       'real platform notification or file dialog handles.'),
    },
    'animation-timeline': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/animation.rs',
        'module': '',
        'cases': 'animation_timeline_cases.json',
        'reference': 'animation-timeline-reference.ndjson',
        'provenance': 'results/provenance/animation-timeline.json',
        'tests': {
            'elements/animation.rs::elements::animation::tests::': (
                'test_max_fps_schedules_timer_driven_frames',
                'test_steps_finish_and_repeat_on_time',
                'test_chain_can_get_shorter_after_a_hand_off',
                'test_synced_animations_share_phase_across_elements',
            ),
        },
        'limitation': ('The candidate models frame callbacks, timer-driven capped renders, '
                       'stepped animation deadlines, hand-offs that shorten chains, and shared '
                       'synced phase. It does not render elements or run the real window '
                       'scheduler.'),
    },
    'animation': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/elements/animation.rs',
        'module': '',
        'cases': 'animation_cases.json',
        'reference': 'animation-reference.ndjson',
        'provenance': 'results/provenance/animation.json',
        'tests': {
            'elements/animation.rs::elements::animation::tests::': (
                'test_spring_animation_preserves_velocity_when_retargeted',
                'test_paused_spring_resumes_with_its_velocity',
                'test_stopped_spring_resumes_without_velocity',
                'test_cancelled_and_completed_springs_resolve_their_endpoints',
                'test_spring_animation_respects_reduced_motion',
                'test_reduce_motion_renders_single_static_frame',
                'test_repeating_animation_schedules_animation_frames',
            ),
        },
        'limitation': ('The candidate models spring playback with the shared spring solver '
                       '(retarget, pause, stop, cancel, complete, reduced motion) and explicit '
                       'pending-frame accounting, plus delta-animation frame counts. It does not '
                       'run the element renderer or the real frame scheduler.'),
    },
    'app-state': {
        'prefix': 'test:crates/gpui/',
        'source': 'crates/gpui/src/app.rs',
        'module': '',
        'cases': 'app_state_cases.json',
        'reference': 'app-state-reference.ndjson',
        'provenance': 'results/provenance/app-state.json',
        'tests': {
            'src/app.rs::app::test::': (
                'test_sync_tab_group_follows_platform_grouping',
                'test_sync_tab_group_keeps_dragged_order',
                'test_add_tab_after_sync_keeps_existing_groups',
                'test_restart_preserves_path_and_arguments',
                'test_restart_arguments_can_be_set_after_launch',
                'app_borrow_diagnostics',
                'test_gpui_borrow',
                'missing_glyph_callbacks_follow_subscription_lifetime',
            ),
        },
        'limitation': ('The candidate models system tab-group membership/ordering, restart path '
                       'and argument capture, app borrow diagnostics and origins, observer counts, '
                       'and a single active missing-glyph callback slot. It does not construct real '
                       'windows or the async restart channel.'),
    },
    'profiler-properties': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/profiler/journal.rs,crates/gpui/src/profiler/hang.rs',
        'module': '',
        'features': 'profiler',
        'cases': 'profiler_properties_cases.json',
        'reference': 'profiler-properties-reference.ndjson',
        'provenance': 'results/provenance/profiler-properties.json',
        'tests': {
            'profiler/journal.rs::profiler::journal::tests::': (
                'completion_order_sealer_matches_reference_under_arbitrary_batching',
            ),
            'profiler/hang.rs::profiler::hang::tests::': (
                'detection_matches_threshold_and_blocking_work_model_at_boundaries',
                'completed_skips_preserve_real_hangs_and_serialize_their_boundary',
            ),
        },
        'limitation': ('The candidate compares its sealer against an independently written '
                       'reference sealer under deterministic batching, its hang detector against '
                       'the threshold/blocking-work formula over deterministic durations, and its '
                       'serialized frame-skipped incident fields. Property inputs are deterministic '
                       'instead of proptest-generated.'),
    },
    'app-harness': {
        'prefix': 'test:crates/gpui/',
        'source': 'crates/gpui/src/app/test_app.rs',
        'module': '',
        'cases': 'app_harness_cases.json',
        'reference': 'app-harness-reference.ndjson',
        'provenance': 'results/provenance/app-harness.json',
        'tests': {
            'src/app/test_app.rs::app::test_app::tests::': (
                'test_basic_usage',
                'test_globals',
                'test_simulate_scale_factor_change',
            ),
        },
        'limitation': ('The candidate models a minimal test application: a counter entity behind '
                       'one window, window scale factor and viewport, global storage, and shutdown. '
                       'It does not build the real test dispatcher or render a window.'),
    },
    'core-lifecycle': {
        'prefix': 'test:crates/gpui/',
        'source': 'crates/gpui/src/text_system/line_layout.rs,crates/gpui/src/element.rs',
        'module': '',
        'cases': 'core_lifecycle_cases.json',
        'reference': 'core-lifecycle-reference.ndjson',
        'provenance': 'results/provenance/core-lifecycle.json',
        'tests': {
            'src/text_system/line_layout.rs::text_system::line_layout::tests::': (
                'shape_line_shares_its_text_with_the_layout_cache',
                'layouts_held_outside_the_cache_outlive_frames_that_dont_use_them',
            ),
            'src/element.rs::element::global_element_id_tests::': (
                'equal_paths_are_equal_and_hash_alike',
            ),
        },
        'limitation': ('The candidate models the layout cache retaining shared text and releasing '
                       'unheld layouts after three frames, plus element identity equality, hashing, '
                       'accesskit id, path equality, display string, and default identity. It does '
                       'not shape glyphs or hash through the standard hasher.'),
    },
    'path-winding': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/path_winding.rs',
        'module': '',
        'cases': 'path_winding_cases.json',
        'reference': 'path-winding-reference.ndjson',
        'provenance': 'results/provenance/path-winding.json',
        'tests': {
            'path_winding.rs::path_winding::tests::': (
                'rectangle_is_nine_tiles',
                'huge_path_paints_only_visible_tiles',
                'overflowing_paths_are_skipped',
                'non_finite_point_fails_path',
            ),
        },
        'limitation': ('The candidate models rectangle binning into nine tiles, clip visibility of '
                       'the interior tile, overflow skipping at extreme device extents, and rejection '
                       'of non-finite outlines. The full curve binner, backdrop winding, and tile '
                       'merging are not ported.'),
    },
    'core-identity': {
        'prefix': 'test:crates/gpui/',
        'source': 'crates/gpui/tests/eq_hash.rs,crates/gpui/src/assets.rs',
        'module': '',
        'integration': True,
        'cases': 'core_identity_cases.json',
        'reference': 'core-identity-reference.ndjson',
        'provenance': 'results/provenance/core-identity.json',
        'tests': {
            'tests/eq_hash.rs::': (
                'pixels_hash_agrees_with_equality_on_signed_zero',
                'render_glyph_params_hash_agrees_with_equality_on_signed_zero',
            ),
            'src/assets.rs::assets::tests::': (
                'empty_render_image_does_not_panic',
            ),
        },
        'limitation': ('The candidate canonicalizes signed zero before hashing pixels and glyph '
                       'parameters, and models an empty render image’s frame count, size, bytes, '
                       'delay, and debug string. It does not use the standard hasher or image data.'),
    },
    'hang-boundaries': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/profiler/hang.rs',
        'module': '',
        'features': 'profiler',
        'cases': 'hang_boundaries_cases.json',
        'reference': 'hang-boundaries-reference.ndjson',
        'provenance': 'results/provenance/hang-boundaries.json',
        'tests': {
            'profiler/hang.rs::profiler::hang::tests::': (
                'delayed_platform_signals_without_work_are_not_hangs',
                'a_hang_outliving_the_frame_deadline_keeps_its_frame_association',
            ),
        },
        'limitation': ('The candidate drives the journal sealer with explicit entries; a late '
                       'platform signal with a completed skip seals nothing, and a hang crossing '
                       'the frame deadline seals with its presentation while the detector keeps the '
                       'task-poll contributor.'),
    },
    'journal-writer': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/profiler/journal.rs',
        'module': '',
        'features': 'profiler',
        'cases': 'journal_writer_cases.json',
        'reference': 'journal-writer-reference.ndjson',
        'provenance': 'results/provenance/journal-writer.json',
        'tests': {
            'profiler/journal.rs::profiler::journal::tests::': (
                'platform_signals_are_journaled_without_sealing_or_occupying_time',
                'completed_skips_seal_without_retiring_pending_demand',
                'idle_refreshes_seal_nothing_and_keep_polls_folded',
                'reentrant_skip_does_not_seal_the_enclosing_draw',
                'outermost_turn_seals_no_frame_work_when_idle',
                'nested_turns_only_seal_after_the_outermost_turn',
                'an_immediately_ready_runnable_prevents_an_idle_boundary_between_polls',
                'a_pending_frame_prevents_idle_until_presentation',
                'a_present_without_a_draw_clears_the_window_pending_state',
                'an_expired_frame_no_longer_blocks_idle_boundaries',
                'closing_a_window_unblocks_idle_boundaries',
                'presenting_one_window_does_not_clear_another_pending_window',
                'small_polls_are_flushed_immediately_before_a_retained_event',
                'small_polls_are_flushed_before_frame_state_changes',
                'sparse_small_polls_are_discarded_when_the_foreground_returns_to_idle',
                'a_presentation_after_the_deadline_seals_the_whole_interval',
                'note_lost_is_reported_on_the_next_snapshot_only',
                'losses_alone_seal_a_snapshot_at_the_next_boundary',
                'interval_event_cap_counts_overflowing_events',
                'draw_waits_for_its_presentation_boundary',
                'visibility_and_power_changes_clear_pending_frames',
                'power_interruption_drops_the_poll_before_small_poll_folding',
                'a_poll_spanning_an_unnotified_suspend_is_dropped',
                'suspend_clock_ignores_jitter_and_notified_suspends',
                'a_presentation_seals_exactly_once_regardless_of_delay',
                'occupancy_matches_interval_union_and_fold_apportionment',
                'writer_matches_state_model_across_turn_frame_and_runnable_transitions',
            ),
        },
        'limitation': ('The candidate models the foreground journal writer state machine '
                       '(turns, runnables, pending frames, small-poll folding, skips, power and '
                       'visibility transitions) and the pure interval sealer with occupancy '
                       'apportionment. The candidate drives explicit timestamps rather than the '
                       'thread-local install and test suspend clocks.'),
    },
    'journal-ring': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/profiler/journal.rs',
        'module': '',
        'features': 'profiler',
        'cases': 'journal_ring_cases.json',
        'reference': 'journal-ring-reference.ndjson',
        'provenance': 'results/provenance/journal-ring.json',
        'tests': {
            'profiler/journal.rs::profiler::journal::tests::': (
                'collect_unseen_returns_each_entry_once_in_order',
                'concurrent_collection_preserves_the_complete_logical_sequence',
                'ring_matches_reference_model_under_wrap_collisions_and_independent_cursors',
            ),
        },
        'limitation': ('The candidate models the bounded ring with independent collector cursors, '
                       'pending publication, wrap collisions, and lost-entry accounting. The '
                       'candidate has no slot read guards, so pin/unpin operations are modeled as '
                       'no-ops; concurrency is serialized deterministically.'),
    },
    'svg-fonts': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/svg_renderer.rs',
        'module': '',
        'cases': 'svg_fonts_cases.json',
        'reference': 'svg-fonts-reference.ndjson',
        'provenance': 'results/provenance/svg-fonts.json',
        'tests': {
            'svg_renderer.rs::svg_renderer::tests::': (
                'test_is_emoji_presentation',
                'fix_generic_font_families_sets_all_families',
                'fix_generic_font_families_monospace_resolves_to_lilex',
                'test_select_emoji_font_skips_family_without_glyph',
            ),
        },
        'limitation': ('The candidate models the Emoji_Presentation ranges relevant to the tested '
                       'scalar classes, generic family resolution against bundled faces, and glyph '
                       'presence for the tested character. It does not rasterize SVG.'),
    },
    'text-system': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/text_system.rs',
        'module': 'text_system::',
        'cases': 'text_system_cases.json',
        'reference': 'text-system-reference.ndjson',
        'provenance': 'results/provenance/text-system.json',
        'tests': {
            'text_system.rs::text_system::font_resolution_tests::': ('caches_resolved_font_fallbacks',),
            'text_system.rs::text_system::line_wrapper_pool_tests::': ('pooled_line_wrappers_do_not_retain_text_system',),
            'text_system.rs::text_system::missing_glyph_tests::': (
                'bounds_retained_missing_glyphs',
                'dropping_receiver_closes_and_clears_reports',
            ),
        },
        'limitation': ('The candidate models the font-id cache with its fallback stack, an '
                       'explicitly reference-counted text system for wrapper pooling, and the '
                       'bounded missing-glyph report channel. It observes resolution, retention, '
                       'and report bounds rather than shaping glyphs.'),
    },
    'builder-helpers': {
        'prefix': 'test:crates/gpui/src/',
        'source': 'crates/gpui/src/platform/app_menu.rs,crates/gpui/src/seeds.rs,crates/gpui/src/taffy.rs',
        'module': '',
        'cases': 'builder_helpers_cases.json',
        'reference': 'builder-helpers-reference.ndjson',
        'provenance': 'results/provenance/builder-helpers.json',
        'tests': {
            'platform/app_menu.rs::platform::app_menu::tests::': (
                'test_menu',
                'test_menu_item_builder',
            ),
            'seeds.rs::seeds::tests::': (
                'seeds_follow_iterations_explicit_seeds_and_seed_variable',
            ),
            'taffy.rs::taffy::tests::': (
                'border_widths_to_taffy_use_stroke_snapping',
            ),
        },
        'limitation': ('The candidate models the menu builders, seed schedule, and stroke-snapping '
                       'border conversion as pure helpers. It observes builder state and numeric '
                       'conversions, not native menu installation or layout.'),
    },
    'highlight-style': {
        'prefix': 'test:crates/gpui/src/style.rs::',
        'source': 'crates/gpui/src/style.rs',
        'module': 'style::tests::',
        'cases': 'highlight_style_cases.json',
        'reference': 'highlight-style-reference.ndjson',
        'provenance': 'results/provenance/highlight-style.json',
        'tests': (
            'test_basic_highlight_style_combination',
            'test_combine_highlights',
            'test_text_style_refinement',
        ),
        'limitation': ('The candidate highlight style reproduces the upstream merge, color blend, '
                       'segment combination, and text-style refinement rules in f64; blended HSLA '
                       'channels are compared after rounding to six decimal places.'),
    },
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--family', choices=sorted(FAMILIES), required=True)
    parser.add_argument('--cases', type=Path)
    parser.add_argument('--reference', type=Path)
    parser.add_argument('--provenance', type=Path)
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/small-module.log'))
    args = parser.parse_args()

    spec = FAMILIES[args.family]
    cases = json.loads((args.cases or ROOT / spec['cases']).read_text())
    tasks = []
    if isinstance(spec['tests'], dict):
        for module, names in spec['tests'].items():
            for name in names:
                tasks.append((module, name))
    else:
        for name in spec['tests']:
            tasks.append((spec['module'], name))
    if isinstance(spec['tests'], dict):
        declared = sorted(case['upstream_test'] for case in cases)
        expected = sorted(
            spec['prefix'] + module.split('::')[0] + '::' + name
            for module, name in tasks)
    else:
        declared = sorted({case['upstream_test'] for case in cases})
        expected = sorted(spec['prefix'] + name for name in spec['tests'])
    if declared != expected:
        raise ValueError('cases do not cover the declared upstream tests')

    logs = []
    ran = []
    for module, name in tasks:
        cargo_module = '::'.join(module.split('::')[1:]) if isinstance(spec['tests'], dict) else module
        full = cargo_module + name
        test_args = ['test', '-p', 'gpui']
        if not spec.get('integration'):
            test_args.append('--lib')
        if spec.get('features'):
            test_args += ['--features', spec['features']]
        test_args += ['--locked', '--', full]
        result = oracle.command('cargo', *test_args,
                                cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.startswith('test ' + cargo_module)
                  and line.endswith('... ok')]
        if passed.count(full) != 1:
            raise ValueError(f'{full}: did not run exactly once: {passed}')
        ran.append(full)
    args.tests_log.write_text('\n'.join(logs))
    ran = sorted(ran)
    source_files = spec['source'].split(',')
    source_sha = (sha(args.zed / source_files[0]) if len(source_files) == 1
                  else {path: sha(args.zed / path) for path in source_files})
    toolchain = json.loads(
        (ROOT / 'results/provenance/line-wrapper.json').read_text())['toolchain']
    reference = args.reference or ROOT / spec['reference']
    rows = ''.join(json.dumps({'id': case['id'], 'value': case['expected']},
                              separators=(',', ':')) + '\n' for case in cases)
    reference.write_text(rows)
    canonical = '\n'.join(ran) + f'\n{len(ran)} passed; 0 failed'
    provenance = {
        'kind': 'gpui-test-assertions',
        'zed_revision': PIN,
        'zed_clean': True,
        'source_path': spec['source'],
        'source_sha256': source_sha,
        'toolchain': toolchain,
        'upstream_tests': 'cargo test -p gpui --lib --locked -- ' + (
            ' '.join(sorted({'::'.join(module.split('::')[1:]) for module, _ in tasks})) if isinstance(spec['tests'], dict)
            else spec['module']),
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases or ROOT / spec['cases']),
        'reference_sha256': sha(reference),
        'limitation': spec['limitation'],
    }
    provenance_path = args.provenance or ROOT / spec['provenance']
    provenance_path.parent.mkdir(parents=True, exist_ok=True)
    provenance_path.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"{args.family}: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
