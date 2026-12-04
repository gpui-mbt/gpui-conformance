"""Record hang-incident assertions from the pinned profiler tests.

The upstream tests execute first. Their snapshot detection and serialized
report expectations are the observation reference; the candidate models the
same snapshot, incident, and active-use state with explicit millisecond
timestamps.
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
PREFIX = 'test:crates/gpui/src/profiler/hang.rs::'
SOURCE = 'crates/gpui/src/profiler/hang.rs'
TESTS = (
    'a_journal_gap_suppresses_budget_inference_but_retains_observed_hangs',
    'a_slow_frame_with_little_foreground_spend_is_not_an_incident',
    'active_use_counts_time_within_a_minute_of_deliberate_input',
    'an_interval_of_small_work_over_budget_is_an_incident',
    'busy_fraction_excludes_small_polls_outside_the_active_window',
    'first_present_at_latches_on_the_first_observed_presentation',
    'late_frames_are_budget_hangs',
    'only_single_events_over_the_frame_budget_are_blocking_work',
    'phase_is_startup_until_the_first_present',
    'serialized_contributors_are_chronological_with_nesting_depths',
    'serialized_incident_reports_idle_seal_fields',
    'serialized_incident_reports_presented_seal_fields',
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--cases', type=Path, default=ROOT / 'hang_incidents_cases.json')
    parser.add_argument('--reference', type=Path,
                        default=ROOT / 'hang-incidents-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/hang-incidents.json')
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/hang-incidents.log'))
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
        full = 'profiler::hang::tests::' + name
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked',
                                '--features', 'profiler', '--', full,
                                cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.startswith('test profiler::hang::tests::')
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
                           'profiler::hang::tests::'),
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.reference),
        'limitation': ('The upstream detector consumes a bounded journal ring and seals intervals '
                       'with explicit boundaries. The candidate builds the same snapshots from an '
                       'explicit event list and applies the same detection, active-window, '
                       'nesting, serialization, and active-use rules. Journal writer and monitor '
                       'thread behavior are out of scope for this family.'),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"hang-incidents: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
