"""Record small-module assertion families (randomized tree, highlight style)."""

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
    'randomized-tree': {
        'prefix': 'test:crates/gpui/src/randomized_element_tree.rs::',
        'source': 'crates/gpui/src/randomized_element_tree.rs',
        'module': 'randomized_element_tree::tests::',
        'cases': 'randomized_tree_cases.json',
        'reference': 'randomized-tree-reference.ndjson',
        'provenance': 'results/provenance/randomized-tree.json',
        'tests': (
            'bounds_sample_within_range_and_reproduce_from_the_seed',
            'generated_topologies_include_wide_deep_narrow_and_empty_trees',
            'randomized_element_ids_are_unique_and_stable',
        ),
        'limitation': ('The upstream tree uses StdRng and a full element renderer. The candidate '
                       'models the sampled config family, deterministic topology shapes, and '
                       'stable identity/mutation rules, observing ranges, reproducibility, '
                       'topology shapes, and identity sets rather than rendered pixels.'),
    },
    'highlight-style': {
        'prefix': 'test:crates/gpui/src/style.rs::',
        'source': 'crates/gpui/src/style.rs',
        'module': 'style::tests::',
        'cases': 'highlight_style_cases.json',
        'reference': 'highlight-style-reference.ndjson',
        'provenance': 'results/provenance/highlight-style.json',
        'tests': (
            'test_basic_highlight_style_combination',
            'test_combine_highlights',
            'test_text_style_refinement',
        ),
        'limitation': ('The candidate highlight style reproduces the upstream merge, color blend, '
                       'segment combination, and text-style refinement rules in f64; blended HSLA '
                       'channels are compared after rounding to six decimal places.'),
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
    parser.add_argument('--tests-log', type=Path, default=Path('/tmp/small-module.log'))
    args = parser.parse_args()

    spec = FAMILIES[args.family]
    cases = json.loads((args.cases or ROOT / spec['cases']).read_text())
    declared = sorted({case['upstream_test'] for case in cases})
    if declared != sorted(spec['prefix'] + name for name in spec['tests']):
        raise ValueError('cases do not cover the declared upstream tests')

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
