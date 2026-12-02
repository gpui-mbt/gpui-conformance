"""Execute a source slice of pinned GPUI `Pixels`; does not build the GPUI crate.

The slice is the unchanged `Pixels` struct, its `to_i32` conversion, the `px`
constructor and the original `test_pixels_to_i32` body read from the pinned Git
object.  The binary first runs the upstream regression, then replays the case
tokens through the same method.
"""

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
TOKENS = {'12.9', '-12.9', 'f32::MAX', 'f32::MIN', 'INFINITY', 'NEG_INFINITY', 'NAN'}


def program(zed):
    blob = subprocess.check_output(['git', '-C', zed, 'show', f'{PIN}:{SOURCE}'])
    if hashlib.sha256(blob).hexdigest() != SHA256:
        raise ValueError('unexpected geometry.rs digest')
    lines = blob.decode().splitlines(keepends=True)

    def span(start, end):
        return ''.join(lines[start - 1:end])

    return ''.join([
        '#[repr(transparent)]\n',
        span(2768, 2768),
        span(2872, 2889), '}\n',
        span(3849, 3851),
        span(4088, 4101),
        '''
fn token(value: &str) -> f32 {
    match value {
        "f32::MAX" => f32::MAX,
        "f32::MIN" => f32::MIN,
        "INFINITY" => f32::INFINITY,
        "NEG_INFINITY" => f32::NEG_INFINITY,
        "NAN" => f32::NAN,
        other => other.parse().unwrap(),
    }
}
fn main() {
    for line in std::io::stdin().lines() {
        let line = line.unwrap();
        let (json_id, value) = line.split_once('\\t').unwrap();
        println!(r#"{{"id":{},"i32":{}}}"#, json_id, px(token(value)).to_i32());
    }
}
''',
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upstream-source', required=True, type=Path)
    parser.add_argument('--cases', required=True, type=Path)
    args = parser.parse_args()
    rows = []
    seen = set()
    for case in json.loads(args.cases.read_text()):
        key, token = case.get('id'), case.get('token')
        if not isinstance(key, str) or not key or key in seen:
            raise ValueError(f'invalid or duplicate case id {key!r}')
        if token not in TOKENS or key != token:
            raise ValueError(f'invalid token for {key!r}')
        seen.add(key)
        rows.append(json.dumps(key) + '\t' + token + '\n')
    if not rows:
        raise ValueError('empty case list')
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / 'pixels.rs'
        source.write_text(program(args.upstream_source))
        binary = Path(tmp) / 'probe'
        subprocess.run(['rustc', '--edition=2024', '--test', source, '-o', binary], check=True)
        subprocess.run([binary, '--exact', 'test_pixels_to_i32'], stdout=sys.stderr, check=True)
        subprocess.run(['rustc', '--edition=2024', source, '-o', binary], check=True)
        subprocess.run([binary], input=''.join(rows), text=True, check=True)


if __name__ == '__main__':
    main()
