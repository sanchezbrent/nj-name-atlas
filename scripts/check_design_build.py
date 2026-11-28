#!/usr/bin/env python3
"""Prove the seven production assets reproduce from the pinned editorial source."""
import json
from pathlib import Path
import tempfile

import build_site_navigation_prototype as site

ROOT = Path(__file__).resolve().parents[1]


def check():
    manifest = json.loads((ROOT / 'project/production-build.json').read_text())
    source = manifest['editorial_source_commit']
    site.layout.git_bytes(source, 'project/asset-baseline.json')
    with tempfile.TemporaryDirectory(prefix='atlas-production-reproduce-') as folder:
        report = site.build(source, Path(folder), retained_map=True, young_layout=manifest['young_reader_layout'])
        for asset in site.layout.ASSETS:
            actual = (ROOT / 'docs' / asset).read_bytes()
            site.layout.require(actual == (Path(folder) / asset).read_bytes(),
                                'Production asset is not the pinned design build: ' + asset)
    site.layout.require(report['output_asset_sha256']['primary/index.html'] == manifest['approved_primary_sha256'],
                        'Owner-approved Primary output changed.')
    return {'status': 'PASS', 'reproduced_assets': 7, 'editorial_source_commit': source,
            'approved_primary_unchanged': True, 'young_reader_layout': manifest['young_reader_layout']}


if __name__ == '__main__':
    print(json.dumps(check()))
