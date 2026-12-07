"""Reader edits must not weaken the frozen corpus or accept unlisted changes."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_production as production
import production_reader_copy as reader
from check_project import CheckError, Page
from project_public_copy import unpack
from prototype_source import source_html


class ProductionReaderCopyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        title_spec = json.loads((ROOT / 'project/production-copy-corrections.json').read_text())
        cls.spec = json.loads((ROOT / 'project/production-reader-corrections.json').read_text())
        html, _ = production.transform(source_html('primary'), 'primary', title_spec)
        page = Page()
        page.feed(html)
        cls.before = unpack(json.loads(next(s['text'] for s in page.scripts
                                            if s['attrs'].get('id') == 'atlas-pilot-data')))

    def test_round_trip_recovers_every_original_field_without_mutating_input(self):
        original = copy.deepcopy(self.before)
        after = reader.apply(self.before, 'primary', self.spec)
        self.assertEqual(self.before, original)
        self.assertEqual(reader.apply(after, 'primary', self.spec, reverse=True), original)
        self.assertEqual(after['views']['0104']['profile']['referent'], after['editorial']['0104']['preview'])

    def test_changed_historical_context_is_rejected(self):
        before = copy.deepcopy(self.before)
        before['views']['0104']['events'][0]['actor'] = 'Unapproved synthetic actor'
        with self.assertRaisesRegex(CheckError, 'Stale reader correction input'):
            reader.apply(before, 'primary', self.spec)

    def test_unreviewed_replacement_is_rejected(self):
        spec = copy.deepcopy(self.spec)
        spec['changes'][0]['replacement'] += ' Unreviewed wording.'
        with self.assertRaisesRegex(CheckError, 'Unlisted reader correction change'):
            reader.apply(self.before, 'primary', spec)

    def test_missing_approved_field_is_rejected(self):
        spec = copy.deepcopy(self.spec)
        spec['changes'].pop(0)
        with self.assertRaisesRegex(CheckError, 'Unlisted reader correction change'):
            reader.apply(self.before, 'primary', spec)

    def test_duplicate_approval_is_rejected(self):
        spec = copy.deepcopy(self.spec)
        spec['changes'].append(copy.deepcopy(spec['changes'][0]))
        with self.assertRaisesRegex(CheckError, 'Duplicate reader correction'):
            reader.apply(self.before, 'primary', spec)

    def test_source_and_date_fields_remain_protected(self):
        for path in (['views', '1530', 'sources', 'S1', 'title'],
                     ['editorial', '1530', 'journey', 4, 'date'],
                     ['editorial', '1530', 'expected_data'],
                     ['editorial', '1530', 'sidebar', 'expected_data'],
                     ['editorial', '1530', 'sidebar', 'fields', 'meaning', 'source_ids'],
                     ['editorial', '1530', 'sidebar', 'fields', 'unreviewed_slot', 'text']):
            with self.subTest(path=path):
                spec = copy.deepcopy(self.spec)
                spec['changes'][0]['path'] = path
                with self.assertRaisesRegex(CheckError, 'Protected reader correction field'):
                    reader.apply(self.before, 'primary', spec)

    def test_unlisted_output_cannot_be_hidden_by_recovering_approved_edits(self):
        after = reader.apply(self.before, 'primary', self.spec)
        after['editorial']['0104']['paragraphs'][1] += ' Unapproved story edit.'
        with self.assertRaisesRegex(CheckError, 'Stale reader correction input'):
            reader.apply(after, 'primary', self.spec, reverse=True)

    def test_changed_manifest_cannot_load_under_approved_identity(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'project').mkdir()
            spec = copy.deepcopy(self.spec)
            spec['changes'][0]['replacement'] += ' Unreviewed wording.'
            (root / 'project/production-reader-corrections.json').write_text(json.dumps(spec))
            manifest = json.loads((ROOT / 'project/production-build.json').read_text())
            with self.assertRaisesRegex(CheckError, 'Reader correction manifest identity changed'):
                reader.load(root, manifest)


if __name__ == '__main__':
    unittest.main()
