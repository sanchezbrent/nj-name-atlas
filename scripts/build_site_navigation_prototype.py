#!/usr/bin/env python3
"""Compose an isolated entry/navigation preview; never write publishing source."""
import argparse
from http.server import ThreadingHTTPServer
import json
from pathlib import Path
import tempfile

import build_layout_prototype as layout
import build_performance_prototype as performance

ROOT = Path(__file__).resolve().parents[1]
PROTOTYPE = ROOT / 'prototypes/site-navigation'
MARKER = '.site-navigation-preview.json'
OWNER = 'atlas-site-navigation-prototype-v1'
CHANGED = ['index.html', 'primary/index.html', 'styles.css', 'young-explorers/index.html']


def extension():
    script = (PROTOTYPE / 'edition-navigation.js').read_text()
    layout.require('</script' not in script.lower(), 'Invalid edition navigation adapter.')
    return ('\n/* Site edition navigation overlay (SITE-1). */\n' + script +
            '\nconst setAtlasEditionSelection = attachAtlasEditionNavigation();\n'
            '/* End site edition navigation overlay. */\n')


def selection_bridge():
    return ('\n/* Bind the initialized edition selection (SITE-1). */\n'
            'setAtlasEditionSelection?.({selectedTown: () => state.town, '
            'hasTown: code => Object.prototype.hasOwnProperty.call(profiles, code)});\n')


def navigation(edition):
    layout.require(edition in ('primary', 'young-explorers'), 'Unknown edition.')
    items = []
    for key, label in [('primary', 'The Atlas'), ('young-explorers', 'Young Explorers')]:
        items.append('<span aria-current="page">' + label + '</span>' if key == edition else
                     '<a data-atlas-other-edition href="../' + key + '/">' + label + '</a>')
    return ('<nav class="atlas-site-navigation" aria-label="Atlas editions">'
            '<a class="atlas-site-home" href="../">New Jersey Name Atlas</a>'
            '<div class="atlas-site-editions">' + ''.join(items) + '</div></nav>\n')


def edition_style():
    css = (PROTOTYPE / 'edition-navigation.css').read_text()
    layout.require('</style' not in css.lower(), 'Invalid edition navigation style.')
    return '<style id="site-navigation-overlay">\n' + css + '\n</style>\n'


def verify_edition(source, candidate, edition):
    before, after = layout.Document(source), layout.Document(candidate)
    restored = candidate
    for value in (navigation(edition), edition_style(), extension(), selection_bridge()):
        layout.require(restored.count(value) == 1, 'Missing, changed or duplicated site overlay.')
        restored = restored.replace(value, '', 1)
    layout.require(restored == source, 'Change outside the approved site overlay.')
    layout.require(len(before.blocks('script')) == len(after.blocks('script')) == 4,
                   'Edition script ownership changed.')
    layout.require(after.ids() - before.ids() == {'site-navigation-overlay'}, 'Unexpected site DOM IDs.')
    return {'original_input_bytes_recovered': True, 'original_script_containers': 4,
            'source_sha256': layout.digest(source), 'output_sha256': layout.digest(candidate)}


def transform_edition(source, edition):
    doc = layout.Document(source)
    root, head, masthead = doc.one(id='nj-name-atlas'), doc.one(tag='head'), doc.one(cls='masthead')
    layout.require('site-navigation-overlay' not in doc.ids(), 'Site navigation is already applied.')
    layout.require(root['inner'] < masthead['start'] < masthead['end'] < root['close'],
                   'Edition header moved upstream.')
    scripts = [n for n in doc.nodes if n['tag'] == 'script']
    layout.require(len(scripts) == 4, 'Unexpected source script ownership.')
    runtime = scripts[-1]
    layout.require(source[runtime['inner']:runtime['close']].endswith('\n})();\n')
                   and 'const profiles=' in source and 'state.town' in source
                   and 'attachAtlasEditionNavigation' not in source, 'Edition selection bridge changed upstream.')
    edits = [(head['close'], edition_style()), (masthead['start'], navigation(edition)),
             (runtime['inner'], extension()), (runtime['close'] - len('\n})();\n'), selection_bridge())]
    candidate = source
    for position, value in sorted(edits, reverse=True):
        candidate = candidate[:position] + value + candidate[position:]
    return candidate, verify_edition(source, candidate, edition)


def transform_landing(source):
    doc = layout.Document(source)
    body, title, heading, brand = doc.one(tag='body'), doc.one(tag='title'), doc.one(tag='h1'), doc.one(cls='eyebrow')
    links = [n['attrs'].get('href') for n in doc.nodes if n['tag'] == 'a']
    layout.require(links == ['./primary/', './young-explorers/'] and not doc.blocks('script')
                   and not body['attrs'], 'Landing navigation changed upstream.')
    expected = [(title, 'New Jersey — An Atlas of Names', 'New Jersey Name Atlas'),
                (brand, 'New Jersey · An Atlas of Names', 'New Jersey Name Atlas'),
                (heading, 'Every name has a story.', 'Every name has <span>a story.</span>')]
    edits = [(body['start'], body['inner'], '<body class="atlas-entry-preview">')]
    for node, old, new in expected:
        layout.require(source[node['inner']:node['close']] == old, 'Landing UI changed upstream.')
        edits.append((node['inner'], node['close'], new))
    candidate = source
    for start, end, value in sorted(edits, reverse=True):
        candidate = candidate[:start] + value + candidate[end:]
    return candidate


