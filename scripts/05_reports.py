"""Write reports/neighborhood_profiles.md: one profile per Cincinnati SNA neighborhood
and per HOPE VI candidate tract in the metro, from data/data.js."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.loads(open(os.path.join(HERE, '..', 'data', 'data.js')).read()[len('window.DATA = '):].rstrip().rstrip(';'))
T, S, C = D['tracts'], D['sna'], D['city']
OUT = os.path.join(HERE, '..', 'reports')
os.makedirs(OUT, exist_ok=True)

ok = lambda v: v is not None
pct = lambda v, d=0: f'{v * 100:.{d}f}%' if ok(v) else 'n/a'
money = lambda v: f'${v:,.0f}' if ok(v) else 'n/a'
big = lambda v: 'n/a' if not ok(v) else f'${v / 1e9:.2f}B' if v >= 1e9 else f'${v / 1e6:.1f}M' if v >= 1e6 else money(v)
num = lambda v: f'{v:,.0f}' if ok(v) else 'n/a'
rk = lambda v: f'{v * 100:.1f}' if ok(v) else 'n/a'
per1k = lambda n, pop: n / pop * 1000 if ok(n) and pop else None
dec = lambda v: f'{v:.1f}' if ok(v) else 'n/a'


def tract_no(i):
    s = i[5:]
    n, x = int(s[:4]), s[4:]
    return str(n) if x == '00' else f'{n}.{x}'


def share(p, k):
    return p[k] / p['parcels'] if p and p.get('parcels') else None


def housing_rows(p):
    cp = C['parcels']
    if not p:
        return ['| Housing data | not available outside Hamilton County | |']
    return [
        f"| Median single-family market value | {money(p['median_sf_value'])} | {money(cp['median_sf_value'])} |",
        f"| Median sale price, 1–3 family, 2023+ ({num(p['recent_sales_n'])} sales) | {money(p['median_sale_2023plus'])} | {money(cp['median_sale_2023plus'])} |",
        f"| Owner-occupied share, 1–3 family homes | {pct(p['owner_occ_share'])} | {pct(cp['owner_occ_share'])} |",
        f"| Parcels tax-delinquent | {pct(share(p, 'parcels_delinquent'), 1)} ({big(p['delinquent_taxes'])} owed) | {pct(share(cp, 'parcels_delinquent'), 1)} |",
        f"| Vacant residential lots | {pct(share(p, 'vacant_res_land'), 1)} ({num(p['vacant_res_land'])}) | {pct(share(cp, 'vacant_res_land'), 1)} |",
        f"| Total market value / annual taxes billed | {big(p['market_value'])} / {big(p['annual_taxes'])} | {big(cp['market_value'])} / {big(cp['annual_taxes'])} |",
        f"| Housing-authority parcels (class 645) | {num(p['cmha_parcels'])} ({big(p['cmha_value'])}) | {num(cp['cmha_parcels'])} |",
        f"| Apartment-building parcels | {num(p['apartment_parcels'])} | {num(cp['apartment_parcels'])} |",
    ]


def sna_md(s):
    o, p = s['open'], s['parcels']
    cands = ', '.join(f"tract {tract_no(i)}" for i in s['candidates']) or 'none'
    L = [f"### {s['name']}", '',
         f"SNA #{s['number']} · {num(s['acres'])} acres · {len(s['tracts'])} tracts · HOPE VI candidates: {cands}", '',
         '| Measure | Neighborhood | City |', '|---|---:|---:|',
         f"| Population / children | {num(s['pop'])} / {num(s['kids'])} | {num(C['pop'])} / {num(C['kids'])} |",
         f"| Poverty rate (2010–14 → 2019–23) | {pct(s['poverty_2010'])} → {pct(s['poverty'])} | {pct(C['poverty_2010'])} → {pct(C['poverty'])} |",
         f"| Upward mobility (p25 income rank) | {rk(s['mobility'])} | {rk(C['mobility'])} |",
         f"| Median household income (approx.) | {money(s['income'])} | {money(C['income'])} |",
         f"| Median rent (approx.) | {money(s['rent'])} | {money(C['rent'])} |",
         f"| Share Black | {pct(s['share_black'])} | {pct(C['share_black'])} |",
         *housing_rows(p),
         f"| Violent crimes per 1,000 (12 mo) | {dec(per1k(o.get('violent_12m'), s['pop']))} | {dec(per1k(C['open']['violent_12m'], C['pop']))} |",
         f"| Property crimes per 1,000 (12 mo) | {dec(per1k(o.get('property_12m'), s['pop']))} | {dec(per1k(C['open']['property_12m'], C['pop']))} |",
         f"| Residential tax abatements since 2020 (new construction) | {num(o.get('abatements_2020plus', 0))} ({num(o.get('abatements_new_2020plus', 0))}) | {num(C['open']['abatements_2020plus'])} |",
         f"| Open vacant/foreclosed registrations | {num(o.get('vacant_open', 0))} | {num(C['open']['vacant_open'])} |", '']
    return L


def tract_md(t):
    p = t.get('parcels')
    where = f"City of Cincinnati, {t['sna']}" if t['sna'] else f"Outside city ({(p or {}).get('tax_district') or t['city']}, {t['state']})"
    nb = ', '.join(f"{tract_no(n)} ({rk(T[n]['mobility'])})" for n in t.get('neighbors', []))
    L = [f"### Tract {tract_no(t['id'])} ({t['id']}): {t['sna'] or t['city']}", '', f"{where}", '',
         '| Measure | Tract | City |', '|---|---:|---:|',
         f"| Opportunity gap | {rk(t['gap'])} | |",
         f"| Upward mobility (p25) | {rk(t['mobility'])} | {rk(C['mobility'])} |",
         f"| Avg adult income rank, 10 nearest tracts | {rk(t['nbr_income'])} | |",
         f"| Population / children | {num(t['pop'])} / {num(t['kids'])} | |",
         f"| Poverty (2010–14 → 2019–23) | {pct(t['poverty_2010'])} → {pct(t['poverty'])} | {pct(C['poverty'])} |",
         f"| Median household income | {money(t['income'])} | {money(C['income'])} |",
         f"| Median rent | {money(t['rent'])} | {money(C['rent'])} |",
         f"| Share Black | {pct(t['share_black'])} | {pct(C['share_black'])} |",
         *housing_rows(p),
         f"| Violent crimes per 1,000 (12 mo) | {dec(per1k(t.get('violent_12m'), t['pop']))} | {dec(per1k(C['open']['violent_12m'], C['pop']))} |",
         '', f"10 nearest tracts (mobility): {nb}", '']
    return L


lines = ['# Cincinnati neighborhood profiles and HOPE VI candidate tracts', '',
         'Generated by `dashboard/scripts/05_reports.py`. Sources and method: see the dashboard Sources tab. '
         'Mobility and gap are income-rank percentiles ×100 (Opportunity Atlas via Chetty et al. 2026).', '',
         '## HOPE VI candidate tracts, Cincinnati metro', '']
for t in sorted((t for t in T.values() if t['selected']), key=lambda t: -t['gap']):
    lines += tract_md(t)
lines += ['## Cincinnati neighborhoods (SNA 2020)', '']
for s in sorted(S.values(), key=lambda s: s['name']):
    lines += sna_md(s)
open(os.path.join(OUT, 'neighborhood_profiles.md'), 'w').write('\n'.join(lines))
print('wrote', os.path.join(OUT, 'neighborhood_profiles.md'), len(lines), 'lines')
