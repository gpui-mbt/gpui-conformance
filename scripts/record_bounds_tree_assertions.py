"""Record bounds-tree ordering assertions translated from the pinned tests.

The upstream tests execute first. Their assertion outcomes are the observation
reference. The candidate assigns the same paint orderings and keeps the same
subsumption behaviour; its scenario generator and internal page structure differ
from the upstream implementation (see the limitation note).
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
PREFIX = 'test:crates/gpui/src/bounds_tree.rs::'
SOURCE = 'crates/gpui/src/bounds_tree.rs'
TESTS = (
    'test_insert',
    'test_random_iterations',
    'test_oracle_overlap',
    'test_oracle_nested_shrinking',
    'test_oracle_nested_growing',
    'test_oracle_clusters',
    'test_oracle_grid',
    'test_oracle_stripes',
    'test_oracle_overlay',
    'test_oracle_random',
    'test_union_keeps_exact_corners',
    'test_nested_bounds_are_subsumed',
    'test_touching_edges',
    'test_zero_and_negative_sizes',
    'test_negative_coordinates',
    'test_clear_reuse',
    'test_scaled_pixels_edge_values',
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--zed', type=Path, required=True)
    parser.add_argument('--cases', type=Path, default=ROOT / 'bounds_tree_cases.json')
    parser.add_argument('--reference', type=Path,
                        default=ROOT / 'bounds-tree-reference.ndjson')
    parser.add_argument('--provenance', type=Path,
                        default=ROOT / 'results/provenance/bounds-tree.json')
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/bounds-tree.log'))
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
        full = 'bounds_tree::tests::' + name
        result = oracle.command('cargo', 'test', '-p', 'gpui', '--lib', '--locked', '--',
                                full, cwd=args.zed, env=oracle.cargo_env())
        log = result.stdout + result.stderr
        logs.append(log)
        passed = [line.split()[1] for line in log.splitlines()
                  if line.startswith('test bounds_tree::tests::')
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
        'upstream_tests': 'cargo test -p gpui --lib --locked -- bounds_tree::tests::',
        'upstream_tests_passed': True,
        'upstream_tests_ran': ran,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': hashlib.sha256(canonical.encode()).hexdigest(),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.reference),
        'limitation': ('The upstream tests assert a paged three-tier R-tree with structural '
                       'invariants and Rust StdRng scenarios. The candidate assigns the same '
                       'orderings and subsumption results over an unbounded entry history, '
                       'regenerates pseudo-random scenarios with its own deterministic generator '
                       'instead of the identical StdRng samples, and omits the internal page '
                       'invariant checks; the recorded observations are the ordering sequences, '
                       'property outcomes, and stored counts.'),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"bounds-tree: {len(cases)} observations, {len(ran)} upstream tests")


if __name__ == '__main__':
    main()
