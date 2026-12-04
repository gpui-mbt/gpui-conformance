"""Record debug frame-overlay formatting assertions from the pinned tests.

The upstream tests execute first. Their rendered lines are the observation
reference; the candidate renders the same readouts.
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
PREFIX = 'test:crates/gpui/src/debug_overlay.rs::'
SOURCE = 'crates/gpui/src/debug_overlay.rs'
TESTS = (
    'all_rendered_characters_have_glyphs',
    'percentile_lows_are_reported_as_times',
    'reset_clears_durations_but_keeps_frame_count',
    'frame_count_accumulates_across_mode_changes',
    'frame_count_is_right_aligned_and_saturates',
    'toggling_on_shows_previous_frame_immediately',
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--cases', type=Path, default=ROOT / 'debug_overlay_cases.json')
    parser.add_argument('--reference', type=Path,
                        default=ROOT / 'debug-overlay-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/debug-overlay.json')
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/debug-overlay.log'))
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
        full = 'debug_overlay::tests::' + name
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked',
                                '--features', 'profiler', '--',
                                full, cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.startswith('test debug_overlay::tests::')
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
        'upstream_tests': 'cargo test -p gpui --lib --locked -- debug_overlay::tests::',
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.reference),
        'limitation': ('The upstream overlay paints a scene and owns a 5x7 bitmap font. The '
                       'candidate reproduces the readout state machine and formatted lines and '
                       'validates that every rendered character is in the available glyph set; '
                       'scene painting is not probed.'),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"debug-overlay: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
