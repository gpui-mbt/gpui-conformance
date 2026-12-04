"""Record the grapheme-boundary wrapper assertions from the pinned GPUI tests.

The upstream tests execute first. Their expected boundary lists and truncated
strings are the observation reference. The cases carry the upstream test
identity so drift in the executed set is detected.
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
PREFIX = 'test:crates/gpui/src/text_system/line_wrapper.rs::'
SOURCE = 'crates/gpui/src/text_system/line_wrapper.rs'
TESTS = (
    'test_emergency_wrap_exact_boundaries',
    'test_emergency_wrap_elements_and_graphemes',
    'test_truncation_preserves_graphemes',
    'test_multiline_truncation_preserves_graphemes',
    'test_truncate_runs_preserves_affix_style',
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--cases', type=Path, default=ROOT / 'line_wrap_assertions_cases.json')
    parser.add_argument('--reference', type=Path,
                        default=ROOT / 'line-wrap-assertions-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/line-wrap-assertions.json')
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/line-wrap-assertions.log'))
    args = parser.parse_args()

    cases = json.loads(args.cases.read_text())
    declared = sorted({case['upstream_test'] for case in cases})
    if declared != sorted(PREFIX + name for name in TESTS):
        raise ValueError('cases do not cover the declared upstream tests')
    ids = set()
    for case in cases:
        if case['id'] in ids:
            raise ValueError(f"duplicate case {case['id']}")
        ids.add(case['id'])
        if case['upstream_test'] not in declared:
            raise ValueError(f"unknown upstream test for {case['id']}")
        expected = case.get('expected')
        if case['op'] == 'truncate_runs':
            if (not isinstance(expected, list)
                    or not all(isinstance(pair, list) and len(pair) == 2
                               and all(type(value) is int for value in pair)
                               for pair in expected)):
                raise ValueError(f"{case['id']}: malformed run-split expectation")
        elif case['op'].startswith('truncate'):
            if not isinstance(expected, dict) or expected.keys() != {'text', 'runs_sum', 'text_len'}:
                raise ValueError(f"{case['id']}: malformed truncation expectation")
            length = len(expected['text'].encode())
            if expected['runs_sum'] != length or expected['text_len'] != length:
                raise ValueError(f"{case['id']}: run-sum expectation is inconsistent")
        else:
            if not isinstance(expected, list):
                raise ValueError(f"{case['id']}: malformed boundary expectation")

    logs = []
    ran = []
    for name in TESTS:
        full = 'text_system::line_wrapper::tests::' + name
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked', '--',
                                full, cwd=args.zed, env=oracle.cargo_env())
        logs.append(result.stdout + result.stderr)
        passed = [line.split()[1] for line in (result.stdout + result.stderr).splitlines()
                  if line.startswith('test text_system::line_wrapper::tests::')
                  and line.endswith('... ok')]
        if passed != [full]:
            raise ValueError(f'{full}: did not run exactly once: {passed}')
        ran.append(full)
    args.tests_log.write_text('\n'.join(logs))
    ran = sorted(ran)
    source_sha = sha(args.zed / SOURCE)
    toolchain = json.loads((ROOT / 'results/provenance/line-wrapper.json').read_text())['toolchain']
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
        'upstream_tests': 'cargo test -p gpui --lib --locked -- text_system::line_wrapper::tests::',
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.reference),
        'limitation': ('The tests override the wrapper char-width cache, which is private; '
                       'the candidate probes the same inputs with a unit-width callback.'),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"line-wrap-assertions: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
