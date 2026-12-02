"""Execute a source slice of GPUI geometry; does not build the GPUI crate."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

PIN = '990565e563c9973425dac6dd72606b0d2dd9e21f'
SOURCE = 'crates/gpui/src/geometry.rs'
SHA256 = '247ef5ac27b41ddc340719fd33ca6335004739d0dae7a94f835e096d9542d880'


def program(zed):
    blob = subprocess.check_output(['git', '-C', zed, 'show', f'{PIN}:{SOURCE}'])
    if hashlib.sha256(blob).hexdigest() != SHA256:
        raise ValueError('unexpected geometry.rs digest')
    lines = blob.decode().splitlines(keepends=True)

    def span(start, end):
        return ''.join(lines[start - 1:end])

    # Omit external derives, docs and unused methods. Preserve generic bounds
    # and method bodies, and execute the original upstream regression as well.
    return ''.join([
        'use std::{fmt::Debug, ops::{Add, Sub}};\n',
        *('#[derive(Clone, Debug, Default, PartialEq)]\n' + span(*s)
          for s in [(86, 91), (397, 402), (724, 729)]),
        span(278, 281), span(297, 310), span(327, 340), '}\n',
        span(791, 794), span(822, 833),
        span(929, 932), span(966, 975),
        span(1108, 1110), span(1186, 1190), span(1213, 1222),
        span(1319, 1322), span(1400, 1405), '}\n',
        span(1467, 1470), span(1500, 1505), '}\n',
        span(1649, 1659), span(4103, 4166),
        '''
fn rect(v: &[f64]) -> Bounds<f64> {
    Bounds { origin: Point { x: v[0], y: v[1] }, size: Size { width: v[2], height: v[3] } }
}
fn main() {
    let family = std::env::args().nth(1).unwrap();
    for line in std::io::stdin().lines() {
        let line = line.unwrap();
        let (json_id, values) = line.split_once('\\t').unwrap();
        let coords: Vec<f64> = values.split_ascii_whitespace().map(|s| s.parse().unwrap()).collect();
        let a = rect(&coords[..4]);
        if family == "contains" {
            let point = Point { x: coords[4], y: coords[5] };
            println!(r#"{{"id":{},"contains":{}}}"#, json_id, a.contains(&point));
            continue;
        }
        let b = rect(&coords[4..]);
        if family == "join" {
            let xywh = |r: Bounds<f64>| [r.origin.x, r.origin.y, r.size.width, r.size.height];
            println!(r#"{{"id":{},"join":{:?},"union":{:?}}}"#, json_id, xywh(a.join(&b)), xywh(a.union(&b)));
        } else {
            println!(r#"{{"id":{},"intersects":{}}}"#, json_id, a.intersects(&b));
        }
    }
}
''',
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upstream-source', required=True, type=Path)
    parser.add_argument('--cases', required=True, type=Path)
    parser.add_argument('--family', choices=['intersects', 'join', 'contains'], default='intersects')
    args = parser.parse_args()
    rows = []
    seen = set()
    for case in json.loads(args.cases.read_text()):
        key = case['id']
        if not isinstance(key, str) or not key or key in seen:
            raise ValueError(f'invalid or duplicate case id {key!r}')
        seen.add(key)
        second, length = ('point', 2) if args.family == 'contains' else ('b', 4)
        for values, size in [(case['a'], 4), (case[second], length)]:
            if (not isinstance(values, list) or len(values) != size or
                    not all(type(x) in (int, float) and math.isfinite(x) for x in values)):
                raise ValueError(f'invalid coordinates for {key!r}')
        rows.append(json.dumps(key) + '\t' + ' '.join(map(str, case['a'] + case[second])) + '\n')
    if not rows:
        raise ValueError('empty case list')
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / 'bounds.rs'
        source.write_text(program(args.upstream_source))
        binary = Path(tmp) / 'probe'
        subprocess.run(['rustc', '--edition=2024', '--test', source, '-o', binary], check=True)
        subprocess.run([binary], stdout=sys.stderr, check=True)
        subprocess.run(['rustc', '--edition=2024', source, '-o', binary], check=True)
        subprocess.run([binary, args.family], input=''.join(rows), text=True, check=True)


if __name__ == '__main__':
    main()
