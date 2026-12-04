"""Record GPUI observations by building and running the pinned gpui crate.

Unlike the retired source-slice adapters, this links the real crate from a full
Zed checkout, so upstream workspace resolution, feature flags and dependency
versions are the ones the pinned revision declares. The Rust toolchain is
recorded in the emitted provenance.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PIN = '990565e563c9973425dac6dd72606b0d2dd9e21f'
CRATE = ROOT / 'adapters/gpui_oracle'
FAMILIES = {
    'bounds-intersects': ('bounds_intersects_cases.json', 'intersects'),
    'bounds-join': ('bounds_join_cases.json', 'join'),
    'bounds-contains': ('bounds_contains_cases.json', 'contains'),
    'pixels-to-i32': ('pixels_to_i32_cases.json', 'pixels'),
    'app-entity': ('app_entity_cases.json', 'app-entity'),
    'color-hex': ('color_hex_cases.json', 'color-hex'),
    'keymap-context': ('keymap_context_cases.json', 'keymap-context'),
    'keymap-bindings': ('keymap_bindings_cases.json', 'keymap-bindings'),
    'platform-window': ('platform_window_cases.json', 'platform-window'),
    'rgba-float': ('rgba_float_cases.json', 'rgba-float'),
    'line-wrapper': ('line_wrapper_cases.json', 'line-wrapper'),
    'color-background': ('color_background_cases.json', 'color-background'),
}
# Family -> (test filters, expected upstream test prefix/count)
UPSTREAM = {
    'app-entity': (['app::test_app::tests::test_entity_creation'], 1),
    'color-hex': (['color::tests::test_deserialize_'], 6),
    'keymap-context': ([
        'keymap::context::tests::test_parse_context',
        'keymap::context::tests::test_parse_identifiers',
        'keymap::context::tests::test_parse_negations',
        'keymap::context::tests::test_parse_equality_operators',
        'keymap::context::tests::test_parse_boolean_operators',
        'keymap::context::tests::test_parse_parenthesized_expressions',
        'keymap::context::tests::test_is_superset',
        'keymap::context::tests::test_child_operator',
        'keymap::context::tests::test_not_operator',
        'keymap::context::tests::test_context_display',
    ], 10),
    'keymap-bindings': ([
        'keymap::tests::test_keymap',
        'keymap::tests::test_depth_precedence',
        'keymap::tests::test_keymap_disabled',
        'keymap::tests::test_multiple_keystroke_binding_disabled',
        'keymap::tests::test_override_multikey',
        'keymap::tests::test_simple_disable',
        'keymap::tests::test_fail_to_disable',
        'keymap::tests::test_disable_deeper',
        'keymap::tests::test_context_precedence_with_same_source',
        'keymap::tests::test_source_precedence_sorting',
        'keymap::tests::test_disable_weaker_sources_only',
        'keymap::tests::test_bindings_for_action',
        'keymap::tests::test_targeted_unbind_ignores_target_context',
        'keymap::tests::test_bindings_for_action_keeps_binding_for_narrower_targeted_unbind',
        'keymap::tests::test_bindings_for_action_removes_binding_for_broader_targeted_unbind',
        'keymap::tests::test_pending_match_enabled',
        'keymap::tests::test_pending_match_enabled_extended',
        'keymap::tests::test_overriding_prefix',
        'keymap::tests::test_possible_next_bindings_exclude_null_bindings',
        'keymap::tests::test_possible_next_bindings_exclude_unbound_bindings',
        'keymap::tests::test_possible_next_bindings_keep_user_binding_over_base_keymap_null',
        'keymap::tests::test_possible_next_bindings_apply_disabling_by_context',
        'keymap::tests::test_possible_next_bindings_exclude_longer_chord_disabled_in_deeper_context',
        'keymap::tests::test_possible_next_bindings_exclude_disabled_bindings_with_typed_input',
    ], 24),
    'platform-window': (['platform::tests::'], 15),
    'rgba-float': (['color::tests::test_rgba_alpha', 'color::tests::test_rgba_opacity'], 2),
    'color-background': (['color::tests::test_background_solid',
                          'color::tests::test_background_linear_gradient'], 2),
    'line-wrapper': (
        ['text_system::line_wrapper::tests::test_wrap_line',
         'text_system::line_wrapper::tests::test_wrap_line_break_opportunities',
         'text_system::line_wrapper::tests::test_truncate_line_end',
         'text_system::line_wrapper::tests::test_truncate_line_start',
         'text_system::line_wrapper::tests::test_truncate_multiple_runs_end',
         'text_system::line_wrapper::tests::test_truncate_multiple_runs_start',
         'text_system::line_wrapper::tests::test_multiline_truncation_no_truncation_needed',
         'text_system::line_wrapper::tests::test_multiline_truncation_newline_fits_exactly',
         'text_system::line_wrapper::tests::test_multiline_truncation_trailing_newline',
         'text_system::line_wrapper::tests::test_multiline_truncation_preserves_breaks_after_empty_lines',
         'text_system::line_wrapper::tests::test_extra_columns_overflow_guard',
         'text_system::line_wrapper::tests::test_truncate_line_middle',
         'text_system::line_wrapper::tests::test_multiline_truncation_fits_within_wrapped_lines',
         'text_system::line_wrapper::tests::test_multiline_truncation_three_lines',
         'text_system::line_wrapper::tests::test_multiline_truncation_with_newlines',
         'text_system::line_wrapper::tests::test_multiline_truncation_newline_on_last_line'],
        16),
}
DEFAULT_UPSTREAM = (['geometry::tests::'], 3)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def command(*args, **kwargs):
    return subprocess.run(args, check=True, capture_output=True, text=True, **kwargs)


def git(repo, *args):
    return command('git', '-C', str(repo), *args).stdout.strip()


def validate_pin(zed):
    revision = git(zed, 'rev-parse', 'HEAD')
    if revision != PIN:
        raise ValueError(f'expected pinned Zed {PIN}, found {revision}')
    if git(zed, 'status', '--porcelain'):
        raise ValueError('Zed checkout is dirty; recordings must come from a clean pin')


def tsv(family, cases_path):
    rows = []
    seen = set()
    for case in json.loads(cases_path.read_text()):
        key = case['id']
        if not isinstance(key, str) or not key or key in seen:
            raise ValueError(f'invalid or duplicate case id {key!r}')
        seen.add(key)
        if family == 'pixels-to-i32':
            if case.keys() != {'id', 'token'} or case['token'] != key:
                raise ValueError(f'invalid pixel case {key!r}')
            rows.append(f'{key}\t{key}\n')
            continue
        if family == 'app-entity':
            if case.keys() != {'id', 'op'} or case['op'] not in ('create', 'read', 'update'):
                raise ValueError(f'invalid entity case {key!r}')
            rows.append(f'{key}\t{case["op"]}\n')
            continue
        if family == 'color-hex':
            if not case.keys() >= {'id', 'hex'} or not isinstance(case['hex'], str):
                raise ValueError(f'invalid color case {key!r}')
            rows.append(f'{key}\t{case["hex"]}\n')
            continue
        if family == 'keymap-context':
            if not isinstance(case.get('expected'), (str, bool)):
                raise ValueError(f'invalid keymap case {key!r}')
            rows.append(json.dumps(case, separators=(',', ':')) + '\n')
            continue
        if family == 'keymap-bindings':
            if 'bindings' not in case or 'queries' not in case:
                raise ValueError(f'invalid keymap bindings case {key!r}')
            rows.append(json.dumps(case, separators=(',', ':')) + '\n')
            continue
        if family == 'platform-window':
            if not case.keys() >= {'id', 'upstream_test', 'op', 'expected'}:
                raise ValueError(f'invalid platform case {key!r}')
            rows.append(json.dumps(case, separators=(',', ':')) + '\n')
            continue
        if family == 'rgba-float':
            if not case.keys() >= {'id', 'upstream_test', 'op', 'expected'}:
                raise ValueError(f'invalid rgba case {key!r}')
            rows.append(json.dumps(case, separators=(',', ':')) + '\n')
            continue
        if family == 'line-wrapper':
            if not case.keys() >= {'id', 'upstream_test', 'op', 'expected'}:
                raise ValueError(f'invalid line wrapper case {key!r}')
            rows.append(json.dumps(case, separators=(',', ':')) + '\n')
            continue
        if family == 'color-background':
            if not case.keys() >= {'id', 'upstream_test', 'op', 'expected'}:
                raise ValueError(f'invalid background case {key!r}')
            rows.append(json.dumps(case, separators=(',', ':')) + '\n')
            continue
        other, count = ('point', 2) if family == 'bounds-contains' else ('b', 4)
        if case.keys() != {'id', 'a', other}:
            raise ValueError(f'invalid case {key!r}')
        for field, length in (('a', 4), (other, count)):
            values = case[field]
            if (not isinstance(values, list) or len(values) != length
                    or not all(type(n) in (int, float) and math.isfinite(n) for n in values)):
                raise ValueError(f'invalid bounds for {key!r}')
        numbers = ' '.join(repr(float(n)) for n in case['a'] + case[other])
        rows.append(f'{key}\t{numbers}\n')
    if not rows:
        raise ValueError('empty case list')
    return ''.join(rows)


def materialize(work, zed):
    work.mkdir(parents=True, exist_ok=True)
    gpui = (zed / 'crates/gpui').resolve()
    template = (CRATE / 'Cargo.toml.template').read_text()
    (work / 'Cargo.toml').write_text(template.replace('__GPUI_PATH__', str(gpui)))
    src = work / 'src'
    src.mkdir(exist_ok=True)
    shutil.copy(CRATE / 'main.rs', src / 'main.rs')
    bin_dir = src / 'bin'
    bin_dir.mkdir(exist_ok=True)
    shutil.copy(CRATE / 'app_smoke.rs', bin_dir / 'app_smoke.rs')
    shutil.copy(CRATE / 'app_entity.rs', bin_dir / 'app_entity.rs')
    shutil.copy(CRATE / 'color_hex.rs', bin_dir / 'color_hex.rs')
    shutil.copy(CRATE / 'keymap_context.rs', bin_dir / 'keymap_context.rs')
    shutil.copy(CRATE / 'keymap_bindings.rs', bin_dir / 'keymap_bindings.rs')
    shutil.copy(CRATE / 'platform_window.rs', bin_dir / 'platform_window.rs')
    shutil.copy(CRATE / 'rgba_float.rs', bin_dir / 'rgba_float.rs')
    shutil.copy(CRATE / 'line_wrapper.rs', bin_dir / 'line_wrapper.rs')
    shutil.copy(CRATE / 'color_background.rs', bin_dir / 'color_background.rs')
    lock = CRATE / 'Cargo.lock'
    if lock.is_file():
        shutil.copy(lock, work / 'Cargo.lock')
    else:
        shutil.copy(zed / 'Cargo.lock', work / 'Cargo.lock')


def cargo_env():
    import os
    env = dict(os.environ)
    if 'CARGO_HOME' not in env:
        env['CARGO_HOME'] = str(ROOT.parent / '.cargo')
    target = env.get('CARGO_TARGET_DIR') or str(ROOT.parent / '.oracle-target')
    env['CARGO_TARGET_DIR'] = target
    return env


def build(work):
    args = ['cargo', 'build', '--manifest-path', str(work / 'Cargo.toml')]
    lock = work / 'Cargo.lock'
    if lock.is_file() and 'name = "gpui-conformance-oracle"' in lock.read_text():
        args.append('--locked')
    result = command(*args, env=cargo_env())
    return result.stderr


def run_oracle(work, family, data):
    binary = Path(cargo_env()['CARGO_TARGET_DIR']) / 'debug/gpui-conformance-oracle'
    name = {'app-entity': 'app_entity', 'color-hex': 'color_hex',
            'keymap-context': 'keymap_context',
            'keymap-bindings': 'keymap_bindings',
            'platform-window': 'platform_window',
            'rgba-float': 'rgba_float',
            'line-wrapper': 'line_wrapper',
            'color-background': 'color_background'}.get(family, 'gpui-conformance-oracle')
    binary = binary.with_name(name)
    result = subprocess.run([str(binary), family], input=data, text=True,
                            check=True, capture_output=True, env=cargo_env())
    return result.stdout


def run_upstream_tests(zed, family):
    filters, _ = UPSTREAM.get(family, DEFAULT_UPSTREAM)
    output = ''
    for filter_text in filters:
        result = command('cargo', 'test', '-p', 'gpui', '--lib', '--locked', '--',
                         filter_text, cwd=zed, env=cargo_env())
        output += result.stdout + result.stderr
    return output


def toolchain():
    rustc = command('rustc', '-vV').stdout
    cargo = command('cargo', '-V').stdout.strip()
    lines = dict(line.split(': ', 1) for line in rustc.splitlines() if ': ' in line)
    return {'rustc': rustc.splitlines()[0], 'host': lines.get('host'),
            'cargo': cargo, 'rustc_verbose': rustc}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--zed', required=True, type=Path)
    parser.add_argument('--work', type=Path, default=ROOT / '_build/gpui-oracle')
    parser.add_argument('--family', required=True, choices=FAMILIES)
    parser.add_argument('--cases', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--provenance', required=True, type=Path)
    parser.add_argument('--tests-log', type=Path)
    args = parser.parse_args()

    zed = args.zed.resolve()
    validate_pin(zed)
    data = tsv(args.family, args.cases)
    materialize(args.work, zed)
    build_log = build(args.work)
    (args.work / 'build.log').write_text(build_log)
    observations = run_oracle(args.work, args.family, data)
    if args.family == 'color-background':
        cases = json.loads(args.cases.read_text())
        actual = {}
        for line in observations.splitlines():
            row = json.loads(line)
            actual[row['id']] = row['value']
        for case in cases:
            if actual.get(case['id']) != case['expected']:
                raise ValueError(f"case {case['id']} disagrees with the pinned observation: "
                                 f"{actual.get(case['id'])!r} != {case['expected']!r}")
    if args.family == 'line-wrapper':
        cases = json.loads(args.cases.read_text())
        actual = {}
        for line in observations.splitlines():
            row = json.loads(line)
            actual[row['id']] = row['value']

        def width_of(text):
            width = 0.0
            for character in text:
                width += 9.6 if ord(character) < 0x10000 else 19.2
            return width

        for case in cases:
            value = actual.get(case['id'])
            if value != case['expected']:
                raise ValueError(f"case {case['id']} disagrees with the pinned observation: "
                                 f"{value!r} != {case['expected']!r}")
            checks = case.get('checks', {})
            if 'ends_with' in checks and not value['text'].endswith(checks['ends_with']):
                raise ValueError(f"case {case['id']} lost the truncation affix")
            if 'line_prefix' in checks and value['text'].split('\n')[0] != checks['line_prefix']:
                raise ValueError(f"case {case['id']} lost the first physical line")
            if 'wrap_lines_lte' in checks and value.get('wrap_count', 0) > checks['wrap_lines_lte']:
                raise ValueError(f"case {case['id']} wraps into too many lines")
            if 'second_line_width_lte' in checks:
                lines = value['text'].split('\n')
                if len(lines) > 1 and width_of(lines[1]) > checks['second_line_width_lte']:
                    raise ValueError(f"case {case['id']} second line overflows")
    if args.family == 'rgba-float':
        cases = json.loads(args.cases.read_text())
        actual = {}
        for line in observations.splitlines():
            row = json.loads(line)
            actual[row['id']] = row['value']
        for case in cases:
            if actual.get(case['id']) != case['expected']:
                raise ValueError(f"case {case['id']} disagrees with the pinned observation: "
                                 f"{actual.get(case['id'])!r} != {case['expected']!r}")
    if args.family == 'platform-window':
        cases = json.loads(args.cases.read_text())
        actual = {}
        for line in observations.splitlines():
            row = json.loads(line)
            actual[row['id']] = row['value']
        for case in cases:
            if actual.get(case['id']) != case['expected']:
                raise ValueError(f"case {case['id']} disagrees with the pinned observation: "
                                 f"{actual.get(case['id'])!r} != {case['expected']!r}")
    if args.family == 'keymap-bindings':
        cases = json.loads(args.cases.read_text())
        actual = {}
        for line in observations.splitlines():
            row = json.loads(line)
            actual[row['id']] = row['value']
        for case in cases:
            if actual.get(case['id']) != [query['expected'] for query in case['queries']]:
                raise ValueError(f"case {case['id']} disagrees with the pinned observation: "
                                 f"{actual.get(case['id'])!r}")
    if args.family == 'keymap-context':
        cases = json.loads(args.cases.read_text())
        actual = {}
        for line in observations.splitlines():
            row = json.loads(line)
            actual[row['id']] = row['value']
        for case in cases:
            if actual.get(case['id']) != case['expected']:
                raise ValueError(f"case {case['id']} disagrees with the pinned observation: "
                                 f"{actual.get(case['id'])!r} != {case['expected']!r}")
    if len(observations.splitlines()) != len(data.splitlines()):
        raise ValueError('oracle row count does not match the case list')
    tests = run_upstream_tests(zed, args.family)
    if args.tests_log:
        args.tests_log.parent.mkdir(parents=True, exist_ok=True)
        args.tests_log.write_text(tests)
    _, expected = UPSTREAM.get(args.family, DEFAULT_UPSTREAM)
    names = sorted({line.split()[1] for line in tests.splitlines()
                    if line.startswith('test ') and line.endswith('... ok')})
    summary = next((line for line in tests.splitlines() if line.startswith('test result: ')), '')
    if (not names or len(names) != expected or '0 failed' not in summary
            or (len(UPSTREAM.get(args.family, DEFAULT_UPSTREAM)[0]) == 1
                and f'{expected} passed' not in summary)):
        raise ValueError('upstream GPUI tests did not pass')
    digest = hashlib.sha256(
        ('\n'.join(names) + f'\n{len(names)} passed; 0 failed').encode()).hexdigest()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(observations)
    provenance = {
        'kind': 'gpui-crate',
        'zed_revision': git(zed, 'rev-parse', 'HEAD'),
        'zed_clean': True,
        'gpui_crate': 'crates/gpui',
        'gpui_features': ['test-support'],
        'toolchain': toolchain(),
        'command': ('cargo build --manifest-path <work>/Cargo.toml && <work>/'
                    + {'app-entity': 'app_entity', 'color-hex': 'color_hex',
                       'keymap-context': 'keymap_context',
                       'keymap-bindings': 'keymap_bindings',
                       'platform-window': 'platform_window',
                       'rgba-float': 'rgba_float',
                       'line-wrapper': 'line_wrapper',
                       'color-background': 'color_background'}.get(
                        args.family, 'gpui-conformance-oracle')
                    + f' {args.family}'),
        'upstream_tests': '; '.join(
            f'cargo test -p gpui --lib --locked -- {f}'
            for f in UPSTREAM.get(args.family, DEFAULT_UPSTREAM)[0]),
        'upstream_tests_passed': True,
        'upstream_tests_ran': names,
        'upstream_tests_failed': 0,
        'upstream_tests_sha256': digest,
        'oracle_lock_sha256': sha(args.work / 'Cargo.lock'),
        'zed_lock_sha256': sha(zed / 'Cargo.lock'),
        'cases_sha256': sha(args.cases),
        'reference_sha256': sha(args.output),
    }
    args.provenance.parent.mkdir(parents=True, exist_ok=True)
    args.provenance.write_text(json.dumps(provenance, indent=2) + '\n')
    print(f"{args.family}: {len(observations.splitlines())} observations, rustc {provenance['toolchain']['rustc']}")


if __name__ == '__main__':
    main()
