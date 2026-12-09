import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from chimera.inventory import inventory


class InventoryTests(unittest.TestCase):
    def test_inventory_and_hash_are_not_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'Assets').mkdir()
            (root / 'Assets' / 'Пример.cs').write_bytes(b'class C {}')
            (root / 'Assets' / 'Scene.unity').write_text('scene')
            (root / 'global-metadata.dat').write_bytes(b'metadata')
            (root / 'unknown.xyz').write_bytes(b'?')
            result = inventory(root, True)
            self.assertEqual(result['arc_import'], 'not_started')
            self.assertEqual(result['counts_by_kind'], {'csharp_source': 1, 'il2cpp_metadata': 1,
                             'other': 1, 'unity_project_asset': 1})
            source = next(e for e in result['entries'] if e['path'].endswith('.cs'))
            self.assertEqual(source['sha256'], hashlib.sha256(b'class C {}').hexdigest())
            self.assertEqual(source['status'], 'inventoried')

    def test_cli_json_and_invalid_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'Пример.cs').write_bytes(b'class C {}')
            ok = subprocess.run([sys.executable, '-m', 'chimera', 'inventory', tmp],
                                capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(ok.returncode, 0, ok.stderr)
            report = json.loads(ok.stdout)
            self.assertEqual(report['schema'], 'chimera.inventory.v1')
            self.assertEqual(report['entries'][0]['path'], 'Пример.cs')
            bad = subprocess.run([sys.executable, '-m', 'chimera', 'inventory', str(Path(tmp) / 'missing')],
                                 capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(bad.returncode, 2)


if __name__ == '__main__':
    unittest.main()
