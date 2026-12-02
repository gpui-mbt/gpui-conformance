import json
from pathlib import Path
import sys
import subprocess
import tempfile
import unittest
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_upstream_frontier as frontier


class FrontierInventory(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(frontier.OUTPUT.read_bytes())
        self.rows = self.data['cases']

    def test_identity_and_unexecuted_state(self):
        self.assertEqual(self.data['upstream']['revision'], frontier.PIN)
        self.assertEqual(self.data['counts'], Counter(r['kind'] for r in self.rows))
        ids = [r['id'] for r in self.rows]
        self.assertEqual(ids, sorted(set(ids)))
        for row in self.rows:
            self.assertRegex(row['blob'], r'^[0-9a-f]{40}$')
            self.assertEqual(row['status'], 'NOT_RUN')
            self.assertEqual(row['kind'] == 'example', row['exclusion'] is not None)

    def test_discovery_boundaries(self):
        index = {r['id']: r for r in self.rows}
        geometry = index['test:crates/gpui/src/geometry.rs::test_bounds_intersects']
        self.assertEqual((geometry['portability'], geometry['domain']), ('portable', 'geometry'))
        self.assertTrue(any(r.get('attribute') == 'proptest!::test' for r in self.rows))
        self.assertTrue(any(r['path'].startswith('crates/gpui/tests/') for r in self.rows))
        self.assertEqual(index['example:hello_world']['historical_catalog_id'], 'hello_world')
        self.assertTrue(any('/view_example/' in r['path'] and r['kind'] == 'example' for r in self.rows))

    def test_generator_reads_committed_declarations_not_worktree(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                subprocess.run(['git', '-C', repo, *args], check=True, capture_output=True)

            git('init', '-q')
            crate = repo / 'crates/gpui'
            (crate / 'src').mkdir(parents=True)
            (crate / 'examples').mkdir()
            (crate / 'Cargo.toml').write_text('[package]\nname="gpui"\nversion="0.0.0"\n')
            (crate / 'examples/auto.rs').write_text('fn main() {}')
            rust = crate / 'src/lib.rs'
            rust.write_text('''// #[test] fn comment() {}
const TEXT: &str = "#[test] fn quoted() {}";
#[cfg(not(unix))] mod windows { #[gpui::test] async fn actual() {} }
proptest! { #[test] fn prop(x in 1..2) {} }
''')
            git('add', 'crates')
            git('-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
                '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgSign=false', 'commit', '-qm', 'fixture')
            rust.write_text('#[test] fn unrelated_edit() {}')
            generated = frontier.build(repo, 'HEAD')
            self.assertEqual([r['name'] for r in generated['cases']], ['auto', 'actual', 'prop'])
