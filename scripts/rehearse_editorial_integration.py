#!/usr/bin/env python3
"""Rehearse a saved editorial snapshot with the design; never publish or merge."""
import argparse
from http.server import ThreadingHTTPServer
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

import build_site_navigation_prototype as site

layout = site.layout
ROOT = layout.ROOT
CHECKPOINT = ROOT / 'prototypes/editorial-integration/checkpoint.json'
BASELINES = ('asset-baseline.json', 'content-baseline.json',
             'public-copy-baseline.json', 'public-copy-corrections.json')


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def new_destination(destination):
    layout.require(not destination.is_symlink(), 'Output cannot be a symlink.')
    destination = destination.resolve()
    layout.require(not any((p / '.git').exists() for p in [destination, *destination.parents]),
                   'Integration output must be outside Git checkouts.')
    # Saved comparisons and incomplete directories are never silently replaced.
    layout.require(not destination.exists(), 'Use a new output directory for each rehearsal.')
    layout.require(destination.parent.is_dir(), 'Output parent must already exist.')
    return destination


def snapshot_files(ref):
    # git_bytes enforces a full immutable SHA before any source is executed.
    layout.git_bytes(ref, 'project/asset-baseline.json')
    paths = git('ls-tree', '-r', '--name-only', ref).decode().splitlines()
    files = [p for p in paths if p.startswith(('scripts/', 'tests/')) or
             (p.startswith('project/') and p.endswith('.json'))]
    required = ['scripts/check_project.py', 'scripts/audit_public_copy.py',
                'tests/notebook.mjs', 'tests/corpus.mjs']
    layout.require(all(p in files for p in required), 'Selected source lacks required integration checks.')
    return files


def merge_tree(ref):
    result = subprocess.run(['git', '-C', str(ROOT), 'merge-tree', '--write-tree', 'HEAD', ref],
                            capture_output=True, text=True)
    layout.require(result.returncode == 0, 'Git integration conflicts; review without changing either branch.')
    return result.stdout.splitlines()[0]


def run_check(command, fixture):
    result = subprocess.run(command, cwd=fixture, capture_output=True, text=True)
    # Do not print reader text, correction proposals or whole failed logs.
    layout.require(result.returncode == 0, 'Integration check failed: ' + ' '.join(command) +
                   '; inspect the selected checks locally. No candidate saved.')
    details = ({'tests': int(re.search(r'Ran (\d+) tests?', result.stderr)[1])}
               if command[1:3] == ['-m', 'unittest'] else json.loads(result.stdout))
    return {'command': command[1:], 'status': 'PASS', 'result': details}


def validate_composition(ref, preview):
    """Use the selected snapshot's checks, correction maps and sealed content."""
    node = shutil.which('node')
    layout.require(node is not None, 'Node.js 22+ is required for integration checks.')
    files = snapshot_files(ref)
    results = []
    with tempfile.TemporaryDirectory(prefix='atlas-integration-checks-') as folder:
        fixture = Path(folder)
        for path in files:
            target = fixture / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(layout.git_bytes(ref, path))
        # Compare PERF-1 with the actual selected source's original renderer/data,
        # not the older source files present in this design branch's docs/.
        for edition in ('primary', 'young-explorers'):
            path = 'docs/' + edition + '/index.html'
            target = fixture / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(layout.git_bytes(ref, path))
        results.append(run_check([node, str(ROOT / 'tests/performance.mjs'), str(fixture)], fixture))
        shutil.copytree(preview, fixture / 'docs',
                        ignore=shutil.ignore_patterns(site.MARKER), dirs_exist_ok=True)
        # The selected source's committed baseline is NEVER updated. This fixture
        # describes proposed UI bytes only; content/copy baselines stay exact.
        baseline_path = fixture / 'project/asset-baseline.json'
        baseline = json.loads(baseline_path.read_text())
        for asset in baseline['assets']:
            data = (fixture / 'docs' / asset['path']).read_bytes()
            asset.update(bytes=len(data), sha256=layout.digest(data))
        baseline_path.write_text(json.dumps(baseline))
        commands = ([sys.executable, 'scripts/check_project.py'],
                    [sys.executable, '-m', 'unittest', 'discover', '-s', 'tests', '-v'],
                    [node, 'tests/notebook.mjs'], [node, 'tests/corpus.mjs'],
                    [sys.executable, 'scripts/audit_public_copy.py', '--strict'])
        for command in commands:
            results.append(run_check(command, fixture))
    return results


