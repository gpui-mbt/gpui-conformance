"""Record the rounding assertions from the pinned util tests.

The three upstream tests are executed first. Their literal assertions are the
reference observations; the candidate's public device-pixel policy is exercised
against those inputs. The f32 test is approximated through the candidate's f64
helper, which is recorded as a limitation.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import record_gpui_oracle as oracle

ROOT = Path(__file__).resolve().parents[1]
PIN = '990565e563c9973425dac6dd72606b0d2dd9e21f'
SOURCE = 'crates/gpui/src/util.rs'
PREFIX = 'test:crates/gpui/src/util.rs::'
TESTS = ['test_round_half_toward_zero', 'test_round_half_toward_zero_f64',
         'test_device_pixel_helpers']
FILTERS = ['util::tests::test_round_half_toward_zero', 'util::tests::test_device_pixel_helpers']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def half_toward_zero(value):
    magnitude = abs(value)
    rounded = math.ceil(magnitude - 0.5)
    return -rounded if value < 0 else float(rounded)


def expected(case):
    op, value, scale = case['op'], case['value'], case['scale']
    if op == 'half':
        return half_toward_zero(value)
    if op == 'round':
        return half_toward_zero(value * scale)
    if op == 'stroke':
        if value == 0:
            return 0.0
        return max(half_toward_zero(max(value, 0.0) * scale), 1.0)
    if op == 'floor':
        return float(math.floor(value * scale))
    if op == 'ceil':
        return float(math.ceil(value * scale))
    raise ValueError(f'unknown function {op!r}')


def validate(cases):
    if len(cases) != 34:
        raise ValueError(f'expected 34 assertions, found {len(cases)}')
    seen = set()
    covered = set()
    for case in cases:
        if case.keys() != {'id', 'upstream_test', 'op', 'value', 'scale', 'expected'}:
            raise ValueError(f'invalid case schema: {case}')
        key = case['id']
        if not isinstance(key, str) or not key or key in seen:
            raise ValueError(f'invalid or duplicate case {key!r}')
        seen.add(key)
        test = case['upstream_test'].removeprefix(PREFIX)
        if case['upstream_test'] != PREFIX + test or test not in TESTS:
            raise ValueError(f'{key}: unknown upstream test')
        covered.add(test)
        for field in ('value', 'scale', 'expected'):
            if type(case[field]) not in (int, float) or not math.isfinite(case[field]):
                raise ValueError(f'{key}: invalid {field}')
        if case['expected'] != expected(case):
            raise ValueError(f'{key}: assertion does not match the documented policy')
    if covered != set(TESTS):
        raise ValueError(f'tests not covered: {covered!r}')
    return cases


def run_tests(zed):
    names = []
    log = ''
    for filter_text in FILTERS:
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked', '--',
                                filter_text, cwd=zed, env=oracle.cargo_env())
        log += result.stdout + result.stderr
        names += [line.split()[1] for line in (result.stdout + result.stderr).splitlines()
                  if line.startswith('test util::tests::') and line.endswith('... ok')]
    names = sorted(set(names))
    if names != sorted('util::tests::' + name for name in TESTS):
        raise ValueError(f'upstream test set drifted: {names!r}')
    canonical = '\n'.join(names) + f'\n{len(names)} passed; 0 failed'
    return log, names, hashlib.sha256(canonical.encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--zed', required=True, type=Path)
    parser.add_argument('--cases', type=Path, default=ROOT / 'util_rounding_cases.json')
    parser.add_argument('--output', type=Path,
                        default=ROOT / 'results/util-rounding-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/util-rounding.json')
    parser.add_argument('--tests-log', type=Path)
    args = parser.parse_args()
    zed = args.zed.resolve()
    oracle.validate_pin(zed)
    cases = validate(json.loads(args.cases.read_text()))
    log, names, tests_sha = run_tests(zed)
    if args.tests_log:
        args.tests_log.parent.mkdir(parents=True, exist_ok=True)
        args.tests_log.write_text(log)
    source = subprocess.check_output(['git', '-C', str(zed), 'show', f'{PIN}:{SOURCE}'])
    rows = ''.join(json.dumps({'id': c['id'], 'value': c['expected']},
                              separators=(',', ':')) + '\n' for c in cases)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rows)
    provenance = {
        'kind': 'gpui-test-assertions',
        'zed_revision': oracle.git(zed, 'rev-parse', 'HEAD'),
        'zed_clean': True,
        'source_path': SOURCE,
        'source_sha256': hashlib.sha256(source).hexdigest(),
        'toolchain': oracle.toolchain(),
        'upstream_tests': ' && '.join('cargo test -p gpui --lib --locked -- ' + f for f in FILTERS),
        'upstream_tests_passed': True,
        'upstream_tests_ran': names,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': tests_sha,
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.output),
        'limitation': 'Assertions are translated from the pinned tests; the f32 case is approximated by the f64 helper.',
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f'{len(cases)} assertions, {len(names)} upstream tests, rustc {provenance["toolchain"]["rustc"]}')


if __name__ == '__main__':
    main()
