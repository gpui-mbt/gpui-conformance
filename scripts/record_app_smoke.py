"""Record the GPUI app-runtime smoke probe from the pinned full checkout."""

import argparse
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import record_gpui_oracle as oracle

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = 'entities=1 notifications=1 observed=1\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--zed', required=True, type=Path)
    parser.add_argument('--work', type=Path, default=ROOT / '_build/gpui-oracle')
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    zed = args.zed.resolve()
    oracle.validate_pin(zed)
    oracle.materialize(args.work, zed)
    oracle.build(args.work)
    result = subprocess.run(
        ['cargo', 'run', '--quiet', '--manifest-path', str(args.work / 'Cargo.toml'),
         '--bin', 'app_smoke'],
        check=True, capture_output=True, text=True, env=oracle.cargo_env())
    if result.stdout != EXPECTED:
        raise ValueError(f'unexpected app smoke output: {result.stdout!r}')
    provenance = {
        'kind': 'gpui-crate-app-smoke',
        'zed_revision': oracle.git(zed, 'rev-parse', 'HEAD'),
        'zed_clean': True,
        'gpui_features': ['test-support'],
        'toolchain': oracle.toolchain(),
        'command': 'cargo run --bin app_smoke',
        'output': result.stdout.strip(),
        'oracle_lock_sha256': oracle.sha(args.work / 'Cargo.lock'),
        'zed_lock_sha256': oracle.sha(zed / 'Cargo.lock'),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(provenance, indent=2) + '\n')
    print(provenance['output'])


if __name__ == '__main__':
    main()
