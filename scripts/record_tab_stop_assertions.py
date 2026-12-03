"""Record focus-order assertions translated from the pinned tab_stop tests.

The upstream unit tests are executed first. Their expected orders are the
reference observations; this script does not reimplement `TabStopMap`. The
translated cases carry the upstream test identity so a drift in the test set is
detected.
"""

import argparse
import hashlib
import json
import re
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import record_gpui_oracle as oracle

ROOT = Path(__file__).resolve().parents[1]
PIN = '990565e563c9973425dac6dd72606b0d2dd9e21f'
PREFIX = 'test:crates/gpui/src/tab_stop.rs::'
SOURCE = 'crates/gpui/src/tab_stop.rs'
EXPECTED = 10


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate(cases):
    if len(cases) != EXPECTED:
        raise ValueError(f'expected {EXPECTED} upstream tab-stop cases, found {len(cases)}')
    seen = set()
    for case in cases:
        key = case.get('id')
        if (not isinstance(key, str) or key in seen or case.get('upstream_test') != PREFIX + key):
            raise ValueError(f'invalid or duplicate case {key!r}')
        seen.add(key)
        ops = case.get('ops')
        if not isinstance(ops, list) or not ops:
            raise ValueError(f'{key}: empty operation list')
        labels = 0
        stops = 0
        for op in ops:
            if not isinstance(op, str):
                raise ValueError(f'{key}: non-string operation')
            if op == 'e':
                continue
            if not re.fullmatch('[snb][0-9]', op):
                raise ValueError(f'{key}: invalid operation {op!r}')
            if op[0] in 'sn':
                labels += 1
                if op[0] == 's':
                    stops += 1
        expected = case.get('expected')
        required = {'next', 'prev', 'overflow_next', 'overflow_prev', 'anchors'}
        if not isinstance(expected, dict) or expected.keys() != required:
            raise ValueError(f'{key}: invalid expected block')
        nxt, prev = expected['next'], expected['prev']
        if (len(nxt) != stops or len(prev) != stops or prev != list(reversed(nxt))
                or expected['overflow_next'] != nxt[0] or expected['overflow_prev'] != nxt[-1]):
            raise ValueError(f'{key}: inconsistent order assertions')
        if any(not re.fullmatch('n[0-9]+', label) for label in nxt):
            raise ValueError(f'{key}: invalid labels')
        for anchor, result in expected['anchors'].items():
            label, direction = anchor.split(':')
            if direction not in ('next', 'prev') or result not in nxt or not re.fullmatch('n[0-9]+', label):
                raise ValueError(f'{key}: invalid anchor {anchor!r}')
        if case.get('anchors') != list(expected['anchors'].keys()):
            raise ValueError(f'{key}: candidate anchor list differs from the reference')
    return cases


def run_tests(zed, names):
    result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked', '--',
                            'tab_stop::tests::', cwd=zed, env=oracle.cargo_env())
    log = result.stdout + result.stderr
    found = sorted(line.split()[1] for line in log.splitlines()
                   if line.startswith('test tab_stop::tests::') and line.endswith('... ok'))
    expected = sorted('tab_stop::tests::' + name for name in names)
    if found != expected:
        raise ValueError(f'upstream test set drifted: {found!r}')
    canonical = '\n'.join(found) + f'\n{len(found)} passed; 0 failed'
    return log, found, hashlib.sha256(canonical.encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--zed', required=True, type=Path)
    parser.add_argument('--cases', type=Path, default=ROOT / 'tab_stop_cases.json')
    parser.add_argument('--output', type=Path, default=ROOT / 'results/tab-stop-reference.ndjson')
    parser.add_argument('--provenance', type=Path, default=ROOT / 'results/provenance/tab-stop.json')
    parser.add_argument('--tests-log', type=Path)
    args = parser.parse_args()
    zed = args.zed.resolve()
    oracle.validate_pin(zed)
    cases = validate(json.loads(args.cases.read_text()))
    log, names, tests_sha = run_tests(zed, [c['id'] for c in cases])
    if args.tests_log:
        args.tests_log.parent.mkdir(parents=True, exist_ok=True)
        args.tests_log.write_text(log)
    source = subprocess.check_output(['git', '-C', str(zed), 'show', f'{PIN}:{SOURCE}'])
    rows = ''.join(json.dumps({'id': c['id'], **c['expected']}, separators=(',', ':')) + '\n'
                   for c in cases)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rows)
    provenance = {
        'kind': 'gpui-test-assertions',
        'zed_revision': oracle.git(zed, 'rev-parse', 'HEAD'),
        'zed_clean': True,
        'source_path': SOURCE,
        'source_sha256': hashlib.sha256(source).hexdigest(),
        'toolchain': oracle.toolchain(),
        'upstream_tests': 'cargo test -p gpui --lib --locked -- tab_stop::tests::',
        'upstream_tests_passed': True,
        'upstream_tests_ran': names,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': tests_sha,
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.output),
        'limitation': 'Expected orders are translated from the pinned test bodies; the pinned tests are executed, not reimplemented.',
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f'{len(cases)} cases, {len(names)} upstream tests, rustc {provenance["toolchain"]["rustc"]}')


if __name__ == '__main__':
    main()
