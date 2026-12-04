"""Record window-profiler assertions from the pinned profiler tests.

The upstream tests execute first. Their frame, interval, and input-latency
expectations are the observation reference; the candidate models the same
window profiler with explicit monotonic-millisecond timestamps.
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
PREFIX = 'test:crates/gpui/src/profiler.rs::'
SOURCE = 'crates/gpui/src/profiler.rs'
TESTS = (
    'disabling_tracing_clears_frame_events',
    'excludes_input_that_arrives_during_a_draw',
    'frame_work_starts_at_the_later_of_signal_and_invalidation',
    'frames_are_split_by_refresh_interval_and_classified',
    'ignores_re_presents_of_unchanged_frames',
    'interruptions_drop_latency_samples_but_hiding_keeps_draw_work',
    'missed_frames_stretch_the_recorded_interval',
    'overlapping_trace_scopes_keep_tracing_enabled',
    'records_dirty_to_present_durations',
    'records_draw_events_only_while_tracing',
    'records_every_draw_duration',
    'records_input_latency_at_the_frame_presentation_timestamp',
    'records_intervals_between_presents_of_gpu_scene_animations',
    'records_intervals_only_between_animation_frames',
    'records_present_events_for_newly_drawn_frames',
    'skips_intervals_for_inactive_windows',
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--cases', type=Path, default=ROOT / 'profiler_window_cases.json')
    parser.add_argument('--reference', type=Path,
                        default=ROOT / 'profiler-window-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/profiler-window.json')
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/profiler-window.log'))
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
        full = 'profiler::tests::' + name
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked',
                                '--features', 'profiler', '--', full,
                                cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.startswith('test profiler::tests::')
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
        'upstream_tests': ('cargo test -p gpui --lib --locked --features profiler -- '
                           'profiler::tests::'),
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.reference),
        'limitation': ('The upstream profiler uses wall-clock Instants and a global foreground '
                       'journal for power and visibility validity. The candidate takes explicit '
                       'monotonic-millisecond timestamps and models interruptions as explicit '
                       'notifications. Observations are histogram lengths, bucket counts, frame '
                       'classification totals, and recorded trace events, not wall-clock '
                       'durations.'),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"profiler-window: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
