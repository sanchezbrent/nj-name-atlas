#!/usr/bin/env python3
"""Prove the seven production assets reproduce from the pinned editorial source."""
import json
from pathlib import Path
import build_site_navigation_prototype as site
import build_production as production

ROOT = Path(__file__).resolve().parents[1]


def check():
    assets, report = production.compose(ROOT)
    baseline = json.loads((ROOT / 'project/production-copy-baseline.json').read_text())
    site.layout.require(report['editions'] == baseline['editions'], 'Production copy baseline changed.')
    for asset, data in assets.items():
        site.layout.require((ROOT / 'docs' / asset).read_bytes() == data,
                            'Production asset is not the pinned design build: ' + asset)
    return dict(status='PASS', reproduced_assets=7, **report)


if __name__ == '__main__':
    print(json.dumps(check()))
