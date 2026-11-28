"""Protect the independent site layer and its frozen-source composition."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_site_navigation_prototype as site


class SiteNavigationTests(unittest.TestCase):
    def test_both_editions_recover_their_entire_input_after_overlay_removal(self):
        for edition in ('primary', 'young-explorers'):
            with self.subTest(edition=edition):
                source = (ROOT / 'docs' / edition / 'index.html').read_text()
                candidate, report = site.transform_edition(source, edition)
                self.assertTrue(report['original_input_bytes_recovered'])
                self.assertEqual(report['original_script_containers'], 4)
                for fragment in (site.extension(), site.selection_bridge(), site.edition_style(), site.navigation(edition)):
                    with self.assertRaises(site.layout.ContractError):
                        site.verify_edition(source, candidate.replace(fragment, '', 1), edition)
                with self.assertRaises(site.layout.ContractError):
                    site.verify_edition(source, candidate.replace('function drawMap(){', 'function changedMap(){', 1), edition)

    def test_upstream_bridge_drift_and_reapplication_are_rejected(self):
        source = (ROOT / 'docs/primary/index.html').read_text()
        for original, changed in [('const profiles=', 'const changedProfiles='), ('\n})();\n', '\n}) ();\n')]:
            with self.subTest(original=original), self.assertRaises(site.layout.ContractError):
                site.transform_edition(source.replace(original, changed), 'primary')
        candidate, _ = site.transform_edition(source, 'primary')
        with self.assertRaises(site.layout.ContractError):
            site.transform_edition(candidate, 'primary')

    def test_landing_retains_edition_destinations_guidance_and_security_metadata(self):
        source = (ROOT / 'docs/index.html').read_text()
        result = site.transform_landing(source)
        before, after = site.layout.Document(source), site.layout.Document(result)
        for tag in ('aside', 'meta', 'link', 'footer'):
            self.assertEqual(before.blocks(tag), after.blocks(tag))
        self.assertEqual(before.blocks('a'), after.blocks('a'))
        self.assertEqual(after.blocks('script'), [])
        for changed in [source.replace('./primary/', '/primary/'), source.replace('Every name has a story.', 'New upstream heading')]:
            with self.assertRaises(site.layout.ContractError):
                site.transform_landing(changed)

    def test_composition_records_four_changed_assets_and_preserves_content_pin(self):
        ref = subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', 'HEAD']).decode().strip()
        pin = (site.layout.PROTOTYPE / 'checkpoint.json').read_bytes()
        for retained in (False, True):
            with self.subTest(retained=retained), tempfile.TemporaryDirectory() as folder:
                report = site.build(ref, Path(folder), retained_map=retained)
                self.assertEqual(report['changed_assets'], site.CHANGED)
                self.assertFalse(report['publication_cleared'])
                self.assertEqual(report['retained_map'], retained)
                self.assertTrue(all(x['original_input_bytes_recovered'] for x in report['editions'].values()))
                self.assertEqual(site.validate_destination(Path(folder)), Path(folder).resolve())
                self.assertEqual({p.relative_to(folder).as_posix() for p in Path(folder).rglob('*') if p.is_file()},
                                 set(site.layout.ASSETS) | {site.MARKER})
                self.assertEqual((site.layout.PROTOTYPE / 'checkpoint.json').read_bytes(), pin)

    def test_preview_ownership_and_source_checkout_are_protected(self):
        with self.assertRaises(site.layout.ContractError):
            site.validate_destination(ROOT / 'docs')
        with tempfile.TemporaryDirectory() as folder:
            destination = Path(folder)
            (destination / site.layout.MARKER).write_text('{"generator":"primary-layout-prototype-v1"}')
            with self.assertRaises(site.layout.ContractError):
                site.validate_destination(destination)
            (destination / site.MARKER).write_text('{"generator":"wrong-owner"}')
            with self.assertRaises(site.layout.ContractError):
                site.validate_destination(destination)
        with tempfile.TemporaryDirectory() as folder:
            destination = Path(folder) / 'linked'
            destination.symlink_to(ROOT, target_is_directory=True)
            with self.assertRaises(site.layout.ContractError):
                site.validate_destination(destination)


if __name__ == '__main__':
    unittest.main()
