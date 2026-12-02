#!/usr/bin/env python3
"""Reproduce the accepted design, then apply hash-bound public copy corrections.

The pre-design input and its accepted Primary output remain immutable. Separate
layers apply the reviewed source title and individually approved reader edits.
No source verification, historical decision or publication clearance is implied.
"""
import argparse
import base64
import copy
import json
from pathlib import Path
import tempfile

import build_site_navigation_prototype as site
from check_project import Page, stable_bytes
from project_public_copy import compact, digest, literal, pack as source_pack, unpack
import production_reader_copy as reader_copy

ROOT = Path(__file__).resolve().parents[1]


def pack(value):
    """Normalize gzip's platform byte while retaining the payload identity check."""
    wrapper = source_pack(value)
    compressed = bytearray(base64.b64decode(wrapper['payload'], validate=True))
    site.layout.require(compressed[:4] == b'\x1f\x8b\x08\x00', 'Unexpected gzip header.')
    compressed[9] = 255  # Fixed platform marker for portable byte reproduction.
    wrapper['payload'] = base64.b64encode(compressed).decode()
    return wrapper


def correction_spec(root, manifest):
    spec = json.loads((root / 'project/production-copy-corrections.json').read_text())
    site.layout.require(digest(spec) == manifest['copy_corrections_sha256'],
                        'Production copy correction manifest identity changed.')
    rows = spec['changes']
    site.layout.require(len(rows) == 2 and {r['edition'] for r in rows} == {'primary', 'young-explorers'}
                        and all(r['path'] == ['views', '1412', 'sources', 'S1495', 'title'] for r in rows),
                        'Production copy correction scope changed.')
    return spec


def transform(html, edition, spec):
    """Refuse stale bindings before modifying either compressed data owner."""
    require = site.layout.require
    page = Page()
    page.feed(html)
    blocks = [s['text'] for s in page.scripts if s['attrs'].get('id') == 'atlas-pilot-data']
    require(len(blocks) == 1, 'Unexpected production payload owner.')
    old_wrapper = blocks[0]
    payload = unpack(json.loads(old_wrapper))
    original = copy.deepcopy(payload)
    old_overlay, start, end = literal(html, 'packedCategoryOverlay')
    overlay = unpack(old_overlay)
    for code, view in payload['views'].items():
        guard = stable_bytes(view).decode()
        require(payload['view_guards'][code] == payload['editorial'][code]['expected_data']
                == payload['editorial'][code]['sidebar']['expected_data'] == guard,
                'Stale source story binding: ' + code)
    require(len(overlay['rows']) == 179 and all(
        r['expected_data'] == payload['view_guards'][r['code']] for r in overlay['rows']),
        'Stale source category binding.')
    changes = [r for r in spec['changes'] if r['edition'] == edition]
    require(len(changes) == 1, 'Expected one source-title correction per edition.')
    row = changes[0]
    path = row['path']
    require(path == ['views', '1412', 'sources', 'S1495', 'title'], 'Protected correction field.')
    code, sid = path[1], path[3]
    require(digest(payload['views'][code]['sources'][sid]['title']) == row['expected_sha256'],
            'Stale production title correction.')
    require(digest(payload['views'][code]) == row['before_view_sha256'], 'Stale correction context.')
    if 'const youngContent = ' in html:
        young, _, _ = literal(html, 'youngContent')
        require(code not in young['stories'], 'Additional Young lesson binding needs review.')
    payload['views'][code]['sources'][sid]['title'] = row['replacement']
    require(digest(payload['views'][code]) == row['after_view_sha256'], 'Unexpected corrected context.')
    guard = stable_bytes(payload['views'][code]).decode()
    payload['view_guards'][code] = guard
    payload['editorial'][code]['expected_data'] = guard
    payload['editorial'][code]['sidebar']['expected_data'] = guard
    matches = [r for r in overlay['rows'] if r['code'] == code]
    require(len(matches) == 1, 'Unexpected category binding owner.')
    matches[0]['expected_data'] = guard
    # No renderer, map/fallback, discovery, Young activity or notebook bytes move.
    candidate = html[:start] + compact(pack(overlay)) + html[end:]
    require(candidate.count(old_wrapper) == 1, 'Ambiguous production payload replacement.')
    candidate = candidate.replace(old_wrapper, compact(pack(payload)), 1)
    _, new_start, new_end = literal(candidate, 'packedCategoryOverlay')
    restored = candidate[:new_start] + html[start:end] + candidate[new_end:]
    restored = restored.replace(compact(pack(payload)), old_wrapper, 1)
    require(restored == html, 'Change outside the two compressed data owners.')
    # Explicitly recover the entire prior payload; no unlisted semantic edits.
    recovered = copy.deepcopy(payload)
    recovered['views'][code]['sources'][sid]['title'] = original['views'][code]['sources'][sid]['title']
    recovered['view_guards'][code] = original['view_guards'][code]
    recovered['editorial'][code]['expected_data'] = original['editorial'][code]['expected_data']
    recovered['editorial'][code]['sidebar']['expected_data'] = original['editorial'][code]['sidebar']['expected_data']
    require(recovered == original, 'Unlisted production content change.')
    return candidate, {'payload_sha256': pack(payload)['sha256'],
                       'expanded_canonical_sha256': digest(payload),
                       'editorial_sha256': digest(payload['editorial']),
                       'overlay_sha256': digest(overlay)}


