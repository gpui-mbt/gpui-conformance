"""Validate that committed GPUI observations match their full-build provenance."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIN = '990565e563c9973425dac6dd72606b0d2dd9e21f'
FAMILIES = ('bounds-intersects', 'bounds-join', 'bounds-contains', 'pixels-to-i32', 'app-entity', 'color-hex', 'keymap-context', 'keymap-bindings', 'platform-window', 'rgba-float', 'line-wrapper', 'color-background')
REQUIRED = {'kind', 'zed_revision', 'zed_clean', 'gpui_crate', 'gpui_features', 'toolchain',
            'command', 'upstream_tests', 'upstream_tests_passed', 'upstream_tests_ran',
            'upstream_tests_failed', 'upstream_tests_sha256',
            'oracle_lock_sha256', 'zed_lock_sha256',
            'cases_sha256', 'reference_sha256'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    lock = sha(ROOT / 'adapters/gpui_oracle/Cargo.lock')
    seen = set()
    for family in FAMILIES:
        provenance = json.loads((ROOT / 'results/provenance' / f'{family}.json').read_text())
        if provenance.keys() != REQUIRED:
            raise ValueError(f'{family}: unexpected provenance schema')
        if provenance['kind'] != 'gpui-crate' or provenance['zed_revision'] != PIN:
            raise ValueError(f'{family}: not the pinned gpui crate build')
        if provenance['zed_clean'] is not True or provenance['upstream_tests_passed'] is not True:
            raise ValueError(f'{family}: evidence did not come from a clean passing run')
        if provenance['gpui_features'] != ['test-support'] or provenance['gpui_crate'] != 'crates/gpui':
            raise ValueError(f'{family}: wrong crate or features')
        if provenance['upstream_tests_failed'] != 0 or not provenance['upstream_tests_ran']:
            raise ValueError(f'{family}: upstream tests did not run successfully')
        canonical = ('\n'.join(sorted(provenance['upstream_tests_ran']))
                     + f"\n{len(provenance['upstream_tests_ran'])} passed; 0 failed")
        if provenance['upstream_tests_sha256'] != hashlib.sha256(canonical.encode()).hexdigest():
            raise ValueError(f'{family}: upstream test-outcome digest is inconsistent')
        if not provenance['toolchain']['rustc'].startswith('rustc '):
            raise ValueError(f'{family}: toolchain is not recorded')
        if provenance['oracle_lock_sha256'] != lock:
            raise ValueError(f'{family}: oracle lock differs from the committed lock')
        cases = ROOT / f"{family.replace('-', '_')}_cases.json"
        ref = ROOT / 'results' / f'{family}-reference.ndjson'
        if provenance['cases_sha256'] != sha(cases):
            raise ValueError(f'{family}: case digest drifted')
        if provenance['reference_sha256'] != sha(ref):
            raise ValueError(f'{family}: reference digest drifted')
        rows = [json.loads(line) for line in ref.read_text().splitlines()]
        if len(rows) != len(json.loads(cases.read_text())):
            raise ValueError(f'{family}: observation count differs from the case list')
        seen.add(family)
    if seen != set(FAMILIES):
        raise ValueError('missing family evidence')
    image_fit = json.loads((ROOT / 'results/provenance/image-fit.json').read_text())
    if (image_fit.get('kind') != 'gpui-test-assertions'
            or image_fit.get('zed_revision') != PIN
            or image_fit.get('zed_clean') is not True
            or image_fit.get('source_path') != 'crates/gpui/src/elements/img.rs'
            or image_fit.get('upstream_tests_passed') is not True
            or image_fit.get('upstream_tests_failed') != 0
            or len(image_fit.get('upstream_tests_ran', [])) != 5
            or image_fit.get('cases_sha256') != sha(ROOT / 'image_fit_cases.json')
            or image_fit.get('reference_sha256') != sha(ROOT / 'image-fit-reference.ndjson')):
        raise ValueError('image fit assertion evidence is invalid')
    asset_cache = json.loads((ROOT / 'results/provenance/asset-cache.json').read_text())
    if (asset_cache.get('kind') != 'gpui-test-assertions'
            or asset_cache.get('zed_revision') != PIN
            or asset_cache.get('zed_clean') is not True
            or asset_cache.get('source_path') != 'crates/gpui/src/asset_cache.rs'
            or asset_cache.get('upstream_tests_passed') is not True
            or asset_cache.get('upstream_tests_failed') != 0
            or len(asset_cache.get('upstream_tests_ran', [])) != 5
            or asset_cache.get('cases_sha256') != sha(ROOT / 'asset_cache_cases.json')
            or asset_cache.get('reference_sha256') != sha(ROOT / 'asset-cache-reference.ndjson')):
        raise ValueError('asset cache assertion evidence is invalid')
    input_hot_reload = json.loads((ROOT / 'results/provenance/input-hot-reload.json').read_text())
    if (input_hot_reload.get('kind') != 'gpui-test-assertions'
            or input_hot_reload.get('zed_revision') != PIN
            or input_hot_reload.get('zed_clean') is not True
            or input_hot_reload.get('source_path') != 'crates/gpui/src/input.rs'
            or input_hot_reload.get('upstream_tests_passed') is not True
            or input_hot_reload.get('upstream_tests_failed') != 0
            or len(input_hot_reload.get('upstream_tests_ran', [])) != 4
            or input_hot_reload.get('cases_sha256') != sha(ROOT / 'input_hot_reload_cases.json')
            or input_hot_reload.get('reference_sha256') != sha(ROOT / 'input-hot-reload-reference.ndjson')):
        raise ValueError('input hot reload assertion evidence is invalid')
    core_async_image = json.loads((ROOT / 'results/provenance/core-async-image.json').read_text())
    if (core_async_image.get('kind') != 'gpui-test-assertions'
            or core_async_image.get('zed_revision') != PIN
            or core_async_image.get('zed_clean') is not True
            or core_async_image.get('source_path') != 'crates/gpui/src/executor.rs'
            or core_async_image.get('upstream_tests_passed') is not True
            or core_async_image.get('upstream_tests_failed') != 0
            or len(core_async_image.get('upstream_tests_ran', [])) != 7
            or core_async_image.get('cases_sha256') != sha(ROOT / 'core_async_image_cases.json')
            or core_async_image.get('reference_sha256') != sha(ROOT / 'core-async-image-reference.ndjson')):
        raise ValueError('core async image assertion evidence is invalid')
    core_semantics = json.loads((ROOT / 'results/provenance/core-semantics.json').read_text())
    if (core_semantics.get('kind') != 'gpui-test-assertions'
            or core_semantics.get('zed_revision') != PIN
            or core_semantics.get('zed_clean') is not True
            or core_semantics.get('source_path') != 'crates/gpui/src/util.rs'
            or core_semantics.get('upstream_tests_passed') is not True
            or core_semantics.get('upstream_tests_failed') != 0
            or len(core_semantics.get('upstream_tests_ran', [])) != 6
            or core_semantics.get('cases_sha256') != sha(ROOT / 'core_semantics_cases.json')
            or core_semantics.get('reference_sha256') != sha(ROOT / 'core-semantics-reference.ndjson')):
        raise ValueError('core semantics assertion evidence is invalid')
    svg_animation = json.loads((ROOT / 'results/provenance/svg-animation.json').read_text())
    if (svg_animation.get('kind') != 'gpui-test-assertions'
            or svg_animation.get('zed_revision') != PIN
            or svg_animation.get('zed_clean') is not True
            or svg_animation.get('source_path') != 'crates/gpui/src/elements/svg.rs'
            or svg_animation.get('upstream_tests_passed') is not True
            or svg_animation.get('upstream_tests_failed') != 0
            or len(svg_animation.get('upstream_tests_ran', [])) != 4
            or svg_animation.get('cases_sha256') != sha(ROOT / 'svg_animation_cases.json')
            or svg_animation.get('reference_sha256') != sha(ROOT / 'svg-animation-reference.ndjson')):
        raise ValueError('svg animation assertion evidence is invalid')
    svg_renderer_state = json.loads((ROOT / 'results/provenance/svg-renderer-state.json').read_text())
    if (svg_renderer_state.get('kind') != 'gpui-test-assertions'
            or svg_renderer_state.get('zed_revision') != PIN
            or svg_renderer_state.get('zed_clean') is not True
            or svg_renderer_state.get('source_path') != 'crates/gpui/src/svg_renderer.rs'
            or svg_renderer_state.get('upstream_tests_passed') is not True
            or svg_renderer_state.get('upstream_tests_failed') != 0
            or len(svg_renderer_state.get('upstream_tests_ran', [])) != 8
            or svg_renderer_state.get('cases_sha256') != sha(ROOT / 'svg_renderer_state_cases.json')
            or svg_renderer_state.get('reference_sha256') != sha(ROOT / 'svg-renderer-state-reference.ndjson')):
        raise ValueError('svg renderer assertion evidence is invalid')
    window_frame = json.loads((ROOT / 'results/provenance/window-frame.json').read_text())
    if (window_frame.get('kind') != 'gpui-test-assertions'
            or window_frame.get('zed_revision') != PIN
            or window_frame.get('zed_clean') is not True
            or window_frame.get('source_path') != 'crates/gpui/src/window.rs'
            or window_frame.get('upstream_tests_passed') is not True
            or window_frame.get('upstream_tests_failed') != 0
            or len(window_frame.get('upstream_tests_ran', [])) != 3
            or window_frame.get('cases_sha256') != sha(ROOT / 'window_frame_cases.json')
            or window_frame.get('reference_sha256') != sha(ROOT / 'window-frame-reference.ndjson')):
        raise ValueError('window frame assertion evidence is invalid')
    anchored_position = json.loads((ROOT / 'results/provenance/anchored-position.json').read_text())
    if (anchored_position.get('kind') != 'gpui-test-assertions'
            or anchored_position.get('zed_revision') != PIN
            or anchored_position.get('zed_clean') is not True
            or anchored_position.get('source_path') != 'crates/gpui/src/elements/anchored.rs'
            or anchored_position.get('upstream_tests_passed') is not True
            or anchored_position.get('upstream_tests_failed') != 0
            or len(anchored_position.get('upstream_tests_ran', [])) != 4
            or anchored_position.get('cases_sha256') != sha(ROOT / 'anchored_position_cases.json')
            or anchored_position.get('reference_sha256') != sha(ROOT / 'anchored-position-reference.ndjson')):
        raise ValueError('anchored position assertion evidence is invalid')
    div_gestures = json.loads((ROOT / 'results/provenance/div-gestures.json').read_text())
    if (div_gestures.get('kind') != 'gpui-test-assertions'
            or div_gestures.get('zed_revision') != PIN
            or div_gestures.get('zed_clean') is not True
            or div_gestures.get('source_path') != 'crates/gpui/src/elements/div.rs'
            or div_gestures.get('upstream_tests_passed') is not True
            or div_gestures.get('upstream_tests_failed') != 0
            or len(div_gestures.get('upstream_tests_ran', [])) != 6
            or div_gestures.get('cases_sha256') != sha(ROOT / 'div_gestures_cases.json')
            or div_gestures.get('reference_sha256') != sha(ROOT / 'div-gestures-reference.ndjson')):
        raise ValueError('div gestures assertion evidence is invalid')
    animation_state = json.loads((ROOT / 'results/provenance/animation-state.json').read_text())
    if (animation_state.get('kind') != 'gpui-test-assertions'
            or animation_state.get('zed_revision') != PIN
            or animation_state.get('zed_clean') is not True
            or animation_state.get('source_path') != 'crates/gpui/src/elements/animation.rs'
            or animation_state.get('upstream_tests_passed') is not True
            or animation_state.get('upstream_tests_failed') != 0
            or len(animation_state.get('upstream_tests_ran', [])) != 6
            or animation_state.get('cases_sha256') != sha(ROOT / 'animation_state_cases.json')
            or animation_state.get('reference_sha256') != sha(ROOT / 'animation-state-reference.ndjson')):
        raise ValueError('animation state assertion evidence is invalid')
    threaded_dispatcher = json.loads((ROOT / 'results/provenance/threaded-dispatcher.json').read_text())
    if (threaded_dispatcher.get('kind') != 'gpui-test-assertions'
            or threaded_dispatcher.get('zed_revision') != PIN
            or threaded_dispatcher.get('zed_clean') is not True
            or threaded_dispatcher.get('source_path') != 'crates/gpui/src/platform/threaded_dispatcher.rs'
            or threaded_dispatcher.get('upstream_tests_passed') is not True
            or threaded_dispatcher.get('upstream_tests_failed') != 0
            or len(threaded_dispatcher.get('upstream_tests_ran', [])) != 8
            or threaded_dispatcher.get('cases_sha256') != sha(ROOT / 'threaded_dispatcher_cases.json')
            or threaded_dispatcher.get('reference_sha256') != sha(ROOT / 'threaded-dispatcher-reference.ndjson')):
        raise ValueError('threaded dispatcher assertion evidence is invalid')
    modifier_observation = json.loads((ROOT / 'results/provenance/modifier-observation.json').read_text())
    if (modifier_observation.get('kind') != 'gpui-test-assertions'
            or modifier_observation.get('zed_revision') != PIN
            or modifier_observation.get('zed_clean') is not True
            or modifier_observation.get('source_path') != 'crates/gpui/src/key_dispatch.rs'
            or modifier_observation.get('upstream_tests_passed') is not True
            or modifier_observation.get('upstream_tests_failed') != 0
            or len(modifier_observation.get('upstream_tests_ran', [])) != 6
            or modifier_observation.get('cases_sha256') != sha(ROOT / 'modifier_observation_cases.json')
            or modifier_observation.get('reference_sha256') != sha(ROOT / 'modifier-observation-reference.ndjson')):
        raise ValueError('modifier observation assertion evidence is invalid')
    input_preference = json.loads((ROOT / 'results/provenance/input-preference.json').read_text())
    if (input_preference.get('kind') != 'gpui-test-assertions'
            or input_preference.get('zed_revision') != PIN
            or input_preference.get('zed_clean') is not True
            or input_preference.get('source_path') != 'crates/gpui/src/key_dispatch.rs'
            or input_preference.get('upstream_tests_passed') is not True
            or input_preference.get('upstream_tests_failed') != 0
            or len(input_preference.get('upstream_tests_ran', [])) != 3
            or input_preference.get('cases_sha256') != sha(ROOT / 'input_preference_cases.json')
            or input_preference.get('reference_sha256') != sha(ROOT / 'input-preference-reference.ndjson')):
        raise ValueError('input preference assertion evidence is invalid')
    pending_input = json.loads((ROOT / 'results/provenance/pending-input.json').read_text())
    if (pending_input.get('kind') != 'gpui-test-assertions'
            or pending_input.get('zed_revision') != PIN
            or pending_input.get('zed_clean') is not True
            or pending_input.get('source_path') != 'crates/gpui/src/key_dispatch.rs'
            or pending_input.get('upstream_tests_passed') is not True
            or pending_input.get('upstream_tests_failed') != 0
            or len(pending_input.get('upstream_tests_ran', [])) != 11
            or pending_input.get('cases_sha256') != sha(ROOT / 'pending_input_cases.json')
            or pending_input.get('reference_sha256') != sha(ROOT / 'pending-input-reference.ndjson')):
        raise ValueError('pending input assertion evidence is invalid')
    window_paint = json.loads((ROOT / 'results/provenance/window-paint.json').read_text())
    if (window_paint.get('kind') != 'gpui-test-assertions'
            or window_paint.get('zed_revision') != PIN
            or window_paint.get('zed_clean') is not True
            or window_paint.get('source_path') != 'crates/gpui/src/window.rs'
            or window_paint.get('upstream_tests_passed') is not True
            or window_paint.get('upstream_tests_failed') != 0
            or len(window_paint.get('upstream_tests_ran', [])) != 5
            or window_paint.get('cases_sha256') != sha(ROOT / 'window_paint_cases.json')
            or window_paint.get('reference_sha256') != sha(ROOT / 'window-paint-reference.ndjson')):
        raise ValueError('window paint assertion evidence is invalid')
    window_focus = json.loads((ROOT / 'results/provenance/window-focus.json').read_text())
    if (window_focus.get('kind') != 'gpui-test-assertions'
            or window_focus.get('zed_revision') != PIN
            or window_focus.get('zed_clean') is not True
            or window_focus.get('source_path') != 'crates/gpui/src/window.rs'
            or window_focus.get('upstream_tests_passed') is not True
            or window_focus.get('upstream_tests_failed') != 0
            or len(window_focus.get('upstream_tests_ran', [])) != 6
            or window_focus.get('cases_sha256') != sha(ROOT / 'window_focus_cases.json')
            or window_focus.get('reference_sha256') != sha(ROOT / 'window-focus-reference.ndjson')):
        raise ValueError('window focus assertion evidence is invalid')
    native_view_state = json.loads((ROOT / 'results/provenance/native-view-state.json').read_text())
    if (native_view_state.get('kind') != 'gpui-test-assertions'
            or native_view_state.get('zed_revision') != PIN
            or native_view_state.get('zed_clean') is not True
            or native_view_state.get('source_path') != 'crates/gpui/src/window/native_view.rs'
            or native_view_state.get('upstream_tests_passed') is not True
            or native_view_state.get('upstream_tests_failed') != 0
            or len(native_view_state.get('upstream_tests_ran', [])) != 11
            or native_view_state.get('cases_sha256') != sha(ROOT / 'native_view_state_cases.json')
            or native_view_state.get('reference_sha256') != sha(ROOT / 'native-view-state-reference.ndjson')):
        raise ValueError('native view assertion evidence is invalid')
    taffy_cache = json.loads((ROOT / 'results/provenance/taffy-cache.json').read_text())
    if (taffy_cache.get('kind') != 'gpui-test-assertions'
            or taffy_cache.get('zed_revision') != PIN
            or taffy_cache.get('zed_clean') is not True
            or taffy_cache.get('source_path') != 'crates/gpui/src/taffy.rs'
            or taffy_cache.get('upstream_tests_passed') is not True
            or taffy_cache.get('upstream_tests_failed') != 0
            or len(taffy_cache.get('upstream_tests_ran', [])) != 10
            or taffy_cache.get('cases_sha256') != sha(ROOT / 'taffy_cache_cases.json')
            or taffy_cache.get('reference_sha256') != sha(ROOT / 'taffy-cache-reference.ndjson')):
        raise ValueError('taffy cache assertion evidence is invalid')
    div_interaction = json.loads((ROOT / 'results/provenance/div-interaction.json').read_text())
    if (div_interaction.get('kind') != 'gpui-test-assertions'
            or div_interaction.get('zed_revision') != PIN
            or div_interaction.get('zed_clean') is not True
            or div_interaction.get('source_path') != 'crates/gpui/src/elements/div.rs'
            or div_interaction.get('upstream_tests_passed') is not True
            or div_interaction.get('upstream_tests_failed') != 0
            or len(div_interaction.get('upstream_tests_ran', [])) != 9
            or div_interaction.get('cases_sha256') != sha(ROOT / 'div_interaction_cases.json')
            or div_interaction.get('reference_sha256') != sha(ROOT / 'div-interaction-reference.ndjson')):
        raise ValueError('div interaction assertion evidence is invalid')
    keyboard_activation = json.loads((ROOT / 'results/provenance/keyboard-activation.json').read_text())
    if (keyboard_activation.get('kind') != 'gpui-test-assertions'
            or keyboard_activation.get('zed_revision') != PIN
            or keyboard_activation.get('zed_clean') is not True
            or keyboard_activation.get('source_path') != 'crates/gpui/src/elements/div.rs'
            or keyboard_activation.get('upstream_tests_passed') is not True
            or keyboard_activation.get('upstream_tests_failed') != 0
            or len(keyboard_activation.get('upstream_tests_ran', [])) != 7
            or keyboard_activation.get('cases_sha256') != sha(ROOT / 'keyboard_activation_cases.json')
            or keyboard_activation.get('reference_sha256') != sha(ROOT / 'keyboard-activation-reference.ndjson')):
        raise ValueError('keyboard activation assertion evidence is invalid')
    tooltip_state = json.loads((ROOT / 'results/provenance/tooltip-state.json').read_text())
    if (tooltip_state.get('kind') != 'gpui-test-assertions'
            or tooltip_state.get('zed_revision') != PIN
            or tooltip_state.get('zed_clean') is not True
            or tooltip_state.get('source_path') != 'crates/gpui/src/elements/div.rs'
            or tooltip_state.get('upstream_tests_passed') is not True
            or tooltip_state.get('upstream_tests_failed') != 0
            or len(tooltip_state.get('upstream_tests_ran', [])) != 7
            or tooltip_state.get('cases_sha256') != sha(ROOT / 'tooltip_state_cases.json')
            or tooltip_state.get('reference_sha256') != sha(ROOT / 'tooltip-state-reference.ndjson')):
        raise ValueError('tooltip state assertion evidence is invalid')
    list_insets = json.loads((ROOT / 'results/provenance/list-insets.json').read_text())
    if (list_insets.get('kind') != 'gpui-test-assertions'
            or list_insets.get('zed_revision') != PIN
            or list_insets.get('zed_clean') is not True
            or list_insets.get('source_path') != 'crates/gpui/src/elements/list.rs'
            or list_insets.get('upstream_tests_passed') is not True
            or list_insets.get('upstream_tests_failed') != 0
            or len(list_insets.get('upstream_tests_ran', [])) != 7
            or list_insets.get('cases_sha256') != sha(ROOT / 'list_insets_cases.json')
            or list_insets.get('reference_sha256') != sha(ROOT / 'list-insets-reference.ndjson')):
        raise ValueError('list insets assertion evidence is invalid')
    list_remeasure = json.loads((ROOT / 'results/provenance/list-remeasure.json').read_text())
    if (list_remeasure.get('kind') != 'gpui-test-assertions'
            or list_remeasure.get('zed_revision') != PIN
            or list_remeasure.get('zed_clean') is not True
            or list_remeasure.get('source_path') != 'crates/gpui/src/elements/list.rs'
            or list_remeasure.get('upstream_tests_passed') is not True
            or list_remeasure.get('upstream_tests_failed') != 0
            or len(list_remeasure.get('upstream_tests_ran', [])) != 6
            or list_remeasure.get('cases_sha256') != sha(ROOT / 'list_remeasure_cases.json')
            or list_remeasure.get('reference_sha256') != sha(ROOT / 'list-remeasure-reference.ndjson')):
        raise ValueError('list remeasure assertion evidence is invalid')
    list_scroll = json.loads((ROOT / 'results/provenance/list-scroll.json').read_text())
    if (list_scroll.get('kind') != 'gpui-test-assertions'
            or list_scroll.get('zed_revision') != PIN
            or list_scroll.get('zed_clean') is not True
            or list_scroll.get('source_path') != 'crates/gpui/src/elements/list.rs'
            or list_scroll.get('upstream_tests_passed') is not True
            or list_scroll.get('upstream_tests_failed') != 0
            or len(list_scroll.get('upstream_tests_ran', [])) != 12
            or list_scroll.get('cases_sha256') != sha(ROOT / 'list_scroll_cases.json')
            or list_scroll.get('reference_sha256') != sha(ROOT / 'list-scroll-reference.ndjson')):
        raise ValueError('list scroll assertion evidence is invalid')
    list_query = json.loads((ROOT / 'results/provenance/list-query.json').read_text())
    if (list_query.get('kind') != 'gpui-test-assertions'
            or list_query.get('zed_revision') != PIN
            or list_query.get('zed_clean') is not True
            or list_query.get('source_path') != 'crates/gpui/src/elements/list.rs'
            or list_query.get('upstream_tests_passed') is not True
            or list_query.get('upstream_tests_failed') != 0
            or len(list_query.get('upstream_tests_ran', [])) != 7
            or list_query.get('cases_sha256') != sha(ROOT / 'list_query_cases.json')
            or list_query.get('reference_sha256') != sha(ROOT / 'list-query-reference.ndjson')):
        raise ValueError('list query assertion evidence is invalid')
    window_atlas = json.loads((ROOT / 'results/provenance/window-atlas.json').read_text())
    if (window_atlas.get('kind') != 'gpui-test-assertions'
            or window_atlas.get('zed_revision') != PIN
            or window_atlas.get('zed_clean') is not True
            or window_atlas.get('source_path') != 'crates/gpui/src/window.rs'
            or window_atlas.get('upstream_tests_passed') is not True
            or window_atlas.get('upstream_tests_failed') != 0
            or len(window_atlas.get('upstream_tests_ran', [])) != 7
            or window_atlas.get('cases_sha256') != sha(ROOT / 'window_atlas_cases.json')
            or window_atlas.get('reference_sha256') != sha(ROOT / 'window-atlas-reference.ndjson')):
        raise ValueError('window atlas assertion evidence is invalid')
    window_underline = json.loads((ROOT / 'results/provenance/window-underline.json').read_text())
    if (window_underline.get('kind') != 'gpui-test-assertions'
            or window_underline.get('zed_revision') != PIN
            or window_underline.get('zed_clean') is not True
            or window_underline.get('source_path') != 'crates/gpui/src/window.rs'
            or window_underline.get('upstream_tests_passed') is not True
            or window_underline.get('upstream_tests_failed') != 0
            or len(window_underline.get('upstream_tests_ran', [])) != 4
            or window_underline.get('cases_sha256') != sha(ROOT / 'window_underline_cases.json')
            or window_underline.get('reference_sha256') != sha(ROOT / 'window-underline-reference.ndjson')):
        raise ValueError('window underline assertion evidence is invalid')
    window_touch = json.loads((ROOT / 'results/provenance/window-touch.json').read_text())
    if (window_touch.get('kind') != 'gpui-test-assertions'
            or window_touch.get('zed_revision') != PIN
            or window_touch.get('zed_clean') is not True
            or window_touch.get('source_path') != 'crates/gpui/src/window.rs'
            or window_touch.get('upstream_tests_passed') is not True
            or window_touch.get('upstream_tests_failed') != 0
            or len(window_touch.get('upstream_tests_ran', [])) != 6
            or window_touch.get('cases_sha256') != sha(ROOT / 'window_touch_cases.json')
            or window_touch.get('reference_sha256') != sha(ROOT / 'window-touch-reference.ndjson')):
        raise ValueError('window touch assertion evidence is invalid')
    window_events = json.loads((ROOT / 'results/provenance/window-events.json').read_text())
    if (window_events.get('kind') != 'gpui-test-assertions'
            or window_events.get('zed_revision') != PIN
            or window_events.get('zed_clean') is not True
            or window_events.get('source_path') != 'crates/gpui/src/window.rs'
            or window_events.get('upstream_tests_passed') is not True
            or window_events.get('upstream_tests_failed') != 0
            or len(window_events.get('upstream_tests_ran', [])) != 6
            or window_events.get('cases_sha256') != sha(ROOT / 'window_events_cases.json')
            or window_events.get('reference_sha256') != sha(ROOT / 'window-events-reference.ndjson')):
        raise ValueError('window events assertion evidence is invalid')
    window_state = json.loads((ROOT / 'results/provenance/window-state.json').read_text())
    if (window_state.get('kind') != 'gpui-test-assertions'
            or window_state.get('zed_revision') != PIN
            or window_state.get('zed_clean') is not True
            or window_state.get('source_path') != 'crates/gpui/src/window.rs'
            or window_state.get('upstream_tests_passed') is not True
            or window_state.get('upstream_tests_failed') != 0
            or len(window_state.get('upstream_tests_ran', [])) != 6
            or window_state.get('cases_sha256') != sha(ROOT / 'window_state_cases.json')
            or window_state.get('reference_sha256') != sha(ROOT / 'window-state-reference.ndjson')):
        raise ValueError('window state assertion evidence is invalid')
    frame_loop = json.loads((ROOT / 'results/provenance/frame-loop.json').read_text())
    if (frame_loop.get('kind') != 'gpui-test-assertions'
            or frame_loop.get('zed_revision') != PIN
            or frame_loop.get('zed_clean') is not True
            or frame_loop.get('source_path') != 'crates/gpui/src/window.rs'
            or frame_loop.get('upstream_tests_passed') is not True
            or frame_loop.get('upstream_tests_failed') != 0
            or len(frame_loop.get('upstream_tests_ran', [])) != 4
            or frame_loop.get('cases_sha256') != sha(ROOT / 'frame_loop_cases.json')
            or frame_loop.get('reference_sha256') != sha(ROOT / 'frame-loop-reference.ndjson')):
        raise ValueError('frame loop assertion evidence is invalid')
    frame_pacing = json.loads((ROOT / 'results/provenance/frame-pacing.json').read_text())
    if (frame_pacing.get('kind') != 'gpui-test-assertions'
            or frame_pacing.get('zed_revision') != PIN
            or frame_pacing.get('zed_clean') is not True
            or frame_pacing.get('source_path') != 'crates/gpui/src/window.rs'
            or frame_pacing.get('upstream_tests_passed') is not True
            or frame_pacing.get('upstream_tests_failed') != 0
            or len(frame_pacing.get('upstream_tests_ran', [])) != 4
            or frame_pacing.get('cases_sha256') != sha(ROOT / 'frame_pacing_cases.json')
            or frame_pacing.get('reference_sha256') != sha(ROOT / 'frame-pacing-reference.ndjson')):
        raise ValueError('frame pacing assertion evidence is invalid')
    app_events = json.loads((ROOT / 'results/provenance/app-events.json').read_text())
    if (app_events.get('kind') != 'gpui-test-assertions'
            or app_events.get('zed_revision') != PIN
            or app_events.get('zed_clean') is not True
            or app_events.get('source_path') != 'crates/gpui/src/app/test_context.rs'
            or app_events.get('upstream_tests_passed') is not True
            or app_events.get('upstream_tests_failed') != 0
            or len(app_events.get('upstream_tests_ran', [])) != 8
            or app_events.get('cases_sha256') != sha(ROOT / 'app_events_cases.json')
            or app_events.get('reference_sha256') != sha(ROOT / 'app-events-reference.ndjson')):
        raise ValueError('app events assertion evidence is invalid')
    animation_timeline = json.loads((ROOT / 'results/provenance/animation-timeline.json').read_text())
    if (animation_timeline.get('kind') != 'gpui-test-assertions'
            or animation_timeline.get('zed_revision') != PIN
            or animation_timeline.get('zed_clean') is not True
            or animation_timeline.get('source_path') != 'crates/gpui/src/elements/animation.rs'
            or animation_timeline.get('upstream_tests_passed') is not True
            or animation_timeline.get('upstream_tests_failed') != 0
            or len(animation_timeline.get('upstream_tests_ran', [])) != 4
            or animation_timeline.get('cases_sha256') != sha(ROOT / 'animation_timeline_cases.json')
            or animation_timeline.get('reference_sha256') != sha(ROOT / 'animation-timeline-reference.ndjson')):
        raise ValueError('animation timeline assertion evidence is invalid')
    animation = json.loads((ROOT / 'results/provenance/animation.json').read_text())
    if (animation.get('kind') != 'gpui-test-assertions'
            or animation.get('zed_revision') != PIN
            or animation.get('zed_clean') is not True
            or animation.get('source_path') != 'crates/gpui/src/elements/animation.rs'
            or animation.get('upstream_tests_passed') is not True
            or animation.get('upstream_tests_failed') != 0
            or len(animation.get('upstream_tests_ran', [])) != 7
            or animation.get('cases_sha256') != sha(ROOT / 'animation_cases.json')
            or animation.get('reference_sha256') != sha(ROOT / 'animation-reference.ndjson')):
        raise ValueError('animation assertion evidence is invalid')
    app_state = json.loads((ROOT / 'results/provenance/app-state.json').read_text())
    if (app_state.get('kind') != 'gpui-test-assertions'
            or app_state.get('zed_revision') != PIN
            or app_state.get('zed_clean') is not True
            or app_state.get('source_path') != 'crates/gpui/src/app.rs'
            or app_state.get('upstream_tests_passed') is not True
            or app_state.get('upstream_tests_failed') != 0
            or len(app_state.get('upstream_tests_ran', [])) != 8
            or app_state.get('cases_sha256') != sha(ROOT / 'app_state_cases.json')
            or app_state.get('reference_sha256') != sha(ROOT / 'app-state-reference.ndjson')):
        raise ValueError('app state assertion evidence is invalid')
    profiler_properties = json.loads((ROOT / 'results/provenance/profiler-properties.json').read_text())
    profiler_sources = profiler_properties.get('source_sha256')
    if (profiler_properties.get('kind') != 'gpui-test-assertions'
            or profiler_properties.get('zed_revision') != PIN
            or profiler_properties.get('zed_clean') is not True
            or profiler_properties.get('source_path') !=
                'crates/gpui/src/profiler/journal.rs,crates/gpui/src/profiler/hang.rs'
            or not isinstance(profiler_sources, dict) or len(profiler_sources) != 2
            or profiler_properties.get('upstream_tests_passed') is not True
            or profiler_properties.get('upstream_tests_failed') != 0
            or len(profiler_properties.get('upstream_tests_ran', [])) != 3
            or profiler_properties.get('cases_sha256') != sha(ROOT / 'profiler_properties_cases.json')
            or profiler_properties.get('reference_sha256') != sha(ROOT / 'profiler-properties-reference.ndjson')):
        raise ValueError('profiler properties assertion evidence is invalid')
    app_harness = json.loads((ROOT / 'results/provenance/app-harness.json').read_text())
    if (app_harness.get('kind') != 'gpui-test-assertions'
            or app_harness.get('zed_revision') != PIN
            or app_harness.get('zed_clean') is not True
            or app_harness.get('source_path') != 'crates/gpui/src/app/test_app.rs'
            or app_harness.get('upstream_tests_passed') is not True
            or app_harness.get('upstream_tests_failed') != 0
            or len(app_harness.get('upstream_tests_ran', [])) != 3
            or app_harness.get('cases_sha256') != sha(ROOT / 'app_harness_cases.json')
            or app_harness.get('reference_sha256') != sha(ROOT / 'app-harness-reference.ndjson')):
        raise ValueError('app harness assertion evidence is invalid')
    core_lifecycle = json.loads((ROOT / 'results/provenance/core-lifecycle.json').read_text())
    core_lifecycle_sources = core_lifecycle.get('source_sha256')
    if (core_lifecycle.get('kind') != 'gpui-test-assertions'
            or core_lifecycle.get('zed_revision') != PIN
            or core_lifecycle.get('zed_clean') is not True
            or core_lifecycle.get('source_path') !=
                'crates/gpui/src/text_system/line_layout.rs,crates/gpui/src/element.rs'
            or not isinstance(core_lifecycle_sources, dict) or len(core_lifecycle_sources) != 2
            or core_lifecycle.get('upstream_tests_passed') is not True
            or core_lifecycle.get('upstream_tests_failed') != 0
            or len(core_lifecycle.get('upstream_tests_ran', [])) != 3
            or core_lifecycle.get('cases_sha256') != sha(ROOT / 'core_lifecycle_cases.json')
            or core_lifecycle.get('reference_sha256') != sha(ROOT / 'core-lifecycle-reference.ndjson')):
        raise ValueError('core lifecycle assertion evidence is invalid')
    path_winding = json.loads((ROOT / 'results/provenance/path-winding.json').read_text())
    if (path_winding.get('kind') != 'gpui-test-assertions'
            or path_winding.get('zed_revision') != PIN
            or path_winding.get('zed_clean') is not True
            or path_winding.get('source_path') != 'crates/gpui/src/path_winding.rs'
            or path_winding.get('upstream_tests_passed') is not True
            or path_winding.get('upstream_tests_failed') != 0
            or len(path_winding.get('upstream_tests_ran', [])) != 4
            or path_winding.get('cases_sha256') != sha(ROOT / 'path_winding_cases.json')
            or path_winding.get('reference_sha256') != sha(ROOT / 'path-winding-reference.ndjson')):
        raise ValueError('path winding assertion evidence is invalid')
    core_identity = json.loads((ROOT / 'results/provenance/core-identity.json').read_text())
    core_sources = core_identity.get('source_sha256')
    if (core_identity.get('kind') != 'gpui-test-assertions'
            or core_identity.get('zed_revision') != PIN
            or core_identity.get('zed_clean') is not True
            or core_identity.get('source_path') !=
                'crates/gpui/tests/eq_hash.rs,crates/gpui/src/assets.rs'
            or not isinstance(core_sources, dict) or len(core_sources) != 2
            or core_identity.get('upstream_tests_passed') is not True
            or core_identity.get('upstream_tests_failed') != 0
            or len(core_identity.get('upstream_tests_ran', [])) != 3
            or core_identity.get('cases_sha256') != sha(ROOT / 'core_identity_cases.json')
            or core_identity.get('reference_sha256') != sha(ROOT / 'core-identity-reference.ndjson')):
        raise ValueError('core identity assertion evidence is invalid')
    hang_boundaries = json.loads((ROOT / 'results/provenance/hang-boundaries.json').read_text())
    if (hang_boundaries.get('kind') != 'gpui-test-assertions'
            or hang_boundaries.get('zed_revision') != PIN
            or hang_boundaries.get('zed_clean') is not True
            or hang_boundaries.get('source_path') != 'crates/gpui/src/profiler/hang.rs'
            or hang_boundaries.get('upstream_tests_passed') is not True
            or hang_boundaries.get('upstream_tests_failed') != 0
            or len(hang_boundaries.get('upstream_tests_ran', [])) != 2
            or hang_boundaries.get('cases_sha256') != sha(ROOT / 'hang_boundaries_cases.json')
            or hang_boundaries.get('reference_sha256') != sha(ROOT / 'hang-boundaries-reference.ndjson')):
        raise ValueError('hang boundaries assertion evidence is invalid')
    journal_writer = json.loads((ROOT / 'results/provenance/journal-writer.json').read_text())
    if (journal_writer.get('kind') != 'gpui-test-assertions'
            or journal_writer.get('zed_revision') != PIN
            or journal_writer.get('zed_clean') is not True
            or journal_writer.get('source_path') != 'crates/gpui/src/profiler/journal.rs'
            or journal_writer.get('upstream_tests_passed') is not True
            or journal_writer.get('upstream_tests_failed') != 0
            or len(journal_writer.get('upstream_tests_ran', [])) != 27
            or journal_writer.get('cases_sha256') != sha(ROOT / 'journal_writer_cases.json')
            or journal_writer.get('reference_sha256') != sha(ROOT / 'journal-writer-reference.ndjson')):
        raise ValueError('journal writer assertion evidence is invalid')
    journal_ring = json.loads((ROOT / 'results/provenance/journal-ring.json').read_text())
    if (journal_ring.get('kind') != 'gpui-test-assertions'
            or journal_ring.get('zed_revision') != PIN
            or journal_ring.get('zed_clean') is not True
            or journal_ring.get('source_path') != 'crates/gpui/src/profiler/journal.rs'
            or journal_ring.get('upstream_tests_passed') is not True
            or journal_ring.get('upstream_tests_failed') != 0
            or len(journal_ring.get('upstream_tests_ran', [])) != 3
            or journal_ring.get('cases_sha256') != sha(ROOT / 'journal_ring_cases.json')
            or journal_ring.get('reference_sha256') != sha(ROOT / 'journal-ring-reference.ndjson')):
        raise ValueError('journal ring assertion evidence is invalid')
    svg_fonts = json.loads((ROOT / 'results/provenance/svg-fonts.json').read_text())
    if (svg_fonts.get('kind') != 'gpui-test-assertions'
            or svg_fonts.get('zed_revision') != PIN
            or svg_fonts.get('zed_clean') is not True
            or svg_fonts.get('source_path') != 'crates/gpui/src/svg_renderer.rs'
            or svg_fonts.get('upstream_tests_passed') is not True
            or svg_fonts.get('upstream_tests_failed') != 0
            or len(svg_fonts.get('upstream_tests_ran', [])) != 4
            or svg_fonts.get('cases_sha256') != sha(ROOT / 'svg_fonts_cases.json')
            or svg_fonts.get('reference_sha256') != sha(ROOT / 'svg-fonts-reference.ndjson')):
        raise ValueError('svg font assertion evidence is invalid')
    text_system = json.loads((ROOT / 'results/provenance/text-system.json').read_text())
    if (text_system.get('kind') != 'gpui-test-assertions'
            or text_system.get('zed_revision') != PIN
            or text_system.get('zed_clean') is not True
            or text_system.get('source_path') != 'crates/gpui/src/text_system.rs'
            or text_system.get('upstream_tests_passed') is not True
            or text_system.get('upstream_tests_failed') != 0
            or len(text_system.get('upstream_tests_ran', [])) != 4
            or text_system.get('cases_sha256') != sha(ROOT / 'text_system_cases.json')
            or text_system.get('reference_sha256') != sha(ROOT / 'text-system-reference.ndjson')):
        raise ValueError('text system assertion evidence is invalid')
    builder_helpers = json.loads((ROOT / 'results/provenance/builder-helpers.json').read_text())
    builder_sources = builder_helpers.get('source_sha256')
    if (builder_helpers.get('kind') != 'gpui-test-assertions'
            or builder_helpers.get('zed_revision') != PIN
            or builder_helpers.get('zed_clean') is not True
            or builder_helpers.get('source_path') !=
                'crates/gpui/src/platform/app_menu.rs,crates/gpui/src/seeds.rs,crates/gpui/src/taffy.rs'
            or not isinstance(builder_sources, dict) or len(builder_sources) != 3
            or builder_helpers.get('upstream_tests_passed') is not True
            or builder_helpers.get('upstream_tests_failed') != 0
            or len(builder_helpers.get('upstream_tests_ran', [])) != 4
            or builder_helpers.get('cases_sha256') != sha(ROOT / 'builder_helpers_cases.json')
            or builder_helpers.get('reference_sha256') != sha(ROOT / 'builder-helpers-reference.ndjson')):
        raise ValueError('builder helpers assertion evidence is invalid')
    randomized_tree = json.loads((ROOT / 'results/provenance/randomized-tree.json').read_text())
    if (randomized_tree.get('kind') != 'gpui-test-assertions'
            or randomized_tree.get('zed_revision') != PIN
            or randomized_tree.get('zed_clean') is not True
            or randomized_tree.get('source_path') != 'crates/gpui/src/randomized_element_tree.rs'
            or randomized_tree.get('upstream_tests_passed') is not True
            or randomized_tree.get('upstream_tests_failed') != 0
            or len(randomized_tree.get('upstream_tests_ran', [])) != 3
            or randomized_tree.get('cases_sha256') != sha(ROOT / 'randomized_tree_cases.json')
            or randomized_tree.get('reference_sha256') != sha(ROOT / 'randomized-tree-reference.ndjson')):
        raise ValueError('randomized tree assertion evidence is invalid')
    highlight_style = json.loads((ROOT / 'results/provenance/highlight-style.json').read_text())
    if (highlight_style.get('kind') != 'gpui-test-assertions'
            or highlight_style.get('zed_revision') != PIN
            or highlight_style.get('zed_clean') is not True
            or highlight_style.get('source_path') != 'crates/gpui/src/style.rs'
            or highlight_style.get('upstream_tests_passed') is not True
            or highlight_style.get('upstream_tests_failed') != 0
            or len(highlight_style.get('upstream_tests_ran', [])) != 3
            or highlight_style.get('cases_sha256') != sha(ROOT / 'highlight_style_cases.json')
            or highlight_style.get('reference_sha256') != sha(ROOT / 'highlight-style-reference.ndjson')):
        raise ValueError('highlight style assertion evidence is invalid')
    paint_scene = json.loads((ROOT / 'results/provenance/paint-scene.json').read_text())
    if (paint_scene.get('kind') != 'gpui-test-assertions'
            or paint_scene.get('zed_revision') != PIN
            or paint_scene.get('zed_clean') is not True
            or paint_scene.get('source_path') != 'crates/gpui/src/scene.rs'
            or paint_scene.get('upstream_tests_passed') is not True
            or paint_scene.get('upstream_tests_failed') != 0
            or len(paint_scene.get('upstream_tests_ran', [])) != 4
            or paint_scene.get('cases_sha256') != sha(ROOT / 'paint_scene_cases.json')
            or paint_scene.get('reference_sha256') != sha(ROOT / 'paint-scene-reference.ndjson')):
        raise ValueError('paint scene assertion evidence is invalid')
    hang_incidents = json.loads((ROOT / 'results/provenance/hang-incidents.json').read_text())
    if (hang_incidents.get('kind') != 'gpui-test-assertions'
            or hang_incidents.get('zed_revision') != PIN
            or hang_incidents.get('zed_clean') is not True
            or hang_incidents.get('source_path') != 'crates/gpui/src/profiler/hang.rs'
            or hang_incidents.get('upstream_tests_passed') is not True
            or hang_incidents.get('upstream_tests_failed') != 0
            or len(hang_incidents.get('upstream_tests_ran', [])) != 12
            or hang_incidents.get('cases_sha256') != sha(ROOT / 'hang_incidents_cases.json')
            or hang_incidents.get('reference_sha256') != sha(ROOT / 'hang-incidents-reference.ndjson')):
        raise ValueError('hang incident assertion evidence is invalid')
    observer_subscriptions = json.loads((ROOT / 'results/provenance/observer-subscriptions.json').read_text())
    if (observer_subscriptions.get('kind') != 'gpui-test-assertions'
            or observer_subscriptions.get('zed_revision') != PIN
            or observer_subscriptions.get('zed_clean') is not True
            or observer_subscriptions.get('source_path') != 'crates/gpui/src/subscription.rs'
            or observer_subscriptions.get('upstream_tests_passed') is not True
            or observer_subscriptions.get('upstream_tests_failed') != 0
            or len(observer_subscriptions.get('upstream_tests_ran', [])) != 4
            or observer_subscriptions.get('cases_sha256') != sha(ROOT / 'observer_subscriptions_cases.json')
            or observer_subscriptions.get('reference_sha256') != sha(ROOT / 'observer-subscriptions-reference.ndjson')):
        raise ValueError('observer subscription assertion evidence is invalid')
    priority_queue = json.loads((ROOT / 'results/provenance/priority-queue.json').read_text())
    if (priority_queue.get('kind') != 'gpui-test-assertions'
            or priority_queue.get('zed_revision') != PIN
            or priority_queue.get('zed_clean') is not True
            or priority_queue.get('source_path') != 'crates/gpui/src/queue.rs'
            or priority_queue.get('upstream_tests_passed') is not True
            or priority_queue.get('upstream_tests_failed') != 0
            or len(priority_queue.get('upstream_tests_ran', [])) != 3
            or priority_queue.get('cases_sha256') != sha(ROOT / 'priority_queue_cases.json')
            or priority_queue.get('reference_sha256') != sha(ROOT / 'priority-queue-reference.ndjson')):
        raise ValueError('priority queue assertion evidence is invalid')
    gestures = json.loads((ROOT / 'results/provenance/gestures.json').read_text())
    if (gestures.get('kind') != 'gpui-test-assertions'
            or gestures.get('zed_revision') != PIN
            or gestures.get('zed_clean') is not True
            or gestures.get('source_path') != 'crates/gpui/src/gestures.rs'
            or gestures.get('upstream_tests_passed') is not True
            or gestures.get('upstream_tests_failed') != 0
            or len(gestures.get('upstream_tests_ran', [])) != 37
            or gestures.get('cases_sha256') != sha(ROOT / 'gestures_cases.json')
            or gestures.get('reference_sha256') != sha(ROOT / 'gestures-reference.ndjson')):
        raise ValueError('gesture assertion evidence is invalid')
    profiler_window = json.loads((ROOT / 'results/provenance/profiler-window.json').read_text())
    if (profiler_window.get('kind') != 'gpui-test-assertions'
            or profiler_window.get('zed_revision') != PIN
            or profiler_window.get('zed_clean') is not True
            or profiler_window.get('source_path') != 'crates/gpui/src/profiler.rs'
            or profiler_window.get('upstream_tests_passed') is not True
            or profiler_window.get('upstream_tests_failed') != 0
            or len(profiler_window.get('upstream_tests_ran', [])) != 16
            or profiler_window.get('cases_sha256') != sha(ROOT / 'profiler_window_cases.json')
            or profiler_window.get('reference_sha256') != sha(ROOT / 'profiler-window-reference.ndjson')):
        raise ValueError('profiler window assertion evidence is invalid')
    platform_atlas = json.loads((ROOT / 'results/provenance/platform-atlas.json').read_text())
    if (platform_atlas.get('kind') != 'gpui-test-assertions'
            or platform_atlas.get('zed_revision') != PIN
            or platform_atlas.get('zed_clean') is not True
            or platform_atlas.get('source_path') != 'crates/gpui/src/platform.rs'
            or platform_atlas.get('upstream_tests_passed') is not True
            or platform_atlas.get('upstream_tests_failed') != 0
            or len(platform_atlas.get('upstream_tests_ran', [])) != 5
            or platform_atlas.get('cases_sha256') != sha(ROOT / 'platform_atlas_cases.json')
            or platform_atlas.get('reference_sha256') != sha(ROOT / 'platform-atlas-reference.ndjson')):
        raise ValueError('platform atlas assertion evidence is invalid')
    entity_map = json.loads((ROOT / 'results/provenance/entity-map.json').read_text())
    if (entity_map.get('kind') != 'gpui-test-assertions'
            or entity_map.get('zed_revision') != PIN
            or entity_map.get('zed_clean') is not True
            or entity_map.get('source_path') != 'crates/gpui/src/app/entity_map.rs'
            or entity_map.get('upstream_tests_passed') is not True
            or entity_map.get('upstream_tests_failed') != 0
            or len(entity_map.get('upstream_tests_ran', [])) != 5
            or entity_map.get('cases_sha256') != sha(ROOT / 'entity_map_cases.json')
            or entity_map.get('reference_sha256') != sha(ROOT / 'entity-map-reference.ndjson')):
        raise ValueError('entity map assertion evidence is invalid')
    debug_overlay = json.loads((ROOT / 'results/provenance/debug-overlay.json').read_text())
    if (debug_overlay.get('kind') != 'gpui-test-assertions'
            or debug_overlay.get('zed_revision') != PIN
            or debug_overlay.get('zed_clean') is not True
            or debug_overlay.get('source_path') != 'crates/gpui/src/debug_overlay.rs'
            or debug_overlay.get('upstream_tests_passed') is not True
            or debug_overlay.get('upstream_tests_failed') != 0
            or len(debug_overlay.get('upstream_tests_ran', [])) != 6
            or debug_overlay.get('cases_sha256') != sha(ROOT / 'debug_overlay_cases.json')
            or debug_overlay.get('reference_sha256') != sha(ROOT / 'debug-overlay-reference.ndjson')):
        raise ValueError('debug overlay assertion evidence is invalid')
    bounds_tree = json.loads((ROOT / 'results/provenance/bounds-tree.json').read_text())
    if (bounds_tree.get('kind') != 'gpui-test-assertions'
            or bounds_tree.get('zed_revision') != PIN
            or bounds_tree.get('zed_clean') is not True
            or bounds_tree.get('source_path') != 'crates/gpui/src/bounds_tree.rs'
            or bounds_tree.get('upstream_tests_passed') is not True
            or bounds_tree.get('upstream_tests_failed') != 0
            or len(bounds_tree.get('upstream_tests_ran', [])) != 17
            or bounds_tree.get('cases_sha256') != sha(ROOT / 'bounds_tree_cases.json')
            or bounds_tree.get('reference_sha256') != sha(ROOT / 'bounds-tree-reference.ndjson')):
        raise ValueError('bounds tree assertion evidence is invalid')
    arena = json.loads((ROOT / 'results/provenance/arena.json').read_text())
    if (arena.get('kind') != 'gpui-test-assertions'
            or arena.get('zed_revision') != PIN
            or arena.get('zed_clean') is not True
            or arena.get('source_path') != 'crates/gpui/src/arena.rs'
            or arena.get('upstream_tests_passed') is not True
            or arena.get('upstream_tests_failed') != 0
            or len(arena.get('upstream_tests_ran', [])) != 7
            or arena.get('cases_sha256') != sha(ROOT / 'arena_cases.json')
            or arena.get('reference_sha256') != sha(ROOT / 'arena-reference.ndjson')):
        raise ValueError('arena assertion evidence is invalid')
    a11y_tree = json.loads((ROOT / 'results/provenance/a11y-tree.json').read_text())
    if (a11y_tree.get('kind') != 'gpui-test-assertions'
            or a11y_tree.get('zed_revision') != PIN
            or a11y_tree.get('zed_clean') is not True
            or a11y_tree.get('source_path') != 'crates/gpui/src/window/a11y.rs'
            or a11y_tree.get('upstream_tests_passed') is not True
            or a11y_tree.get('upstream_tests_failed') != 0
            or len(a11y_tree.get('upstream_tests_ran', [])) != 13
            or a11y_tree.get('cases_sha256') != sha(ROOT / 'a11y_tree_cases.json')
            or a11y_tree.get('reference_sha256') != sha(ROOT / 'a11y-tree-reference.ndjson')):
        raise ValueError('a11y tree assertion evidence is invalid')
    spring = json.loads((ROOT / 'results/provenance/spring.json').read_text())
    if (spring.get('kind') != 'gpui-test-assertions'
            or spring.get('zed_revision') != PIN
            or spring.get('zed_clean') is not True
            or spring.get('source_path') != 'crates/gpui/src/spring.rs'
            or spring.get('upstream_tests_passed') is not True
            or spring.get('upstream_tests_failed') != 0
            or len(spring.get('upstream_tests_ran', [])) != 11
            or spring.get('cases_sha256') != sha(ROOT / 'spring_cases.json')
            or spring.get('reference_sha256') != sha(ROOT / 'spring-reference.ndjson')):
        raise ValueError('spring assertion evidence is invalid')
    key_dispatch = json.loads((ROOT / 'results/provenance/key-dispatch.json').read_text())
    if (key_dispatch.get('kind') != 'gpui-test-assertions'
            or key_dispatch.get('zed_revision') != PIN
            or key_dispatch.get('zed_clean') is not True
            or key_dispatch.get('source_path') != 'crates/gpui/src/key_dispatch.rs'
            or key_dispatch.get('upstream_tests_passed') is not True
            or key_dispatch.get('upstream_tests_failed') != 0
            or len(key_dispatch.get('upstream_tests_ran', [])) != 5
            or key_dispatch.get('cases_sha256') != sha(ROOT / 'key_dispatch_cases.json')
            or key_dispatch.get('reference_sha256') != sha(ROOT / 'key-dispatch-reference.ndjson')):
        raise ValueError('key dispatch assertion evidence is invalid')
    line_layout = json.loads((ROOT / 'results/provenance/line-layout.json').read_text())
    if (line_layout.get('kind') != 'gpui-test-assertions'
            or line_layout.get('zed_revision') != PIN
            or line_layout.get('zed_clean') is not True
            or line_layout.get('source_path') != 'crates/gpui/src/text_system/line_layout.rs'
            or line_layout.get('upstream_tests_passed') is not True
            or line_layout.get('upstream_tests_failed') != 0
            or len(line_layout.get('upstream_tests_ran', [])) != 11
            or line_layout.get('cases_sha256') != sha(ROOT / 'line_layout_cases.json')
            or line_layout.get('reference_sha256') != sha(ROOT / 'line-layout-reference.ndjson')):
        raise ValueError('line layout assertion evidence is invalid')
    line_split = json.loads((ROOT / 'results/provenance/line-split.json').read_text())
    if (line_split.get('kind') != 'gpui-test-assertions'
            or line_split.get('zed_revision') != PIN
            or line_split.get('zed_clean') is not True
            or line_split.get('source_path') != 'crates/gpui/src/text_system/line.rs'
            or line_split.get('upstream_tests_passed') is not True
            or line_split.get('upstream_tests_failed') != 0
            or len(line_split.get('upstream_tests_ran', [])) != 9
            or line_split.get('cases_sha256') != sha(ROOT / 'line_split_cases.json')
            or line_split.get('reference_sha256') != sha(ROOT / 'line-split-reference.ndjson')):
        raise ValueError('line split assertion evidence is invalid')
    elements_a11y = json.loads(
        (ROOT / 'results/provenance/elements-a11y.json').read_text())
    if (elements_a11y.get('kind') != 'gpui-test-assertions'
            or elements_a11y.get('zed_revision') != PIN
            or elements_a11y.get('zed_clean') is not True
            or elements_a11y.get('source_path') != 'crates/gpui/src/elements/div.rs'
            or elements_a11y.get('upstream_tests_passed') is not True
            or elements_a11y.get('upstream_tests_failed') != 0
            or len(elements_a11y.get('upstream_tests_ran', [])) != 2
            or elements_a11y.get('cases_sha256') != sha(ROOT / 'elements_a11y_cases.json')
            or elements_a11y.get('reference_sha256')
            != sha(ROOT / 'elements-a11y-reference.ndjson')):
        raise ValueError('element accessibility assertion evidence is invalid')
    subscription = json.loads(
        (ROOT / 'results/provenance/subscription-set.json').read_text())
    if (subscription.get('kind') != 'gpui-test-assertions'
            or subscription.get('zed_revision') != PIN
            or subscription.get('zed_clean') is not True
            or subscription.get('source_path') != 'crates/gpui/src/subscription.rs'
            or subscription.get('upstream_tests_passed') is not True
            or subscription.get('upstream_tests_failed') != 0
            or len(subscription.get('upstream_tests_ran', [])) != 4
            or subscription.get('cases_sha256') != sha(ROOT / 'subscription_set_cases.json')
            or subscription.get('reference_sha256')
            != sha(ROOT / 'subscription-set-reference.ndjson')):
        raise ValueError('subscription assertion evidence is invalid')
    wrap_assertion = json.loads(
        (ROOT / 'results/provenance/line-wrap-assertions.json').read_text())
    if (wrap_assertion.get('kind') != 'gpui-test-assertions'
            or wrap_assertion.get('zed_revision') != PIN
            or wrap_assertion.get('zed_clean') is not True
            or wrap_assertion.get('source_path') != 'crates/gpui/src/text_system/line_wrapper.rs'
            or wrap_assertion.get('upstream_tests_passed') is not True
            or wrap_assertion.get('upstream_tests_failed') != 0
            or len(wrap_assertion.get('upstream_tests_ran', [])) != 5
            or wrap_assertion.get('cases_sha256') != sha(ROOT / 'line_wrap_assertions_cases.json')
            or wrap_assertion.get('reference_sha256')
            != sha(ROOT / 'line-wrap-assertions-reference.ndjson')):
        raise ValueError('line wrapper assertion evidence is invalid')
    assertion = json.loads((ROOT / 'results/provenance/tab-stop.json').read_text())
    if (assertion.get('kind') != 'gpui-test-assertions'
            or assertion.get('zed_revision') != PIN
            or assertion.get('zed_clean') is not True
            or assertion.get('source_path') != 'crates/gpui/src/tab_stop.rs'
            or assertion.get('upstream_tests_passed') is not True
            or assertion.get('upstream_tests_failed') != 0
            or len(assertion.get('upstream_tests_ran', [])) != 10
            or assertion.get('cases_sha256') != sha(ROOT / 'tab_stop_cases.json')
            or assertion.get('reference_sha256') != sha(ROOT / 'results/tab-stop-reference.ndjson')):
        raise ValueError('tab-stop assertion evidence is invalid')
    util = json.loads((ROOT / 'results/provenance/util-rounding.json').read_text())
    if (util.get('kind') != 'gpui-test-assertions'
            or util.get('zed_revision') != PIN
            or util.get('zed_clean') is not True
            or util.get('source_path') != 'crates/gpui/src/util.rs'
            or util.get('upstream_tests_passed') is not True
            or util.get('upstream_tests_failed') != 0
            or len(util.get('upstream_tests_ran', [])) != 3
            or util.get('cases_sha256') != sha(ROOT / 'util_rounding_cases.json')
            or util.get('reference_sha256') != sha(ROOT / 'results/util-rounding-reference.ndjson')):
        raise ValueError('util-rounding assertion evidence is invalid')
    smoke = json.loads((ROOT / 'results/provenance/app-smoke.json').read_text())
    if (smoke.get('kind') != 'gpui-crate-app-smoke' or smoke.get('zed_revision') != PIN
            or smoke.get('zed_clean') is not True
            or smoke.get('output') != 'entities=1 notifications=1 observed=1'
            or smoke.get('oracle_lock_sha256') != lock
            or not smoke.get('toolchain', {}).get('rustc', '').startswith('rustc ')):
        raise ValueError('app-runtime smoke evidence is invalid')
    print(f'validated {len(FAMILIES)} full-build families and the app smoke with {lock[:12]}')


if __name__ == '__main__':
    main()
