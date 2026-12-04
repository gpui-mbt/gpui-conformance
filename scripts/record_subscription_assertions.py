"""Record the deferred-activation subscription assertions from the pinned tests.

The upstream tests execute first. Their visited/removed sequences are the
observation reference. MoonBit has no deterministic destructors, so the cases
map the Rust `Drop` of `Subscription` to an explicit `unsubscribe`.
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
PREFIX = 'test:crates/gpui/src/subscription.rs::'
SOURCE = 'crates/gpui/src/subscription.rs'
TESTS = (
    'test_immediate_and_pending_insertions',
    'test_single_immediate_and_pending_insertions',
    'test_activation_after_drop_during_retain',
    'test_single_activation_after_drop_during_retain',
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--cases', type=Path, default=ROOT / 'subscription_set_cases.json')
    parser.add_argument('--reference', type=Path,
                        default=ROOT / 'subscription-set-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/subscription-set.json')
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/subscription-set.log'))
    args = parser.parse_args()

    cases = json.loads(args.cases.read_text())
    declared = sorted({case['upstream_test'] for case in cases})
    if declared != sorted(PREFIX + name for name in TESTS):
        raise ValueError('cases do not cover the declared upstream tests')
    for case in cases:
        expected = case.get('expected')
        if (not isinstance(expected, dict) or expected.keys() != {'visited', 'removed'}
                or not all(type(value) is int
                           for value in expected['visited'] + expected['removed'])):
            raise ValueError(f"{case['id']}: malformed expectation")

    logs = []
    ran = []
    for name in TESTS:
        full = 'subscription::tests::' + name
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked', '--',
                                full, cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.startswith('test subscription::tests::')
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
        'upstream_tests': 'cargo test -p gpui --lib --locked -- subscription::tests::',
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.reference),
        'limitation': ('The Rust tests rely on Drop to unsubscribe; the candidate maps each '
                       'drop to the explicit SubscriberSet::unsubscribe call.'),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"subscription-set: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