def rehearse(ref, destination):
    destination = new_destination(destination)
    checkpoint = json.loads(CHECKPOINT.read_text())
    layout.require(subprocess.run(['git', '-C', str(ROOT), 'merge-base', '--is-ancestor',
                                  checkpoint['design_commit'], 'HEAD']).returncode == 0,
                   'Accepted design checkpoint is not an ancestor of this integration tool.')
    snapshot_files(ref)
    combined_tree = merge_tree(ref)  # Git objects only; no ref, index or worktree changes.
    # Temporary sibling + rename: failed guards leave no half-built deliverable.
    with tempfile.TemporaryDirectory(prefix='atlas-integration-stage-', dir=destination.parent) as folder:
        staging = Path(folder)
        preview = staging / 'site'
        composition = site.build(ref, preview, retained_map=True,
                                 young_layout=checkpoint.get('young_reader_layout', False))
        checks = validate_composition(ref, preview)
        source = composition['source_asset_sha256']
        output = composition['output_asset_sha256']
        layout.require([p for p in layout.ASSETS if source[p] != output[p]] == site.CHANGED,
                       'Unexpected final asset scope.')
        report = {
            'stage': 'INTEGRATION-1', 'status': 'AUTOMATED_CHECKS_PASSED',
            'source_commit': ref,
            'source_checkpoint': checkpoint['source_checkpoint'] if ref == checkpoint['source_commit'] else None,
            'design_commit': checkpoint['design_commit'],
            'integration_tool_commit': git('rev-parse', 'HEAD').decode().strip(),
            'simulated_merge_tree': combined_tree,
            'tracked_worktree_changes': bool(git('status', '--porcelain', '--untracked-files=no')),
            'tool_sha256': layout.digest(Path(__file__).read_bytes()),
            'source_baseline_sha256': {p: layout.digest(layout.git_bytes(ref, 'project/' + p)) for p in BASELINES},
            'source_asset_sha256': source, 'output_asset_sha256': output,
            'asset_evidence': {p: {'before': source[p], 'after': output[p],
                                   'changed': source[p] != output[p]} for p in layout.ASSETS},
            'checks': checks, 'composition': composition,
            'browser_acceptance': 'NOT_RUN_BY_THIS_TOOL', 'publication_cleared': False,
            'merge_or_deployment_performed': False,
        }
        (staging / 'integration-report.json').write_text(json.dumps(report, indent=2) + '\n')
        layout.require(not destination.exists(), 'Destination appeared during checks; use a new directory.')
        staging.rename(destination)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-ref', default=json.loads(CHECKPOINT.read_text())['source_commit'],
                        help='Full saved editorial commit; defaults to the recorded rehearsal snapshot.')
    parser.add_argument('--output-dir', type=Path, required=True, help='New directory outside every Git checkout.')
    parser.add_argument('--serve', action='store_true', help='Serve only the seven composed assets on loopback.')
    parser.add_argument('--port', type=int, default=8944)
    args = parser.parse_args()
    try:
        report = rehearse(args.source_ref, args.output_dir)
        print(json.dumps({k: report[k] for k in ('stage', 'status', 'source_commit',
                         'design_commit', 'tracked_worktree_changes', 'publication_cleared')}), flush=True)
        if args.serve:
            print(f'Combined preview: http://127.0.0.1:{args.port}/nj-name-atlas/', flush=True)
            ThreadingHTTPServer(('127.0.0.1', args.port),
                                layout.preview_handler(args.output_dir.resolve() / 'site')).serve_forever()
    except (layout.ContractError, subprocess.CalledProcessError) as error:
        parser.exit(1, 'Integration rehearsal stopped: ' + str(error) + '\n')
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
