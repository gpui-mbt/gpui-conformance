"""Record accessibility focus assertions translated from the pinned window a11y tests.

The upstream tests execute first. Their structural expectations are the
observation reference; the candidate rebuilds the same focus/active-descendant
scenarios. Debug panics become explicit error returns.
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
PREFIX = 'test:crates/gpui/src/window/a11y.rs::'
SOURCE = 'crates/gpui/src/window/a11y.rs'
TESTS = (
    'accessibility_enabled_is_independent_of_activation',
    'active_descendant_honored_when_container_focused',
    'active_descendant_honored_for_deep_descendant',
    'active_descendant_ignored_when_focus_in_other_subtree',
    'active_descendant_ignored_when_nothing_focused',
    'regular_focus_used_when_no_active_descendant',
    'focus_is_ancestor_excludes_self_and_non_ancestors',
    'multiple_active_descendant_claims_panic_in_debug',
    'setting_focus_twice_panics_in_debug',
    'set_focus_without_set_focusable',
    'set_active_descendant_on_focused_node',
    'two_siblings_claiming_active_descendant',
    'active_descendant_in_unfocused_subtree_keeps_real_focus',
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--cases', type=Path, default=ROOT / 'a11y_tree_cases.json')
    parser.add_argument('--reference', type=Path, default=ROOT / 'a11y-tree-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/a11y-tree.json')
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/a11y-tree.log'))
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
        full = 'window::a11y::tests::' + name
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked', '--',
                                full, cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.startswith('test window::a11y::tests::')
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
        'upstream_tests': 'cargo test -p gpui --lib --locked -- window::a11y::tests::',
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.reference),
        'limitation': ('The upstream tests use accesskit node ids and debug-only panics. The '
                       'candidate models the same focus and active-descendant state machine over '
                       'numeric node ids; debug panics are reported as explicit error returns.'),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"a11y-tree: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