def transform_reader(html, edition, spec):
    """Change only approved reader fields, mirrors and the required guards."""
    page = Page()
    page.feed(html)
    blocks = [s['text'] for s in page.scripts if s['attrs'].get('id') == 'atlas-pilot-data']
    site.layout.require(len(blocks) == 1, 'Unexpected reader payload owner.')
    old_wrapper = blocks[0]
    original = unpack(json.loads(old_wrapper))
    payload = reader_copy.apply(original, edition, spec)
    old_overlay, start, end = literal(html, 'packedCategoryOverlay')
    overlay = unpack(old_overlay)
    for row in overlay['rows']:
        site.layout.require(row['expected_data'] == original['view_guards'][row['code']],
                            'Stale reader category binding.')
        row['expected_data'] = payload['view_guards'][row['code']]
    if 'const youngContent = ' in html:
        young, _, _ = literal(html, 'youngContent')
        site.layout.require(all(original['view_guards'][code] == payload['view_guards'][code]
                                for code in young['stories']),
                            'Additional Young lesson binding needs review.')
    candidate = html[:start] + compact(pack(overlay)) + html[end:]
    new_wrapper = compact(pack(payload))
    site.layout.require(candidate.count(old_wrapper) == 1, 'Ambiguous reader payload owner.')
    candidate = candidate.replace(old_wrapper, new_wrapper, 1)
    _, new_start, new_end = literal(candidate, 'packedCategoryOverlay')
    restored = candidate[:new_start] + html[start:end] + candidate[new_end:]
    restored = restored.replace(new_wrapper, old_wrapper, 1)
    site.layout.require(restored == html, 'Change outside reader data owners.')
    site.layout.require(reader_copy.apply(payload, edition, spec, reverse=True) == original,
                        'Reader changes cannot recover the original payload.')
    return candidate, {'payload_sha256': pack(payload)['sha256'],
                       'expanded_canonical_sha256': digest(payload),
                       'editorial_sha256': digest(payload['editorial']),
                       'overlay_sha256': digest(overlay)}


def compose(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / 'project/production-build.json').read_text())
    source = manifest['editorial_source_commit']
    site.layout.git_bytes(source, 'project/asset-baseline.json')
    spec = correction_spec(root, manifest)
    reader_spec = reader_copy.load(root, manifest)
    with tempfile.TemporaryDirectory(prefix='atlas-production-design-') as folder:
        report = site.build(source, Path(folder), retained_map=True, young_layout=manifest['young_reader_layout'])
        assets = {p: (Path(folder) / p).read_bytes() for p in site.layout.ASSETS}
    site.layout.require(report['output_asset_sha256']['primary/index.html'] == manifest['approved_primary_sha256'],
                        'Owner-approved Primary design input changed.')
    before = {p: site.layout.digest(data) for p, data in assets.items()}
    editions = {}
    for edition in ('primary', 'young-explorers'):
        path = edition + '/index.html'
        candidate, editions[edition] = transform(assets[path].decode(), edition, spec)
        candidate, editions[edition] = transform_reader(candidate, edition, reader_spec)
        assets[path] = candidate.encode()
    return assets, {'editorial_source_commit': source, 'approved_primary_design_input_unchanged': True,
                    'copy_corrections_sha256': digest(spec),
                    'reader_corrections_sha256': digest(reader_spec), 'editions': editions,
                    'design_asset_sha256': before,
                    'output_asset_sha256': {p: site.layout.digest(data) for p, data in assets.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    destination = args.output_dir.resolve()
    site.layout.require(not args.output_dir.is_symlink() and not destination.exists(), 'Use a new output directory.')
    site.layout.require(not any((p / '.git').exists() for p in [destination, *destination.parents]),
                        'Production preview must be outside Git checkouts.')
    assets, report = compose()
    for path, data in assets.items():
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print(json.dumps(report))


if __name__ == '__main__':
    main()
