"""Tables for the appendix: the 33 Cincinnati-area candidate tracts and Winton Hills' comparison tracts.

Standard library only. Run from anywhere:
    python3 appendix/make_tables.py
Reads dashboard/data/data.js (built by dashboard/scripts/03_build_data.py from the Chetty et al. 2026
candidate file, ACS 2019-23 and Hamilton County Auditor parcels) and writes appendix/tables.json.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'dashboard', 'data', 'data.js')
D = json.loads(open(DATA).read()[len('window.DATA = '):-2])
T = D['tracts']
W = '39061008000'

NAMES = {'39061022700': 'Lincoln Heights (village)', '39061025700': 'Elmwood Place (village)',
         '39061022200': 'Finneytown (Springfield Twp.)'}  # tracts the candidate file labels only "Cincinnati"


def name(t):
    if t['id'] in NAMES:
        return NAMES[t['id']]
    if t['sna']:
        return t['sna']
    if t['city'] == 'Cincinnati':      # Opportunity Atlas labels by postal city; no city SNA => outside the city
        return 'Hamilton Co., outside city'
    if t['id'].startswith('39017'):    # Butler County, Ohio
        return t['city'] + ' (Butler Co.)'
    return t['city']


def tract_no(gid):
    n = int(gid[5:])
    return f"{n // 100}" + (f".{n % 100:02d}" if n % 100 else '')


def row(t):
    return {
        'tract': tract_no(t['id']), 'geoid': t['id'], 'name': name(t), 'state': t['state'],
        'in_city': bool(t['sna']), 'mobility': round(t['mobility'] * 100, 1),
        'nbr': round(t['nbr_income'] * 100, 1), 'gap': round(t['gap'] * 100, 1),
        'kids': int(t['kids']), 'poverty': round(t['poverty'] * 100), 'poverty_2010': round(t['poverty_2010'] * 100),
        'income': int(t['income']), 'cmha_parcels': (t.get('parcels') or {}).get('cmha_parcels'),
    }


cands = sorted((t for t in T.values() if t['selected']), key=lambda t: -t['gap'])
rows = [dict(row(t), gap_rank=i) for i, t in enumerate(cands, 1)]
mob_rank = {r['geoid']: i for i, r in enumerate(sorted(rows, key=lambda r: r['mobility']), 1)}
for r in rows:
    r['mobility_rank'] = mob_rank[r['geoid']]

neighbors = [row(T[g]) for g in T[W]['neighbors']]
out = {
    'candidates': rows,
    'winton_hills': row(T[W]),
    'neighbors': neighbors,
    'summary': {
        'n_candidates': len(rows),
        'n_in_city': sum(r['in_city'] for r in rows),
        'wh_gap_rank': next(r['gap_rank'] for r in rows if r['geoid'] == W),
        'wh_mobility_rank': mob_rank[W],
        'max_kids_in_city': max(r['kids'] for r in rows if r['in_city']),
        'nbr_mean_income': round(sum(r['income'] for r in neighbors) / len(neighbors)),
    },
}
json.dump(out, open(os.path.join(HERE, 'tables.json'), 'w'), indent=1)
print(json.dumps(out['summary'], indent=1))
