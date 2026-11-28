"""Read the immutable pre-design input once docs/ contains the generated site.

Prototype negative tests still exercise unpatched source; production bytes get
their own exact reproduction check. No test assertion or guard is skipped.
"""
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def source_ref():
    manifest = ROOT / 'project/production-build.json'
    if manifest.exists():
        ref = json.loads(manifest.read_text())['editorial_source_commit']
        if not re.fullmatch('[0-9a-f]{40}', ref):
            raise ValueError('Prototype source must be an immutable commit')
        return ref
    return subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', 'HEAD']).decode().strip()


def source_html(edition=''):
    path = 'docs/' + (edition + '/' if edition else '') + 'index.html'
    if (ROOT / 'project/production-build.json').exists():
        return subprocess.check_output(['git', '-C', str(ROOT), 'show', source_ref() + ':' + path]).decode()
    return (ROOT / path).read_text()
