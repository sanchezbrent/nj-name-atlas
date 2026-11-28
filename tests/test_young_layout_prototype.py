"""Young's shared layout must preserve its distinct learning and guarded runtime."""
from pathlib import Path
import sys
import unittest
from prototype_source import source_html, source_ref

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_layout_prototype as layout


class YoungLayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = source_html('young-explorers')
        cls.candidate, cls.report = layout.transform_young(cls.source)

    def test_original_data_runtime_csp_and_all_learning_surfaces_survive(self):
        self.assertTrue(self.report['original_script_bytes_preserved'])
        self.assertTrue(self.report['metadata_and_csp_identical'])
        self.assertTrue(self.report['original_styles_identical'])
        before, after = layout.Document(self.source), layout.Document(self.candidate)
        for id in ('young-learning', 'young-full-record', 'young-notebook'):
            self.assertEqual(before.raw(before.one(id=id)), after.raw(after.one(id=id)))
        for cls in ('young-starters', 'young-teachers'):
            self.assertEqual(before.raw(before.one(cls=cls)), after.raw(after.one(cls=cls)))

    def test_notebook_learning_or_runtime_tampering_is_rejected(self):
        for original, changed in [('maxlength="1800"', 'maxlength="1700"'),
                                  ('Tell the story in your own words', 'A substituted activity'),
                                  ('function setReadingView(', 'function alteredReadingView(')]:
            with self.subTest(original=original), self.assertRaises(layout.ContractError):
                layout.verify_preservation(self.source, self.candidate.replace(original, changed, 1), edition='young-explorers')

    def test_shared_navigation_does_not_duplicate_or_drop_existing_controls(self):
        d = layout.Document(self.candidate)
        more = d.one(id='layout-more')
        for id in ('atlas-county', 'atlas-town', 'atlas-tour-select', 'young-starters-heading'):
            n = d.one(id=id)
            self.assertTrue(more['inner'] < n['start'] < n['end'] < more['close'])
        self.assertEqual(d.one(id='atlas-filters')['tag'], 'section')
        self.assertEqual(d.one(id='young-full-record')['tag'], 'details')
        learning, nav = d.one(id='young-learning'), d.one(cls='story-navigation')
        self.assertLess(learning['end'], nav['start'])

    def test_changed_young_structure_fails_closed(self):
        for original, changed in [('class="young-map-heading"', 'class="future-map-heading"'),
                                  ('id="young-learning"', 'id="future-learning"'),
                                  ('id="young-full-record"', 'id="future-record"'),
                                  ('Explore the names, follow the clues, and get to know New Jersey.', 'A later source introduction')]:
            with self.subTest(original=original), self.assertRaises(layout.ContractError):
                layout.transform_young(self.source.replace(original, changed, 1))

    def test_wrong_edition_reapplication_and_changed_extension_fail_closed(self):
        for source in (self.candidate, source_html('primary')):
            with self.assertRaises(layout.ContractError):
                layout.transform_young(source)
        extension = layout.navigation_extension()
        with self.assertRaises(layout.ContractError):
            layout.verify_preservation(self.source, self.candidate.replace(extension, '', 1), edition='young-explorers')


if __name__ == '__main__':
    unittest.main()
