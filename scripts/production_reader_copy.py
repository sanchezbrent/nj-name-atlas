"""Apply explicit reader edits while preserving the sealed publication history."""
import copy
import json

from check_project import require
from project_public_copy import apply_copy_corrections, digest

SIDEBAR_FIELDS = frozenset('earlier alternatives language meaning earliest_form mechanism '
                          'earliest named_period community rail_postal parent legal process '
                          'legal_procedure agents'.split())


def validate(spec):
    require(spec.get('version') == 1, 'Unknown reader correction version')
    require(set(spec['editions']) == {'primary', 'young-explorers'}, 'Reader edition scope changed')
    seen = set()
    towns = set()
    for row in spec['changes']:
        path, code = row['path'], row['code']
        allowed = (len(path) >= 3 and path[:2] == ['editorial', code] and (
            (len(path) == 3 and path[2] == 'preview') or
            (len(path) == 4 and path[2] == 'paragraphs' and type(path[3]) is int and path[3] >= 0) or
            (len(path) == 5 and path[2] == 'journey' and type(path[3]) is int and path[3] >= 0
             and path[4] in {'label', 'detail'}) or
            (len(path) == 6 and path[2:4] == ['sidebar', 'fields']
             and path[4] in SIDEBAR_FIELDS and path[5] in {'label', 'text'})))
        require(allowed, 'Protected reader correction field')
        require(row['edition'] in spec['editions'], 'Unknown reader correction edition')
        key = (row['edition'], *path)
        require(key not in seen, 'Duplicate reader correction')
        seen.add(key)
        towns.add(code)
        require(isinstance(row['original'], str) and isinstance(row['replacement'], str)
                and row['original'] != row['replacement']
                and digest(row['original']) == row['expected_sha256'], 'Invalid original reader text')
    require(towns == set(spec['towns']), 'Reader town scope changed')
    return spec


def load(root, manifest):
    spec = validate(json.loads((root / 'project/production-reader-corrections.json').read_text()))
    require(digest(spec) == manifest['reader_corrections_sha256'], 'Reader correction manifest identity changed')
    return spec


def value_at(payload, path):
    value = payload
    for part in path:
        value = value[part]
    return value


def apply(payload, edition, spec, reverse=False):
    """Reject any change outside approved text and its derived view bindings."""
    validate(spec)
    state = spec['editions'][edition]
    before_key, after_key = ('after_payload_sha256', 'before_payload_sha256') if reverse else (
        'before_payload_sha256', 'after_payload_sha256')
    require(digest(payload) == state[before_key], 'Stale reader correction input: ' + edition)
    result = copy.deepcopy(payload)
    edits = []
    mirrors = []
    for row in spec['changes']:
        if row['edition'] != edition:
            continue
        before, after = (row['replacement'], row['original']) if reverse else (row['original'], row['replacement'])
        require(value_at(payload, row['path']) == before, 'Stale approved reader field')
        edits.append(dict(edition=edition, code=row['code'], path=row['path'],
                          expected_sha256=digest(before), replacement=after))
        if row['path'][2:] == ['preview']:
            path = ['views', row['code'], 'profile', 'referent']
            require(value_at(payload, path) == before, 'Stale summary fallback')
            mirrors.append(dict(edition=edition, code=row['code'], path=path,
                                expected_sha256=digest(before), replacement=after))
    # Reuse the existing stale-field and protected-field correction mechanism.
    apply_copy_corrections(result, edition, dict(towns=spec['towns'], changes=edits + mirrors))
    require(digest(result) == state[after_key], 'Unlisted reader correction change: ' + edition)
    return result
