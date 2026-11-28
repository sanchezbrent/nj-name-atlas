"""Integration failures must preserve source and previously saved candidates."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import rehearse_editorial_integration as integration


class EditorialIntegrationTests(unittest.TestCase):
    def test_requires_a_new_directory_outside_source_and_saved_outputs(self):
        with self.assertRaises(integration.layout.ContractError):
            integration.new_destination(ROOT / 'new-output')
        with tempfile.TemporaryDirectory() as folder:
            destination = Path(folder) / 'candidate'
            self.assertEqual(integration.new_destination(destination), destination.resolve())
            destination.mkdir()
            (destination / 'saved').write_text('invented saved comparison')
            with self.assertRaises(integration.layout.ContractError):
                integration.new_destination(destination)
            self.assertEqual((destination / 'saved').read_text(), 'invented saved comparison')
            linked = Path(folder) / 'linked'
            linked.symlink_to(destination, target_is_directory=True)
            with self.assertRaises(integration.layout.ContractError):
                integration.new_destination(linked)

    def test_rejects_a_moving_source_ref(self):
        with self.assertRaisesRegex(integration.layout.ContractError, 'immutable'):
            integration.snapshot_files('main')

    def test_failed_composition_leaves_no_output_and_preserves_pin(self):
        pin = integration.layout.PROTOTYPE / 'checkpoint.json'
        before = pin.read_bytes()
        with tempfile.TemporaryDirectory() as folder:
            destination = Path(folder) / 'candidate'
            with patch.object(integration.subprocess, 'run', return_value=subprocess.CompletedProcess([], 0)), \
                 patch.object(integration, 'snapshot_files'), \
                 patch.object(integration, 'merge_tree', return_value='0' * 40), \
                 patch.object(integration.site, 'build', side_effect=integration.layout.ContractError('drift')):
                with self.assertRaisesRegex(integration.layout.ContractError, 'drift'):
                    integration.rehearse('0' * 40, destination)
            self.assertFalse(destination.exists())
            self.assertEqual(list(Path(folder).iterdir()), [])
        self.assertEqual(pin.read_bytes(), before)

    def test_a_failed_selected_check_cannot_save_a_candidate(self):
        checkpoint = json.loads(integration.CHECKPOINT.read_text())
        with tempfile.TemporaryDirectory() as folder:
            destination = Path(folder) / 'candidate'
            with patch.object(integration.subprocess, 'run', return_value=subprocess.CompletedProcess([], 0)), \
                 patch.object(integration, 'snapshot_files'), \
                 patch.object(integration, 'merge_tree', return_value='0' * 40), \
                 patch.object(integration.site, 'build'), \
                 patch.object(integration, 'validate_composition',
                              side_effect=integration.layout.ContractError('strict scanner failed')):
                with self.assertRaisesRegex(integration.layout.ContractError, 'scanner'):
                    integration.rehearse(checkpoint['source_commit'], destination)
            self.assertFalse(destination.exists())
            self.assertEqual(list(Path(folder).iterdir()), [])


if __name__ == '__main__':
    unittest.main()
