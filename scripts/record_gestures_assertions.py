"""Record gesture-recognizer assertions from the pinned gesture tests.

The upstream tests execute first. Their tap, pan, momentum, and offer
expectations are the observation reference; the candidate models the same
recognizer with explicit monotonic-millisecond timestamps.
"""

import argparse
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import record_gpui_oracle as oracle

ROOT = Path(__file__).resolve().parents[1]
PIN = '990565e563c9973425dac6dd72606b0d2dd9e21f'
PREFIX = 'test:crates/gpui/src/gestures.rs::'
SOURCE = 'crates/gpui/src/gestures.rs'
TESTS = (
    'cancelled_pan_emits_cancelled_scroll_and_no_tap',
    'catching_a_fling_pans_immediately_and_never_taps',
    'catching_a_fling_takes_the_axis_from_the_new_touch',
    'claimed_long_press_emits_cancelled_for_its_touch_only',
    'claimed_long_press_emits_phased_stream_without_tap',
    'claimed_touch_drag_emits_phased_stream_without_pan_or_tap',
    'completed_touch_id_cannot_claim_replacement_touch',
    'concurrent_touches_are_ignored_while_one_is_active',
    'consecutive_taps_accumulate_tap_count',
    'diagonal_release_flings_only_on_locked_axis',
    'fast_release_starts_momentum_that_decays_to_a_stop',
    'flick_velocity_reflects_release_speed_not_window_average',
    'fling_curves_are_sane_for_both_physics',
    'long_press_cannot_be_offered_after_pending_touch_resolves',
    'long_press_offer_is_one_shot_and_specific_to_pending_touch',
    'momentum_is_frame_rate_independent',
    'new_touch_interrupts_momentum',
    'ongoing_scroll_ignores_zero_delta_and_resets_when_ended',
    'ongoing_scroll_ignores_zero_delta_movement',
    'ongoing_scroll_locks_to_dominant_axis',
    'ongoing_scroll_starts_new_gesture_at_timeout_boundary',
    'ongoing_scroll_supports_moved_only_platforms',
    'ongoing_scroll_unlocks_when_direction_changes',
    'predicted_overshoot_folds_into_the_fling_without_scrolling_backwards',
    'predicted_positions_do_not_emit_false_reversals',
    'predicted_positions_lead_the_pan_but_totals_converge_on_release',
    'samples_before_a_pause_do_not_contribute_velocity',
    'slow_release_does_not_start_momentum',
    'spline_position_table_matches_the_bezier_curve',
    'touch_beyond_slop_resolves_to_pan',
    'touch_pan_locks_to_horizontal_axis',
    'touch_pan_stays_locked_to_its_initial_dominant_axis',
    'touch_within_slop_resolves_to_tap',
    'unclaimed_long_press_can_still_become_a_pan',
    'unclaimed_long_press_remains_a_tap_candidate',
    'unclaimed_touch_drag_remains_a_pan_candidate',
    'unrelated_touch_cannot_end_or_cancel_pending_touch',
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--cases', type=Path, default=ROOT / 'gestures_cases.json')
    parser.add_argument('--reference', type=Path,
                        default=ROOT / 'gestures-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/gestures.json')
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/gestures.log'))
    args = parser.parse_args()

    cases = json.loads(args.cases.read_text())
    declared = sorted({case['upstream_test'] for case in cases})
    if declared != sorted(PREFIX + name for name in TESTS):
        raise ValueError('cases do not cover the declared upstream tests')
    for case in cases:
        if not isinstance(case.get('expected'), dict):
            raise ValueError(f"{case['id']}: malformed expectation")

    logs = []
    ran = []
    for name in TESTS:
        full = 'gestures::tests::' + name
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked', '--',
                                full, cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.startswith('test gestures::tests::')
                  and line.endswith('... ok')]
        if passed.count(full) != 1:
            raise ValueError(f'{full}: did not run exactly once: {passed}')
        ran.append(full)
    args.tests_log.write_text('\n'.join(logs))
    ran = sorted(ran)
    source_sha = sha(args.zed / SOURCE)
    toolchain = json.loads(
        (ROOT / 'results/provenance/line-wrapper.json').read_text())['toolchain']
    rows = ''.join(json.dumps({'id': case['id'], 'value': case['expected']},
                              separators=(',', ':')) + '\n' for case in cases)
    args.reference.write_text(rows)
    canonical = '\n'.join(ran) + f'\n{len(ran)} passed; 0 failed'
    provenance = {
        'kind': 'gpui-test-assertions',
        'zed_revision': PIN,
        'zed_clean': True,
        'source_path': SOURCE,
        'source_sha256': source_sha,
        'toolchain': toolchain,
        'upstream_tests': 'cargo test -p gpui --lib --locked -- gestures::tests::',
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.reference),
        'limitation': ('The upstream recognizer uses wall-clock Instants and f32 pixel math. '
                       'The candidate takes explicit monotonic-millisecond timestamps and f64 '
                       'coordinates, and models the AOSP friction spline with the same sample '
                       'table. Observations are gesture kinds, phases, filtered deltas, tap '
                       'counts, offer outcomes, and momentum/curve invariants.'),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"gestures: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