def validate_destination(destination):
    layout.require(not destination.is_symlink(), 'Output directory cannot be a symlink.')
    destination = destination.resolve()
    layout.require(not any((p / '.git').exists() for p in [destination, *destination.parents]),
                   'Output must be outside Git checkouts.')
    if destination.exists() and any(destination.iterdir()):
        marker = destination / MARKER
        layout.require(marker.is_file() and not marker.is_symlink(), 'Refusing to overwrite an unmanaged directory.')
        layout.require(json.loads(marker.read_text()).get('generator') == OWNER, 'Unknown preview owner.')
        paths = {p.relative_to(destination).as_posix() for p in destination.rglob('*') if p.is_file() or p.is_symlink()}
        layout.require(paths <= set(layout.ASSETS) | {MARKER}, 'Unexpected preview files.')
    layout.require(not destination.exists() or not any(p.is_symlink() for p in destination.rglob('*')),
                   'Preview contains symlinks.')
    return destination


def build(ref, destination, *, retained_map=False, young_layout=False):
    destination = validate_destination(destination)
    # Existing builders validate the selected source's own baseline and recover
    # every original runtime byte before this separate presentation layer runs.
    with tempfile.TemporaryDirectory(prefix='atlas-site-input-') as folder:
        base = Path(folder)
        upstream = (performance.build(ref, base, reader_layout=True) if retained_map else layout.build(ref, base))
        assets = {p: (base / p).read_bytes() for p in layout.ASSETS}
    young_report = None
    if young_layout:
        candidate, young_report = layout.transform_young(assets['young-explorers/index.html'].decode())
        assets['young-explorers/index.html'] = candidate.encode()
    result, editions = dict(assets), {}
    result['index.html'] = transform_landing(assets['index.html'].decode()).encode()
    result['styles.css'] += ('\n/* Site entry overlay (SITE-1). */\n' + (PROTOTYPE / 'landing.css').read_text()).encode()
    for edition in ('primary', 'young-explorers'):
        path = edition + '/index.html'
        candidate, editions[edition] = transform_edition(assets[path].decode(), edition)
        result[path] = candidate.encode()
    changed = [p for p in layout.ASSETS if result[p] != assets[p]]
    layout.require(changed == CHANGED, 'Unexpected site output scope.')
    report = {'generator': OWNER, 'checkpoint': 'SITE-1', 'source_commit': ref, 'retained_map': retained_map,
              'publication_cleared': False, 'changed_assets': changed, 'editions': editions,
              'source_asset_sha256': upstream['source_asset_sha256'], 'input_composition': upstream,
              'output_asset_sha256': {p: layout.digest(b) for p, b in result.items()},
              'builder_sha256': layout.digest(Path(__file__).read_bytes()),
              'site_input_sha256': {p: layout.digest((PROTOTYPE / p).read_bytes()) for p in
                                   ('edition-navigation.js', 'edition-navigation.css', 'landing.css')}}
    if young_layout:
        report['young_layout'] = young_report
        report['young_layout_css_sha256'] = layout.digest((layout.YOUNG_PROTOTYPE / 'layout.css').read_bytes())
    destination.mkdir(parents=True, exist_ok=True)
    for path, data in result.items():
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    (destination / MARKER).write_text(json.dumps(report, indent=2) + '\n')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-ref', default=json.loads((layout.PROTOTYPE / 'checkpoint.json').read_text())['content_commit'])
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--retained-map', action='store_true', help='Compose PERF-1 before the site navigation layer.')
    parser.add_argument('--young-layout', action='store_true', help='Apply the shared reader layout while preserving Young learning features.')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--serve', action='store_true')
    parser.add_argument('--port', type=int, default=8943)
    args = parser.parse_args()
    try:
        report = build(args.source_ref, args.output_dir, retained_map=args.retained_map, young_layout=args.young_layout)
        if args.verify:
            layout.verify_runtime(args.source_ref, args.output_dir.resolve(), report, marker=MARKER)
        print(json.dumps(report), flush=True)
        if args.serve:
            print(f'Site preview: http://127.0.0.1:{args.port}/nj-name-atlas/', flush=True)
            ThreadingHTTPServer(('127.0.0.1', args.port), layout.preview_handler(args.output_dir.resolve())).serve_forever()
    except layout.ContractError as error:
        parser.exit(1, 'Site navigation contract failed: ' + str(error) + '\n')
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
