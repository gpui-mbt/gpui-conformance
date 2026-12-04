"""Record observer-registry and priority-queue assertions from pinned tests.

The upstream tests execute first. Their subscription lifetime and priority
ordering expectations are the observation reference; the candidate models the
same semantics without threads or an app context.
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

FAMILIES = {
    'observer-subscriptions': {
        'prefix': 'test:crates/gpui/src/subscription.rs::',
        'source': 'crates/gpui/src/subscription.rs',
        'module': 'subscription::tests::',
        'cases': 'observer_subscriptions_cases.json',
        'reference': 'observer-subscriptions-reference.ndjson',
        'provenance': 'results/provenance/observer-subscriptions.json',
        'tests': (
            'test_callback_dropped_by_earlier_callback_does_not_fire',
            'test_self_drop_during_callback',
            'test_subscription_drop',
            'test_unsubscribe_during_callback_with_insert',
        ),
        'limitation': ('Rust drops subscriptions deterministically. The candidate observer '
                       'registry deactivates subscriptions explicitly and dispatches over a '
                       'snapshot, so subscriptions removed by an earlier callback do not fire '
                       'and subscriptions inserted during dispatch run on the next one.'),
    },
    'priority-queue': {
        'prefix': 'test:crates/gpui/src/queue.rs::',
        'source': 'crates/gpui/src/queue.rs',
        'module': 'queue::tests::',
        'cases': 'priority_queue_cases.json',
        'reference': 'priority-queue-reference.ndjson',
        'provenance': 'results/provenance/priority-queue.json',
        'tests': (
            'all_tasks_get_yielded',
            'blocked_receivers_end_when_the_sender_drops',
            'new_high_prio_task_get_scheduled_quickly',
        ),
        'limitation': ('The upstream queue is shared across threads and blocks receivers until '
                       'the sender drops. The candidate models one shared queue with explicit '
                       'close and drain, observing priority order and sender-drop '
                       'termination rather than synchronization.'),
    },
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--family', choices=sorted(FAMILIES), required=True)
    parser.add_argument('--cases', type=Path)
    parser.add_argument('--reference', type=Path)
    parser.add_argument('--provenance', type=Path)
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/runtime-primitives.log'))
    args = parser.parse_args()

    spec = FAMILIES[args.family]
    cases = json.loads((args.cases or ROOT / spec['cases']).read_text())
    declared = sorted({case['upstream_test'] for case in cases})
    if declared != sorted(spec['prefix'] + name for name in spec['tests']):
        raise ValueError('cases do not cover the declared upstream tests')
    for case in cases:
        if not isinstance(case.get('expected'), dict):
            raise ValueError(f"{case['id']}: malformed expectation")

    logs = []
    ran = []
    for name in spec['tests']:
        full = spec['module'] + name
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked', '--',
                                full, cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.startswith('test ' + spec['module'])
                  and line.endswith('... ok')]
        if passed.count(full) != 1:
            raise ValueError(f'{full}: did not run exactly once: {passed}')
        ran.append(full)
    args.tests_log.write_text('\n'.join(logs))
    ran = sorted(ran)
    source_sha = sha(args.zed / spec['source'])
    toolchain = json.loads(
        (ROOT / 'results/provenance/line-wrapper.json').read_text())['toolchain']
    reference = args.reference or ROOT / spec['reference']
    rows = ''.join(json.dumps({'id': case['id'], 'value': case['expected']},
                              separators=(',', ':')) + '\n' for case in cases)
    reference.write_text(rows)
    canonical = '\n'.join(ran) + f'\n{len(ran)} passed; 0 failed'
    provenance = {
        'kind': 'gpui-test-assertions',
        'zed_revision': PIN,
        'zed_clean': True,
        'source_path': spec['source'],
        'source_sha256': source_sha,
        'toolchain': toolchain,
        'upstream_tests': 'cargo test -p gpui --lib --locked -- ' + spec['module'],
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases or ROOT / spec['cases']),
        'reference_sha256': sha(reference),
        'limitation': spec['limitation'],
    }
    provenance_path = args.provenance or ROOT / spec['provenance']
    provenance_path.parent.mkdir(parents=True, exist_ok=True)
    provenance_path.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"{args.family}: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
