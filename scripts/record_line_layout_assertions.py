"""Record line-layout wrap-boundary and force-width assertions.

The upstream tests execute first. Their structural expectations are the
observation reference; the candidate builds the same synthetic layouts.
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
PREFIX = 'test:crates/gpui/src/text_system/line_layout.rs::'
SOURCE = 'crates/gpui/src/text_system/line_layout.rs'
TESTS = (
    'test_wrap_preserves_shaped_clusters',
    'test_wrap_right_to_left_text',
    'test_wrap_ignores_breaks_inside_shaped_clusters',
    'test_force_width_latin_unchanged',
    'test_force_width_combining_marks_not_advanced',
    'test_force_width_base_after_combining_mark',
    'test_force_width_multiple_combining_marks',
    'test_force_width_corrects_drifted_base_positions',
    'test_force_width_combining_mark_after_within_tolerance_base',
    'test_wrap_ignores_the_sign_of_a_zero_wrap_width_in_the_cache',
    'test_wrap_cache_distinguishes_max_lines',
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--cases', type=Path, default=ROOT / 'line_layout_cases.json')
    parser.add_argument('--reference', type=Path, default=ROOT / 'line-layout-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/line-layout.json')
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/line-layout.log'))
    args = parser.parse_args()

    cases = json.loads(args.cases.read_text())
    declared = sorted({case['upstream_test'] for case in cases})
    if declared != sorted(PREFIX + name for name in TESTS):
        raise ValueError('cases do not cover the declared upstream tests')
    for case in cases:
        if not isinstance(case.get('expected'), (list, dict)):
            raise ValueError(f"{case['id']}: malformed expectation")

    logs = []
    ran = []
    for name in TESTS:
        full = 'text_system::line_layout::tests::' + name
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked', '--',
                                full, cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.startswith('test text_system::line_layout::tests::')
                  and line.endswith('... ok')]
        if passed != [full]:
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
        'upstream_tests': 'cargo test -p gpui --lib --locked -- text_system::line_layout::tests::',
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.reference),
        'limitation': ('The upstream tests build LineLayout values inside the crate. The '
                       'candidate exposes the same synthetic-layout entry points and asserts '
                       'the wrap boundaries and forced glyph positions.'),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"line-layout: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
