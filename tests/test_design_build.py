"""A rebased asset hash must not hide drift from the pinned design build."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import check_design_build as build


class ProductionBuildTests(unittest.TestCase):
    def test_rebased_asset_identity_cannot_hide_uncomposed_ui_changes(self):
        manifest = json.loads((ROOT / 'project/production-build.json').read_text())
        with tempfile.TemporaryDirectory() as folder:
            fixture = Path(folder)
            (fixture / 'project').mkdir()
            (fixture / 'project/production-build.json').write_text(json.dumps(manifest))
            build.site.build(manifest['editorial_source_commit'], fixture / 'docs', retained_map=True, young_layout=True)
            with patch.object(build, 'ROOT', fixture):
                self.assertEqual(build.check()['reproduced_assets'], 7)
                asset = fixture / 'docs/young-explorers/index.html'
                asset.write_bytes(asset.read_bytes() + b'\n<!-- unreviewed UI change -->\n')
                (fixture / 'project/asset-baseline.json').write_text(json.dumps({'assets': [{
                    'path': 'young-explorers/index.html', 'bytes': asset.stat().st_size,
                    'sha256': build.site.layout.digest(asset.read_bytes())}]}))
                with self.assertRaisesRegex(build.site.layout.ContractError, 'not the pinned design build'):
                    build.check()

    def test_moving_source_ref_cannot_reproduce_a_release(self):
        with tempfile.TemporaryDirectory() as folder:
            fixture = Path(folder)
            (fixture / 'project').mkdir()
            (fixture / 'project/production-build.json').write_text(json.dumps({'editorial_source_commit': 'main'}))
            with patch.object(build, 'ROOT', fixture), self.assertRaisesRegex(build.site.layout.ContractError, 'immutable'):
                build.check()


if __name__ == '__main__':
    unittest.main()
