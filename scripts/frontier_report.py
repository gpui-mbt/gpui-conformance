"""Join recorded portable replay evidence to the discovered Rust test inventory.

The denominator is the discovered upstream Rust test inventory, not the number
of probes that happen to replay.  A replay report is admitted only when it
binds to the released corpus digests, the pinned Rust revision and a clean
candidate checkout.  Dirty evidence is refused rather than relabelled.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

TARGETS = ('native', 'js', 'wasm', 'wasm-gc')
STATES = 'PASS MISMATCH UNSUPPORTED INTENTIONAL_DEVIATION SKIP TIMEOUT HARNESS_ERROR NOT_RUN'.split()
# Cases whose execution was attempted.  UNSUPPORTED and NOT_RUN never count
# as executed: a refusal is not a pass and a missing run is not a failure.
EXECUTED = ('PASS', 'MISMATCH', 'TIMEOUT', 'HARNESS_ERROR')
ROOT = Path(__file__).resolve().parents[1]
# family -> (upstream declaration id, case file, reference file)
REFERENCES = {
    'intersects': ('test:crates/gpui/src/geometry.rs::test_bounds_intersects',
                   'bounds_intersects_cases.json', 'results/bounds-intersects-reference.ndjson'),
    'join': ('test:crates/gpui/src/geometry.rs::test_bounds_join',
             'bounds_join_cases.json', 'results/bounds-join-reference.ndjson'),
    'pixels-to-i32': ('test:crates/gpui/src/geometry.rs::test_pixels_to_i32',
                      'pixels_to_i32_cases.json', 'results/pixels-to-i32-reference.ndjson'),
    'app-entity': ('test:crates/gpui/src/app/test_app.rs::test_entity_creation',
                   'app_entity_cases.json', 'results/app-entity-reference.ndjson'),
    'tab-stop': (None, 'tab_stop_cases.json', 'results/tab-stop-reference.ndjson'),
    'color-hex': (None, 'color_hex_cases.json', 'results/color-hex-reference.ndjson'),
    'util-rounding': (None, 'util_rounding_cases.json', 'results/util-rounding-reference.ndjson'),
    'keymap-context': (None, 'keymap_context_cases.json', 'results/keymap-context-reference.ndjson'),
    'keymap-bindings': (None, 'keymap_bindings_cases.json', 'results/keymap-bindings-reference.ndjson'),
    'platform-window': (None, 'platform_window_cases.json', 'results/platform-window-reference.ndjson'),
    'rgba-float': (None, 'rgba_float_cases.json', 'results/rgba-float-reference.ndjson'),
    'line-wrapper': (None, 'line_wrapper_cases.json', 'results/line-wrapper-reference.ndjson'),
    'line-wrap-assertions': (None, 'line_wrap_assertions_cases.json', 'line-wrap-assertions-reference.ndjson'),
    'subscription-set': (None, 'subscription_set_cases.json', 'subscription-set-reference.ndjson'),
    'elements-a11y': (None, 'elements_a11y_cases.json', 'elements-a11y-reference.ndjson'),
    'line-split': (None, 'line_split_cases.json', 'line-split-reference.ndjson'),
    'line-layout': (None, 'line_layout_cases.json', 'line-layout-reference.ndjson'),
    'color-background': (None, 'color_background_cases.json', 'results/color-background-reference.ndjson'),
    'key-dispatch': (None, 'key_dispatch_cases.json', 'key-dispatch-reference.ndjson'),
    'spring': (None, 'spring_cases.json', 'spring-reference.ndjson'),
    'a11y-tree': (None, 'a11y_tree_cases.json', 'a11y-tree-reference.ndjson'),
    'arena': (None, 'arena_cases.json', 'arena-reference.ndjson'),
    'bounds-tree': (None, 'bounds_tree_cases.json', 'bounds-tree-reference.ndjson'),
    'debug-overlay': (None, 'debug_overlay_cases.json', 'debug-overlay-reference.ndjson'),
    'entity-map': (None, 'entity_map_cases.json', 'entity-map-reference.ndjson'),
    'platform-atlas': (None, 'platform_atlas_cases.json', 'platform-atlas-reference.ndjson'),
    'profiler-window': (None, 'profiler_window_cases.json', 'profiler-window-reference.ndjson'),
    'gestures': (None, 'gestures_cases.json', 'gestures-reference.ndjson'),
    'observer-subscriptions': (None, 'observer_subscriptions_cases.json', 'observer-subscriptions-reference.ndjson'),
    'priority-queue': (None, 'priority_queue_cases.json', 'priority-queue-reference.ndjson'),
    'hang-incidents': (None, 'hang_incidents_cases.json', 'hang-incidents-reference.ndjson'),
    'paint-scene': (None, 'paint_scene_cases.json', 'paint-scene-reference.ndjson'),
    'randomized-tree': (None, 'randomized_tree_cases.json', 'randomized-tree-reference.ndjson'),
    'highlight-style': (None, 'highlight_style_cases.json', 'highlight-style-reference.ndjson'),
    'text-system': (None, 'text_system_cases.json', 'text-system-reference.ndjson'),
    'builder-helpers': (None, 'builder_helpers_cases.json', 'builder-helpers-reference.ndjson'),
    'journal-ring': (None, 'journal_ring_cases.json', 'journal-ring-reference.ndjson'),
    'svg-fonts': (None, 'svg_fonts_cases.json', 'svg-fonts-reference.ndjson'),
    'journal-writer': (None, 'journal_writer_cases.json', 'journal-writer-reference.ndjson'),
    'path-winding': (None, 'path_winding_cases.json', 'path-winding-reference.ndjson'),
    'core-identity': (None, 'core_identity_cases.json', 'core-identity-reference.ndjson'),
    'hang-boundaries': (None, 'hang_boundaries_cases.json', 'hang-boundaries-reference.ndjson'),
    'app-harness': (None, 'app_harness_cases.json', 'app-harness-reference.ndjson'),
    'core-lifecycle': (None, 'core_lifecycle_cases.json', 'core-lifecycle-reference.ndjson'),
    'profiler-properties': (None, 'profiler_properties_cases.json', 'profiler-properties-reference.ndjson'),
    'app-state': (None, 'app_state_cases.json', 'app-state-reference.ndjson'),
    'animation': (None, 'animation_cases.json', 'animation-reference.ndjson'),
    'animation-timeline': (None, 'animation_timeline_cases.json', 'animation-timeline-reference.ndjson'),
    'app-events': (None, 'app_events_cases.json', 'app-events-reference.ndjson'),
    'frame-pacing': (None, 'frame_pacing_cases.json', 'frame-pacing-reference.ndjson'),
    'frame-loop': (None, 'frame_loop_cases.json', 'frame-loop-reference.ndjson'),
    'window-state': (None, 'window_state_cases.json', 'window-state-reference.ndjson'),
    'window-events': (None, 'window_events_cases.json', 'window-events-reference.ndjson'),
    'window-touch': (None, 'window_touch_cases.json', 'window-touch-reference.ndjson'),
    'window-underline': (None, 'window_underline_cases.json', 'window-underline-reference.ndjson'),
    'window-atlas': (None, 'window_atlas_cases.json', 'window-atlas-reference.ndjson'),
    'list-query': (None, 'list_query_cases.json', 'list-query-reference.ndjson'),
    'list-scroll': (None, 'list_scroll_cases.json', 'list-scroll-reference.ndjson'),
    'list-remeasure': (None, 'list_remeasure_cases.json', 'list-remeasure-reference.ndjson'),
    'list-insets': (None, 'list_insets_cases.json', 'list-insets-reference.ndjson'),
    'keyboard-activation': (None, 'keyboard_activation_cases.json',
                            'keyboard-activation-reference.ndjson'),
    'div-interaction': (None, 'div_interaction_cases.json',
                        'div-interaction-reference.ndjson'),
    'taffy-cache': (None, 'taffy_cache_cases.json', 'taffy-cache-reference.ndjson'),
    'native-view-state': (None, 'native_view_state_cases.json',
                          'native-view-state-reference.ndjson'),
    'window-focus': (None, 'window_focus_cases.json', 'window-focus-reference.ndjson'),
    'window-paint': (None, 'window_paint_cases.json', 'window-paint-reference.ndjson'),
    'pending-input': (None, 'pending_input_cases.json', 'pending-input-reference.ndjson'),
    'modifier-observation': (None, 'modifier_observation_cases.json',
                             'modifier-observation-reference.ndjson'),
    'threaded-dispatcher': (None, 'threaded_dispatcher_cases.json',
                            'threaded-dispatcher-reference.ndjson'),
    'animation-state': (None, 'animation_state_cases.json',
                        'animation-state-reference.ndjson'),
    'div-gestures': (None, 'div_gestures_cases.json',
                     'div-gestures-reference.ndjson'),
    'anchored-position': (None, 'anchored_position_cases.json',
                          'anchored-position-reference.ndjson'),
    'window-frame': (None, 'window_frame_cases.json',
                     'window-frame-reference.ndjson'),
    'svg-renderer-state': (None, 'svg_renderer_state_cases.json',
                           'svg-renderer-state-reference.ndjson'),
    'svg-animation': (None, 'svg_animation_cases.json',
                      'svg-animation-reference.ndjson'),
    'core-semantics': (None, 'core_semantics_cases.json',
                       'core-semantics-reference.ndjson'),
    'core-async-image': (None, 'core_async_image_cases.json',
                         'core-async-image-reference.ndjson'),
    'input-hot-reload': (None, 'input_hot_reload_cases.json',
                         'input-hot-reload-reference.ndjson'),
    'input-preference': (None, 'input_preference_cases.json',
                         'input-preference-reference.ndjson'),
    'tooltip-state': (None, 'tooltip_state_cases.json', 'tooltip-state-reference.ndjson'),
    'image-fit': (None, 'image_fit_cases.json', 'image-fit-reference.ndjson'),
    'asset-cache': (None, 'asset_cache_cases.json', 'asset-cache-reference.ndjson'),
}
# Symbol-level probes that do not correspond to a discovered upstream test.
SYMBOL_PROBES = {
    'contains': ('symbol:crates/gpui/src/geometry.rs::Bounds::contains',
                 'bounds_contains_cases.json', 'results/bounds-contains-reference.ndjson'),
}


def counts(rows):
    statuses = Counter(rows)
    n = statuses.total()
    executed = sum(statuses[s] for s in EXECUTED)
    return {'applicable': n, **{s: statuses[s] for s in STATES},
            'compatibility': [statuses['PASS'], n], 'execution_coverage': [executed, n],
            'pass_rate': [statuses['PASS'], executed]}


def summarize(inventory, verdicts):
    tests = {c['id']: c for c in inventory['cases'] if c['kind'] == 'test'}
    domains = {k: c['domain'] for k, c in tests.items()}
    if not domains or not set(verdicts) <= set(domains):
        raise ValueError('empty inventory or evidence outside inventory')
    rows = {k: verdicts.get(k, 'NOT_RUN') for k in domains}
    return {'counts': counts(rows.values()), 'domains': {
        d: counts(rows[k] for k in rows if domains[k] == d) for d in sorted(set(domains.values()))},
        'categories': {d: counts(rows[k] for k in rows if (tests[k].get('category') or 'unclassified') == d)
                       for d in sorted({tests[k].get('category') or 'unclassified' for k in rows})},
        'cases': rows}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_replay(path, target, family, revision, upstream_revision, cases, ref, require_oracle=True):
    if not path.is_file():
        raise ValueError(f'{path}: replay report missing')
    r = json.loads(path.read_text())
    if r.get('error'):
        raise ValueError(f'{path}: replay reported {r["error"]}')
    required = dict(target=target, source_revision=upstream_revision,
                    candidate_revision=revision, cases_sha256=sha(cases),
                    reference_sha256=sha(ref))
    if family in REFERENCES and REFERENCES[family][0]:
        required['upstream_test'] = REFERENCES[family][0]
    if any(r.get(k) != v for k, v in required.items()):
        raise ValueError(f'{path}: evidence does not bind to the released corpus')
    if r.get('candidate_dirty') is not False:
        raise ValueError(f'{path}: candidate checkout was dirty when replayed')
    if not isinstance(r.get('toolchain'), str) or not r['toolchain']:
        raise ValueError(f'{path}: replay did not record its toolchain')
    oracle = r.get('oracle')
    if oracle is None and require_oracle:
        raise ValueError(f'{path}: replay lacks full-build oracle provenance')
    if oracle is not None:
        verify_oracle(path, family, oracle, upstream_revision, cases, ref)
    return r


ORACLE_FIELDS = {'kind', 'zed_revision', 'gpui_features', 'toolchain', 'upstream_tests',
                 'upstream_tests_passed', 'upstream_tests_ran', 'upstream_tests_sha256',
                 'provenance_sha256', 'oracle_lock_sha256', 'zed_lock_sha256'}
PROVENANCE_FIELDS = {'kind', 'zed_revision', 'zed_clean', 'gpui_crate', 'gpui_features',
                     'toolchain', 'command', 'upstream_tests', 'upstream_tests_passed',
                     'upstream_tests_ran', 'upstream_tests_failed', 'upstream_tests_sha256',
                     'oracle_lock_sha256', 'zed_lock_sha256', 'cases_sha256', 'reference_sha256'}


ASSERTION_FIELDS = {'kind', 'zed_revision', 'source_path', 'source_sha256', 'toolchain',
                    'upstream_tests', 'upstream_tests_passed', 'upstream_tests_ran',
                    'upstream_tests_sha256', 'provenance_sha256'}
ASSERTION_PROVENANCE_FIELDS = {'kind', 'zed_revision', 'zed_clean', 'source_path',
                               'source_sha256', 'toolchain', 'upstream_tests',
                               'upstream_tests_passed', 'upstream_tests_ran',
                               'upstream_tests_failed', 'upstream_tests_sha256',
                               'cases_sha256', 'reference_sha256', 'limitation'}


def verify_oracle(path, family, oracle, upstream_revision, cases, ref):
    if not isinstance(oracle, dict):
        raise ValueError(f'{path}: invalid oracle record')
    if oracle.get('kind') == 'gpui-test-assertions':
        verify_assertion_oracle(path, family, oracle, upstream_revision, cases, ref)
        return
    if oracle.keys() != ORACLE_FIELDS:
        raise ValueError(f'{path}: invalid full-build oracle record')
    provenance_name = family if family not in ('intersects', 'join', 'contains') else f'bounds-{family}'
    provenance_path = ROOT / 'results/provenance' / f'{provenance_name}.json'
    provenance = json.loads(provenance_path.read_text())
    if provenance.keys() != PROVENANCE_FIELDS:
        raise ValueError(f'{provenance_path}: unexpected provenance schema')
    if sha(provenance_path) != oracle['provenance_sha256']:
        raise ValueError(f'{path}: oracle provenance digest is stale')
    if (provenance['cases_sha256'] != sha(cases)
            or provenance['reference_sha256'] != sha(ref)):
        raise ValueError(f'{path}: oracle provenance does not bind this corpus')
    if provenance['oracle_lock_sha256'] != sha(ROOT / 'adapters/gpui_oracle/Cargo.lock'):
        raise ValueError(f'{path}: oracle lock differs from the committed lock')
    if (provenance['kind'] != 'gpui-crate' or provenance['zed_revision'] != upstream_revision
            or provenance['zed_clean'] is not True or provenance['gpui_crate'] != 'crates/gpui'
            or provenance['gpui_features'] != ['test-support']
            or provenance['upstream_tests_passed'] is not True
            or provenance['upstream_tests_failed'] != 0):
        raise ValueError(f'{path}: invalid full-build oracle provenance')
    for key in ORACLE_FIELDS - {'toolchain', 'provenance_sha256'}:
        if oracle[key] != provenance[key]:
            raise ValueError(f'{path}: oracle {key} disagrees with the committed provenance')
    if oracle['toolchain'] != {k: provenance['toolchain'][k] for k in ('rustc', 'cargo', 'host')}:
        raise ValueError(f'{path}: oracle toolchain disagrees with the committed provenance')
    names = oracle['upstream_tests_ran']
    if (not isinstance(names, list) or not names
            or not all(isinstance(n, str) and n for n in names)):
        raise ValueError(f'{path}: oracle upstream test list is incomplete')
    canonical = '\n'.join(sorted(names)) + f'\n{len(names)} passed; 0 failed'
    if oracle['upstream_tests_sha256'] != hashlib.sha256(canonical.encode()).hexdigest():
        raise ValueError(f'{path}: oracle test-outcome digest is inconsistent')


def verify_rows(family, cases, ref, rows):
    inputs = json.loads(cases.read_text())
    ids = [row['id'] for row in inputs]
    oracle = [json.loads(line) for line in ref.read_text().splitlines()]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError(f'{cases}: empty or ambiguous corpus')
    if any([x['id'] for x in seq] != ids for seq in (oracle, rows)):
        raise ValueError(f'{cases}: incomplete, reordered or extended trace')
    for x, o in zip(rows, oracle):
        if family in ('util-rounding', 'keymap-context', 'keymap-bindings',
                      'platform-window', 'rgba-float', 'line-wrapper',
                      'line-wrap-assertions', 'subscription-set', 'elements-a11y',
                      'line-split', 'line-layout', 'color-background', 'key-dispatch', 'spring', 'a11y-tree', 'arena', 'bounds-tree', 'debug-overlay', 'entity-map', 'platform-atlas', 'profiler-window', 'gestures', 'observer-subscriptions', 'priority-queue', 'hang-incidents', 'paint-scene', 'randomized-tree', 'highlight-style', 'text-system', 'builder-helpers', 'journal-ring', 'svg-fonts', 'journal-writer', 'path-winding', 'core-identity', 'hang-boundaries', 'app-harness', 'core-lifecycle', 'profiler-properties', 'app-state', 'animation', 'animation-timeline', 'app-events', 'frame-pacing', 'frame-loop', 'window-state', 'window-events', 'window-touch', 'window-underline', 'window-atlas', 'list-query', 'list-scroll', 'list-remeasure', 'list-insets', 'keyboard-activation', 'tooltip-state', 'div-interaction', 'taffy-cache', 'native-view-state', 'window-focus', 'window-paint', 'pending-input', 'modifier-observation', 'input-preference', 'threaded-dispatcher', 'animation-state', 'div-gestures', 'anchored-position', 'window-frame', 'svg-renderer-state', 'svg-animation', 'core-semantics', 'core-async-image', 'input-hot-reload', 'image-fit', 'asset-cache'):
            expected = o['value']
        elif family in ('app-entity', 'tab-stop', 'color-hex'):
            expected = {k: v for k, v in o.items() if k != 'id'}
        elif family == 'intersects':
            expected = o['intersects']
        elif family == 'contains':
            expected = o['contains']
        elif family == 'pixels-to-i32':
            expected = o['i32']
        else:
            expected = {k: o[k] for k in ('join', 'union')}
        if x.get('expected') != expected:
            raise ValueError(f'{cases}: expected observation drifted from recording')
        if type(x.get('match')) is not bool:
            raise ValueError(f'{cases}: comparison result is not a boolean')
    return ids


def verify_assertion_oracle(path, family, oracle, upstream_revision, cases, ref):
    if oracle.keys() != ASSERTION_FIELDS:
        raise ValueError(f'{path}: invalid assertion oracle record')
    provenance_path = ROOT / 'results/provenance' / f'{family}.json'
    provenance = json.loads(provenance_path.read_text())
    if provenance.keys() != ASSERTION_PROVENANCE_FIELDS:
        raise ValueError(f'{provenance_path}: unexpected assertion provenance schema')
    if sha(provenance_path) != oracle['provenance_sha256']:
        raise ValueError(f'{path}: assertion provenance digest is stale')
    if (provenance['cases_sha256'] != sha(cases)
            or provenance['reference_sha256'] != sha(ref)):
        raise ValueError(f'{path}: assertion provenance does not bind this corpus')
    if (provenance['kind'] != 'gpui-test-assertions'
            or provenance['zed_revision'] != upstream_revision
            or provenance['zed_clean'] is not True
            or provenance['upstream_tests_passed'] is not True
            or provenance['upstream_tests_failed'] != 0):
        raise ValueError(f'{path}: invalid assertion provenance')
    for key in ASSERTION_FIELDS - {'provenance_sha256', 'toolchain'}:
        if oracle[key] != provenance[key]:
            raise ValueError(f'{path}: assertion oracle {key} disagrees with provenance')
    if oracle['toolchain'] != {k: provenance['toolchain'][k]
                               for k in ('rustc', 'cargo', 'host')}:
        raise ValueError(f'{path}: assertion toolchain disagrees with provenance')
    names = oracle['upstream_tests_ran']
    canonical = '\n'.join(sorted(names)) + f'\n{len(names)} passed; 0 failed'
    if oracle['upstream_tests_sha256'] != hashlib.sha256(canonical.encode()).hexdigest():
        raise ValueError(f'{path}: assertion test-outcome digest is inconsistent')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--reports', required=True, type=Path,
                   help='directory holding TARGET-FAMILY.json replay reports')
    p.add_argument('--candidate-revision', required=True)
    p.add_argument('--output', required=True, type=Path)
    args = p.parse_args()
    inv = json.loads((ROOT / 'frontier/upstream.json').read_text())
    report = {'upstream': inv['upstream'], 'candidate_revision': args.candidate_revision,
              'inventory_sha256': sha(ROOT / 'frontier/upstream.json'),
              'discovered': inv['counts'], 'targets': {}, 'corpus': {},
              'supplemental': {}}
    toolchains, oracles = set(), {}
    evidence_kind = {}
    # A snapshot states its own scope by the reports it retains.  A missing
    # family is unexecuted, not silently dropped: it still appears as
    # NOT_RUN in the denominator.
    legacy = 'legacy-source-slice' in args.reports.parts
    families = [f for f in (*REFERENCES, *SYMBOL_PROBES)
                if any((args.reports / f'{t}-{f}.json').is_file() for t in TARGETS)]
    if not families:
        raise ValueError(f'{args.reports}: no replay reports')
    for target in TARGETS:
        verdicts, evidence = {}, {}
        for family in families:
            source = REFERENCES.get(family) or SYMBOL_PROBES[family]
            declaration, cases_name, reference_name = source
            cases = ROOT / cases_name
            ref = ROOT / reference_name
            r = load_replay(args.reports / f'{target}-{family}.json', target, family,
                            args.candidate_revision, inv['upstream']['revision'], cases, ref,
                            require_oracle=not legacy)
            toolchains.add(r['toolchain'])
            oracle = r.get('oracle')
            if oracle is not None:
                key = (oracle['kind'], oracle['zed_revision'],
                       oracle['toolchain'].get('rustc'), oracle['toolchain'].get('cargo'),
                       oracle['toolchain'].get('host'))
                oracles[family] = key
            ids = verify_rows(family, cases, ref, r['results'])
            passed = all(x['match'] is True and x['actual'] == x['expected']
                         for x in r['results'])
            snapshot = dict(probes=len(ids), inputs=sha(cases), reference=sha(ref),
                            replay=sha(args.reports / f'{target}-{family}.json'),
                            evidence=r.get('oracle', {}).get('kind', 'none'))
            if family in REFERENCES and REFERENCES[family][0] is None:
                case_rows = json.loads(cases.read_text())
                by_id = {row['id']: row for row in r['results']}
                kind = ('probe' if snapshot['evidence'] == 'gpui-crate'
                        else 'test-assertions')
                for case in case_rows:
                    decl = case['upstream_test']
                    row = by_id[case['id']]
                    ok = row['match'] is True and row['actual'] == row['expected']
                    verdicts[decl] = 'PASS' if ok else 'MISMATCH'
                    evidence_kind[decl] = kind
                    report['corpus'][decl] = {**snapshot, 'probes': 1}
            elif family in REFERENCES:
                verdicts[declaration] = 'PASS' if passed else 'MISMATCH'
                evidence_kind[declaration] = 'probe'
                report['corpus'][declaration] = snapshot
            else:
                report['supplemental'][declaration] = {
                    **snapshot, 'status': 'PASS' if passed else 'MISMATCH'}
            evidence[family] = sha(args.reports / f'{target}-{family}.json')
        summary = summarize(inv, verdicts)
        kinds = {}
        for declaration, status in verdicts.items():
            if status == 'PASS':
                kinds[evidence_kind.get(declaration, 'probe')] = (
                    kinds.get(evidence_kind.get(declaration, 'probe'), 0) + 1)
        summary['evidence'] = kinds
        report['targets'][target] = {**summary, 'replay_sha256': evidence}
    if len(toolchains) != 1:
        raise ValueError('replays disagree on the candidate toolchain')
    report['toolchain'] = toolchains.pop()
    if oracles:
        if set(oracles) != set(families):
            raise ValueError('replays do not cover every family with an oracle record')
        revisions = {v[1] for v in oracles.values()}
        if len(revisions) != 1:
            raise ValueError('replays disagree on the reference revision')
        toolchains = sorted({(v[2], v[3], v[4]) for v in oracles.values()})
        report['reference'] = {
            'kinds': sorted({v[0] for v in oracles.values()}),
            'zed_revision': next(iter(revisions)),
            'hosts': sorted({host for (_, _, host) in toolchains}),
            'toolchains': [{'rustc': rustc, 'cargo': cargo, 'host': host}
                           for (rustc, cargo, host) in toolchains],
            'families': sorted(oracles),
        }
    else:
        report['reference'] = {'kinds': ['legacy-source-slice']}
    report['denominator_policy'] = {
        'applicable': 'discovered Rust test declarations in the pinned crates/gpui tree',
        'executed': list(EXECUTED),
        'unexecuted': ['UNSUPPORTED', 'NOT_RUN', 'SKIP'],
        'notes': 'symbol-level probes are reported separately and excluded from compatibility',
    }
    check_progression(report)
    render(args.output, report)
    append_progression(report)


def render(output, report):
    output.mkdir(parents=True, exist_ok=True)
    (output / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    counts_ = report['targets'][TARGETS[0]]['counts']
    lines = [
        '# Portable upstream test frontier', '',
        f"Upstream `{report['upstream']['repository']}@{report['upstream']['revision']}`.",
        f"Candidate `{report['candidate_revision']}` with `{report['toolchain']}`.",
        (f"Reference `{', '.join(report['reference']['kinds'])}` at "
         f"`{report['reference'].get('zed_revision', 'unknown')}` on "
         f"`{', '.join(report['reference'].get('hosts', []))}` with "
         f"`{', '.join(sorted({toolchain['rustc'] for toolchain in report['reference'].get('toolchains', [])}))}`."
         if report['reference']['kinds'] != ['legacy-source-slice']
         else 'Reference: legacy source-slice evidence (predates the full-build oracle).'),
        f"Discovered {report['discovered']['test']} Rust tests and "
        f"{report['discovered']['example']} examples.", '',
        'A PASS means every recorded observation for that declaration agreed with '
        'the reference. Evidence is either a raw probe against the pinned crate or '
        'an order assertion translated from an upstream test that was executed. '
        'It does not mean the upstream test body ran against MoonBit, and it is '
        'not whole-framework compatibility.', '',
        'Denominator: discovered Rust test declarations, not replayable probes. '
        'UNSUPPORTED, SKIP and NOT_RUN stay in the denominator and never count '
        'as passes. executed = ' + ', '.join(EXECUTED) + '.', '',
        '| Target | PASS | MISMATCH | NOT_RUN | Compatibility | Execution coverage |',
        '|---|---:|---:|---:|---:|---:|',
    ]
    for target in TARGETS:
        c = report['targets'][target]['counts']
        lines.append(f"| {target} | {c['PASS']} | {c['MISMATCH']} | {c['NOT_RUN']} | "
                     f"{c['PASS']}/{c['applicable']} | "
                     f"{c['execution_coverage'][0]}/{c['execution_coverage'][1]} |")
    lines += ['', '## By domain', '', '| Target | Domain | Applicable | PASS |', '|---|---|---:|---:|']
    for target in TARGETS:
        for domain, c in report['targets'][target]['domains'].items():
            lines.append(f"| {target} | {domain} | {c['applicable']} | {c['PASS']} |")
    lines += ['', '## By requested category', '', '| Category | Applicable | PASS |', '|---|---:|---:|']
    for category, c in report['targets'][TARGETS[0]]['categories'].items():
        lines.append(f"| {category} | {c['applicable']} | {c['PASS']} |")
    lines += ['', '## Corpus', '',
              '| Upstream declaration | Evidence | Probes | Inputs | Reference |',
              '|---|---|---:|---|---|']
    for declaration, row in report['corpus'].items():
        lines.append(f"| `{declaration}` | {row.get('evidence', 'probe')} | {row['probes']} | "
                     f"`{row['inputs'][:12]}` | `{row['reference'][:12]}` |")
    compatibility_probes = sum(r['probes'] for r in report['corpus'].values())
    supplemental_probes = sum(r['probes'] for r in report['supplemental'].values())
    lines += ['', 'Evidence: ' + ', '.join(
        f"{kind} {count}" for kind, count in sorted(
            report['targets'][TARGETS[0]]['evidence'].items())),
              f"Compatibility-family probes per target: {compatibility_probes}. "
              f"Supplemental symbol probes: {supplemental_probes} (excluded from compatibility).",
              'The full inventory has 637 test declarations and 47 examples; this table is the executed subset.', '']
    lines += ['', '## Supplemental symbol probes (excluded from compatibility)', '',
              '| Probe | Status | Probes per target |', '|---|---|---:|']
    for probe, row in report['supplemental'].items():
        lines.append(f"| {probe} | {row['status']} | {row['probes']} |")
    lines += ['', f"Corpus manifest: `frontier/upstream.json` "
              f"(`{report['inventory_sha256']}`).", '']
    (output / 'report.md').write_text('\n'.join(lines))


def ledger_entry(report):
    return {'candidate_revision': report['candidate_revision'],
            'upstream': report['upstream'], 'toolchain': report['toolchain'],
            'reference': report.get('reference', {}),
            'targets': {t: report['targets'][t]['counts'] for t in TARGETS}}


def existing_rows():
    ledger = ROOT / 'frontier/history/progression.jsonl'
    return [json.loads(line) for line in ledger.read_text().splitlines()] if ledger.is_file() else []


def check_progression(report):
    """A retained revision may never report different results on replay."""
    entry = ledger_entry(report)
    for row in existing_rows():
        if row['candidate_revision'] == entry['candidate_revision'] and row != entry:
            raise ValueError('candidate revision already has different recorded results')


def append_progression(report):
    """Keep an append-only, revision-keyed history; never rewrite an entry."""
    ledger = ROOT / 'frontier/history/progression.jsonl'
    entry = ledger_entry(report)
    existing = existing_rows()
    if any(row['candidate_revision'] == entry['candidate_revision'] for row in existing):
        return
    ledger.parent.mkdir(parents=True, exist_ok=True)
    with ledger.open('a') as stream:
        stream.write(json.dumps(entry, sort_keys=True) + '\n')


if __name__ == '__main__':
    main()
