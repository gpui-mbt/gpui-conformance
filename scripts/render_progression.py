"""Render the append-only progression ledger as a standalone document."""
import json
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / 'frontier/history/progression.jsonl'
OUTPUT = ROOT / 'frontier/PROGRESSION.md'
TARGETS = ('native', 'js', 'wasm', 'wasm-gc')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=OUTPUT)
    args = parser.parse_args()
    rows = [json.loads(line) for line in LEDGER.read_text().splitlines()]
    lines = ['# Progression', '',
             'Generated from `frontier/history/progression.jsonl`. A row may not be rewritten. '
             'Legacy rows predate the full-build oracle.', '',
             '| Candidate | Upstream | Rust | ' + ' | '.join(TARGETS) + ' |',
             '|---|---|---|' + '---:|' * len(TARGETS)]
    for row in rows:
        reference = row.get('reference', {})
        rustc = reference.get('rustc', 'unrecorded')
        cells = []
        for target in TARGETS:
            c = row['targets'][target]
            cells.append(f"{c['compatibility'][0]}/{c['compatibility'][1]}")
        lines.append(f"| `{row['candidate_revision'][:12]}` | "
                     f"`{row['upstream']['revision'][:12]}` | {rustc} | " + ' | '.join(cells) + ' |')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text('\n'.join(lines) + '\n')
    print(f"rendered {len(rows)} rows")


if __name__ == '__main__':
    main()
