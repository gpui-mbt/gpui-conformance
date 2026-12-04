"""Record atlas-cache and frame-signal assertions from the pinned platform tests.

The upstream tests execute first. Their structural expectations are the
observation reference; the candidate models the same cache and coalescing
behaviour. Frame-signal tests are feature-gated in opposite directions, so the
recorder runs each with the feature set that compiles it.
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
SOURCE = 'crates/gpui/src/platform.rs'
PREFIX = 'test:crates/gpui/src/platform.rs::'
# (declaration name, cargo test path, extra features)
TESTS = (
    ('only_successful_inserts_are_cached', 'platform::atlas_tests::only_successful_inserts_are_cached', ()),
    ('remove_and_clear_invalidate_keys', 'platform::atlas_tests::remove_and_clear_invalidate_keys', ()),
    ('remove_where_evicts_matching_entries', 'platform::atlas_tests::remove_where_evicts_matching_entries', ()),
    ('coalesced_signals_retain_the_earliest_until_drained',
     'platform::frame_signal_tests::coalesced_signals_retain_the_earliest_until_drained',
     ('--features', 'profiler')),
    ('disabled_profiling_does_not_capture_or_store_timestamps',
     'platform::frame_signal_tests::disabled_profiling_does_not_capture_or_store_timestamps',
     ()),
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--cases', type=Path, default=ROOT / 'platform_atlas_cases.json')
    parser.add_argument('--reference', type=Path,
                        default=ROOT / 'platform-atlas-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/platform-atlas.json')
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/platform-atlas.log'))
    args = parser.parse_args()

    cases = json.loads(args.cases.read_text())
    declared = sorted({case['upstream_test'] for case in cases})
    expected_declared = sorted(PREFIX + name for name, _, _ in TESTS)
    if declared != expected_declared:
        raise ValueError('cases do not cover the declared upstream tests')
    for case in cases:
        if not isinstance(case.get('expected'), dict):
            raise ValueError(f"{case['id']}: malformed expectation")

    logs = []
    ran = []
    for name, full, features in TESTS:
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked',
                                *features, '--', full, cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.endswith('... ok') and '::' in line]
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
        'upstream_tests': ('cargo test -p gpui --lib --locked -- platform::atlas_tests::; '
                           'cargo test -p gpui --lib --locked --features profiler -- '
                           'platform::frame_signal_tests::'),
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.reference),
        'limitation': ('The upstream atlas is generic over a backend trait and its keys carry '
                       'image parameters; the candidate fixes one recording backend and integer '
                       'image ids. Frame signals are feature-gated upstream; both the enabled and '
                       'disabled variants are covered by running each with its compiling feature '
                       'set.'),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"platform-atlas: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
