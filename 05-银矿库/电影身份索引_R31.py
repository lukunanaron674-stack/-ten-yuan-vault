"""R31a: deterministic candidate blocks; no probabilistic identity approval.
Design reference: Splink README and splink/internals/blocking.py (MIT).
Coverage remains a separate R31b gate. A caller boolean is not proof.
"""
import re
import unicodedata
from collections import defaultdict


def norm(s):
    return re.sub(r'[^\w]', '', unicodedata.normalize('NFKC', s).casefold()).replace('_', '') if isinstance(s, str) else ''


def aliases(r):
    values = r.get('aliases') or []
    if isinstance(values, str):
        values = [values]
    values = list(values) + [r.get(k) for k in ('canonical_title', 'original_title', 'title')]
    return {v for s in values if (v := norm(s))}


def keys(r):
    result = {('title', a) for a in aliases(r)}
    if isinstance(r.get('external_id'), str) and r['external_id'].strip():
        result.add(('external_id', r['external_id'].strip()))
    return result


def inspect(candidate, records):
    blocks = defaultdict(set)
    records = list(records)
    for i, record in enumerate(records):
        for key in keys(record):
            blocks[key].add(i)
    query = keys(candidate)
    if not query:
        return 'BLOCKED_EMPTY_IDENTITY', []
    indices = set().union(*(blocks.get(k, set()) for k in query))
    matched = [records[i] for i in sorted(indices)]
    evidence = []
    for r in matched:
        conflicts = [k for k in ('year', 'medium', 'edition', 'external_id')
                     if candidate.get(k) and r.get(k) and candidate[k] != r[k]]
        evidence.append({'path': r.get('source_path'), 'matched_keys': sorted(query & keys(r)),
                         'conflicts': conflicts, 'legacy_conflict': bool(r.get('conflict')),
                         'prior_verified': bool(r.get('body_verified') and r.get('prior_analysis'))})
    if any(e['legacy_conflict'] for e in evidence):
        verdict = 'BLOCKED_LEGACY_IDENTITY_CONFLICT'
    elif any(e['conflicts'] for e in evidence):
        verdict = 'BLOCKED_VERSION_CONFLICT'
    elif any(e['prior_verified'] for e in evidence):
        verdict = 'EXCLUDED_PREVIOUSLY_ANALYZED'
    else:
        verdict = 'ARCHIVE_PENDING'
    return verdict, evidence


def classify(candidate, records, archive_complete=False):
    # Legacy argument retained for compatibility, deliberately cannot grant PASS.
    return inspect(candidate, records)[0]


def selftest():
    c = {'aliases': ['Perfect Days'], 'year': 2023}
    v = dict(c, body_verified=True, prior_analysis=True)
    b = dict(c, conflict=True)
    tests = [
        classify(c, [v]) == 'EXCLUDED_PREVIOUSLY_ANALYZED',
        classify(c, [v,b]) == classify(c, [b,v]) == 'BLOCKED_LEGACY_IDENTITY_CONFLICT',
        classify(c, [dict(c, year=2024)]) == 'BLOCKED_VERSION_CONFLICT',
        classify(c, []) == 'ARCHIVE_PENDING',
        classify(c, [], True) == 'ARCHIVE_PENDING',
        classify({'aliases':['!!!']}, [], True) == 'BLOCKED_EMPTY_IDENTITY',
        classify(dict(c, external_id='imdb:id1'), [dict(v, aliases=['別名'], external_id='imdb:id1')]) == 'EXCLUDED_PREVIOUSLY_ANALYZED',
        classify(c, [dict(c)]) == 'ARCHIVE_PENDING',
        classify({'external_id':'imdb:id1'}, [dict(v, external_id='imdb:id1')]) == 'EXCLUDED_PREVIOUSLY_ANALYZED',
        classify({'original_title':'Perfect Days', 'year':2023}, [v]) == 'EXCLUDED_PREVIOUSLY_ANALYZED',
        classify({'aliases':None}, []) == 'BLOCKED_EMPTY_IDENTITY',
        classify({'aliases':'Perfect Days'}, [v]) == 'EXCLUDED_PREVIOUSLY_ANALYZED',
        classify(dict(c, external_id='imdb:id2'), [dict(v, external_id='imdb:id1')]) == 'BLOCKED_VERSION_CONFLICT',
        len(inspect(dict(c, external_id='imdb:id1'), [dict(v, external_id='imdb:id1')])[1]) == 1,
        classify({'external_id':'   '}, []) == 'BLOCKED_EMPTY_IDENTITY',
    ]
    for i, passed in enumerate(tests, 1):
        assert passed, f'R31a regression {i} failed'
    print(f'{len(tests)} regression assertions passed; synthetic fixtures only')


if __name__ == '__main__':
    selftest()
