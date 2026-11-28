"""Integration boundary tests: no source overwrite, content loss or unsafe output."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from prototype_source import source_html, source_ref

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("layout_prototype", ROOT / "scripts/build_layout_prototype.py")
layout = importlib.util.module_from_spec(spec)
spec.loader.exec_module(layout)


class LayoutBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = source_html('primary')
        cls.css = (ROOT / "prototypes/primary-layout/layout.css").read_text()
        cls.candidate, cls.report = layout.transform(cls.source, cls.css)

    def test_runtime_data_sources_styles_and_existing_ids_are_exact(self):
        self.assertFalse(self.report["original_scripts_identical"])
        self.assertTrue(self.report["original_script_bytes_preserved"])
        self.assertTrue(self.report["original_styles_identical"])
        self.assertTrue(self.report["metadata_and_csp_identical"])
        self.assertEqual(len(self.report["script_sha256"]), 4)
        self.assertGreater(self.report["existing_dom_ids_preserved"], 100)

    def test_runtime_tampering_is_rejected(self):
        damaged = self.candidate.replace("function setReadingView(", "function changedReadingView(", 1)
        with self.assertRaisesRegex(layout.ContractError, "Runtime or embedded content changed"):
            layout.verify_preservation(self.source, damaged)

    def test_a_later_content_or_runtime_snapshot_is_kept_exact(self):
        script = layout.Document(self.source).one(id="atlas-pilot-data")
        future = self.source[:script["inner"]] + "\n  " + self.source[script["inner"]:]
        future = future.replace("function setReadingView(", "/* later runtime revision */ function setReadingView(", 1)
        candidate, report = layout.transform(future, self.css)
        self.assertTrue(report["original_script_bytes_preserved"])
        self.assertNotEqual(report["script_sha256"], self.report["script_sha256"])
        self.assertIn("/* later runtime revision */", candidate)

    def test_upstream_dom_contract_changes_fail_closed(self):
        with self.assertRaises(layout.ContractError):
            layout.transform(self.source.replace('id="atlas-search"', 'id="new-search"', 1), self.css)

    def test_preview_moving_outside_the_map_is_not_silently_relocated(self):
        source = layout.Document(self.source)
        preview = source.raw(source.one(id="atlas-map-hover"))
        moved = self.source.replace(preview, "", 1).replace('</main>', preview + '</main>', 1)
        with self.assertRaisesRegex(layout.ContractError, 'Map preview container moved upstream'):
            layout.transform(moved, self.css)

    def test_duplicate_ids_fail_closed(self):
        with self.assertRaisesRegex(layout.ContractError, "Duplicate"):
            layout.transform(self.source.replace("</main>", '<div id="atlas-search"></div></main>', 1), self.css)

    def test_result_bridge_changes_fail_closed(self):
        for original, replacement in [
            ('function townAnchor(code,cls){', 'function differentTownAnchor(code,cls){'),
            ('a.dataset.indexTown=code;', 'a.dataset.otherTown=code;'),
            ('id="atlas-search-match-list"', 'id="changed-match-list"'),
            ('function setReadingView(expanded,{focus=true,showMap=false}={}){', 'function setReadingView(expanded){'),
        ]:
            with self.subTest(original=original), self.assertRaises(layout.ContractError):
                layout.transform(self.source.replace(original, replacement, 1), self.css)

    def test_map_controls_cannot_move_or_disappear_upstream(self):
        for original, replacement in [
            ('class="map-scope-controls"', 'class="changed-scope-controls"'),
            ('id="atlas-state-view"', 'id="changed-state-view"'),
            ('id="atlas-browse-status"', 'id="changed-browse-status"'),
            ("county ? 'Browse ' + county", "county ? 'Focus on ' + county"),
        ]:
            with self.subTest(original=original), self.assertRaises(layout.ContractError):
                layout.transform(self.source.replace(original, replacement, 1), self.css)

    def test_map_controls_are_grouped_without_duplicate_ids(self):
        doc = layout.Document(self.candidate)
        navigation = doc.one(cls="layout-map-navigation")
        for id in ("atlas-state-view", "atlas-county-view", "atlas-map-stepper", "atlas-browse-status"):
            control = doc.one(id=id)
            self.assertTrue(navigation["inner"] < control["start"] < control["end"] <= navigation["close"])

    def test_status_moving_outside_map_cannot_expand_the_sticky_group(self):
        source = layout.Document(self.source)
        status = source.raw(source.one(id="atlas-browse-status"))
        moved = self.source.replace(status, "", 1).replace('</main>', status + '</main>', 1)
        with self.assertRaisesRegex(layout.ContractError, 'Map navigation grouping changed'):
            layout.transform(moved, self.css)

    def test_later_ui_copy_cannot_be_silently_overwritten(self):
        with self.assertRaisesRegex(layout.ContractError, "Masthead changed upstream"):
            layout.transform(self.source.replace('<h1>New Jersey</h1>', '<h1>A later editorial heading</h1>', 1), self.css)

    def test_new_upstream_browse_controls_cannot_be_discarded(self):
        # A later source may add a control inside the span this prototype moves.
        # Stop for reconciliation instead of silently dropping that new UI.
        for anchor in ['<select id="atlas-county">', '<label class="sr-only" for="atlas-town">']:
            with self.subTest(anchor=anchor), self.assertRaises(layout.ContractError):
                layout.transform(self.source.replace(anchor, '<button>New upstream control</button>' + anchor, 1), self.css)

    def test_young_edition_is_not_a_primary_input(self):
        with self.assertRaises(layout.ContractError):
            layout.transform(source_html('young-explorers'), self.css)

    def test_overlay_cannot_introduce_a_script(self):
        with self.assertRaises(layout.ContractError):
            layout.transform(self.source, "</style><script>unexpected()</script>")

    def test_navigation_extension_cannot_be_changed_or_duplicated(self):
        extension = layout.navigation_extension()
        for replacement in ["", extension + extension, extension.replace("preventScroll: true", "preventScroll: false", 1)]:
            with self.subTest(replacement=replacement[:20]), self.assertRaises(layout.ContractError):
                layout.verify_preservation(self.source, self.candidate.replace(extension, replacement, 1))
        without = self.candidate.replace(extension, "", 1)
        last = [n for n in layout.Document(without).nodes if n["tag"] == "script"][-1]
        moved = without[:last["close"]] + extension + without[last["close"]:]
        with self.assertRaises(layout.ContractError):
            layout.verify_preservation(self.source, moved)

    def test_reapplying_the_prototype_is_rejected(self):
        with self.assertRaises(layout.ContractError):
            layout.transform(self.candidate, self.css)

    def test_working_trees_cannot_be_output_destinations(self):
        with self.assertRaisesRegex(layout.ContractError, "outside every Git checkout"):
            layout.validate_destination(ROOT / "docs")
        with tempfile.TemporaryDirectory() as folder:
            other = Path(folder)
            (other / ".git").write_text("gitdir: elsewhere")
            with self.assertRaises(layout.ContractError):
                layout.validate_destination(other / "editorial-output")

    def test_arbitrary_existing_files_are_never_overwritten(self):
        with tempfile.TemporaryDirectory() as folder:
            destination = Path(folder)
            sentinel = destination / "keep.txt"
            sentinel.write_text("retain this")
            with self.assertRaisesRegex(layout.ContractError, "unmanaged"):
                layout.validate_destination(destination)
            self.assertEqual(sentinel.read_text(), "retain this")

    def test_symlink_destinations_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "target"
            target.mkdir()
            link = Path(folder) / "link"
            link.symlink_to(target, target_is_directory=True)
            with self.assertRaises(layout.ContractError):
                layout.validate_destination(link)

    def test_source_must_be_an_immutable_commit(self):
        for ref in ["main", "origin/main", "HEAD", "../editorial", "--help"]:
            with self.assertRaises(layout.ContractError):
                layout.git_bytes(ref, "docs/primary/index.html")


if __name__ == "__main__":
    unittest.main()
