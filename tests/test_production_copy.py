"""Corrections must reject stale input rather than silently rebinding it."""
import copy
import base64
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import build_production as production
from check_project import Page, CheckError, production_copy_baseline
from project_public_copy import compact,literal,pack,unpack,replace_literal
from prototype_source import source_html


class ProductionCopyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source=source_html('primary')
        cls.spec=json.loads((ROOT/'project/production-copy-corrections.json').read_text())

    def change_payload(self,change):
        page=Page();page.feed(self.source)
        block=next(s['text'] for s in page.scripts if s['attrs'].get('id')=='atlas-pilot-data')
        payload=unpack(json.loads(block));change(payload)
        return self.source.replace(block,compact(pack(payload)),1)

    def test_gzip_platform_variants_produce_identical_checked_bytes(self):
        value={'title':'Synthetic bibliography'}
        outputs=[]
        for os_byte in (3,19,255):
            wrapper=pack(value);compressed=bytearray(base64.b64decode(wrapper['payload']))
            compressed[9]=os_byte;wrapper['payload']=base64.b64encode(compressed).decode()
            with patch.object(production,'source_pack',return_value=wrapper):
                outputs.append(production.pack(value))
        self.assertEqual(outputs[0],outputs[1]);self.assertEqual(outputs[1],outputs[2])
        self.assertEqual(unpack(outputs[0]),value)
        self.assertEqual(base64.b64decode(outputs[0]['payload'])[9],255)

    def test_stale_story_binding_is_rejected(self):
        html=self.change_payload(lambda p:p['view_guards'].__setitem__('1412','synthetic stale guard'))
        with self.assertRaisesRegex(production.site.layout.ContractError,'Stale source story'):
            production.transform(html,'primary',self.spec)

    def test_stale_category_binding_is_rejected(self):
        overlay=unpack(literal(self.source,'packedCategoryOverlay')[0])
        next(r for r in overlay['rows'] if r['code']=='1412')['expected_data']='synthetic stale guard'
        html=replace_literal(self.source,'packedCategoryOverlay',pack(overlay))
        with self.assertRaisesRegex(production.site.layout.ContractError,'Stale source category'):
            production.transform(html,'primary',self.spec)

    def test_stale_title_hash_is_rejected(self):
        spec=copy.deepcopy(self.spec);spec['changes'][0]['expected_sha256']='0'*64
        with self.assertRaisesRegex(production.site.layout.ContractError,'Stale production title'):
            production.transform(self.source,'primary',spec)

    def test_changed_source_context_is_rejected(self):
        spec=copy.deepcopy(self.spec);spec['changes'][0]['before_view_sha256']='0'*64
        with self.assertRaisesRegex(production.site.layout.ContractError,'Stale correction context'):
            production.transform(self.source,'primary',spec)

    def test_unreviewed_replacement_is_rejected(self):
        spec=copy.deepcopy(self.spec);spec['changes'][0]['replacement']='Synthetic unreviewed title'
        with self.assertRaisesRegex(production.site.layout.ContractError,'Unexpected corrected context'):
            production.transform(self.source,'primary',spec)

    def test_protected_source_url_cannot_be_corrected(self):
        spec=copy.deepcopy(self.spec);spec['changes'][0]['path'][-1]='url'
        with self.assertRaisesRegex(production.site.layout.ContractError,'Protected correction field'):
            production.transform(self.source,'primary',spec)

    def baseline_fixture(self,folder):
        project=Path(folder)/'project';project.mkdir()
        for name in ('production-copy-baseline.json','public-copy-baseline.json',
                     'production-copy-corrections.json','production-build.json','production-reader-corrections.json'):
            (project/name).write_bytes((ROOT/'project'/name).read_bytes())
        return project

    def test_candidate_identities_cannot_override_reader_baseline(self):
        with tempfile.TemporaryDirectory() as folder:
            project=self.baseline_fixture(folder)
            path=project/'production-copy-baseline.json';value=json.loads(path.read_text())
            value['editions']['primary']['reader_copy_sha256']='0'*64
            path.write_text(json.dumps(value))
            with self.assertRaisesRegex(CheckError,'Protected copy baseline override'):
                production_copy_baseline(Path(folder),json.loads((project/'public-copy-baseline.json').read_text()))

    def test_rewriting_frozen_copy_baseline_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            project=self.baseline_fixture(folder)
            path=project/'public-copy-baseline.json';path.write_text(path.read_text()+'\n')
            with self.assertRaisesRegex(CheckError,'Frozen copy baseline changed'):
                production_copy_baseline(Path(folder),json.loads(path.read_text()))


if __name__=='__main__':unittest.main()
