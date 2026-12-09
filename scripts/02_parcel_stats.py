"""Hamilton County Auditor parcels (via CAGIS) aggregated to:
  - each Cincinnati SNA neighborhood (2020 boundaries)
  - each HOPE VI candidate tract in Hamilton County
  - the City of Cincinnati tax district as a whole (benchmark)
and the housing-authority parcels (class 645 or CMHA-owned) as map polygons.

Step 1 downloads every parcel's attributes plus an approximate location (the
mean vertex of a heavily simplified outline) in pages of 1,000, cached to
data/raw/hamilton_parcels.csv. Step 2 assigns each parcel to an SNA / tract
by point-in-polygon locally. (Asking the server to clip by each polygon was
too slow.) Run with a Python that has numpy, e.g. /usr/bin/python3 on macOS.

Values are the Auditor's current market values; owner-occupancy uses the
owner-occupancy (2.5% rollback) credit flag RED_25_FLAG.
"""
import csv, json, os, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
RAW = os.path.join(DATA, 'raw')
ROOT = os.path.join(HERE, '..', '..')
URL = 'https://cagisonline.hamilton-co.org/arcgis/rest/services/HCE/Cadastral/MapServer/0/query'
FIELDS = ['OBJECTID', 'CLASS', 'MKT_TOTAL_VAL', 'ANNUAL_TAXES', 'DELQ_TAXES', 'FORECL_FLAG', 'RED_25_FLAG',
          'RENT_REG_FLAG', 'SALDAT', 'SALAMT', 'TAXDST_DIS', 'OWNNM1']
CITY = 'CINTI CORP-CINTI CSD'
PAGE = 1000


def post(params, tries=5):
    data = urllib.parse.urlencode(params).encode()
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(URL, data=data), timeout=90) as r:
                d = json.load(r)
            if 'error' in d:
                raise RuntimeError(d['error'])
            return d
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def page(lo):
    d = post({'where': f'OBJECTID > {lo} AND OBJECTID <= {lo + PAGE}', 'outFields': ','.join(FIELDS),
              'returnGeometry': 'true', 'maxAllowableOffset': 0.01, 'geometryPrecision': 5, 'outSR': 4326, 'f': 'json'})
    rows = []
    for f in d['features']:
        a = f['attributes']
        pts = [p for ring in (f.get('geometry') or {}).get('rings', []) for p in ring[:-1]] or \
              [p for ring in (f.get('geometry') or {}).get('rings', []) for p in ring]
        if pts:
            a['lon'] = round(sum(p[0] for p in pts) / len(pts), 5)
            a['lat'] = round(sum(p[1] for p in pts) / len(pts), 5)
        rows.append(a)
    return rows


def download():
    path = os.path.join(RAW, 'hamilton_parcels.csv')
    if os.path.exists(path):
        return path
    os.makedirs(RAW, exist_ok=True)
    mx = int(post({'where': '1=1', 'f': 'json', 'outStatistics': json.dumps(
        [{'statisticType': 'max', 'onStatisticField': 'OBJECTID', 'outStatisticFieldName': 'mx'}])})['features'][0]['attributes']['MX'])
    starts = list(range(0, mx, PAGE))
    n = 0
    with open(path + '.part', 'w', newline='') as fh, ThreadPoolExecutor(8) as ex:
        w = csv.DictWriter(fh, FIELDS + ['lon', 'lat'])
        w.writeheader()
        for i, rows in enumerate(ex.map(page, starts)):
            w.writerows(rows)
            n += len(rows)
            if i % 50 == 0:
                print(f'  page {i}/{len(starts)}  parcels {n:,}', flush=True)
    os.replace(path + '.part', path)
    print('downloaded', n, 'parcels')
    return path


def contains(geom, x, y):
    """Vectorized even-odd point-in-polygon for a GeoJSON (Multi)Polygon."""
    polys = [geom['coordinates']] if geom['type'] == 'Polygon' else geom['coordinates']
    out = np.zeros(len(x), bool)
    for poly in polys:
        ring0 = np.asarray(poly[0])
        bb = (x >= ring0[:, 0].min()) & (x <= ring0[:, 0].max()) & (y >= ring0[:, 1].min()) & (y <= ring0[:, 1].max())
        idx = np.nonzero(bb)[0]
        if not len(idx):
            continue
        px, py = x[idx], y[idx]
        inside = np.zeros(len(idx), bool)
        for ring in poly:
            r = np.asarray(ring)
            x1, y1, x2, y2 = r[:-1, 0], r[:-1, 1], r[1:, 0], r[1:, 1]
            for j in range(len(x1)):
                cross = (y1[j] > py) != (y2[j] > py)
                if cross.any():
                    xi = (x2[j] - x1[j]) * (py - y1[j]) / (y2[j] - y1[j] + 1e-300) + x1[j]
                    inside ^= cross & (px < xi)
        out[idx] |= inside
    return out


def fnum(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return np.nan


def main():
    path = download()
    rows = list(csv.DictReader(open(path)))
    print('loaded', len(rows))
    A = {k: np.array([fnum(r[k]) for r in rows]) for k in ['CLASS', 'MKT_TOTAL_VAL', 'ANNUAL_TAXES', 'DELQ_TAXES', 'SALDAT', 'SALAMT', 'lon', 'lat']}
    for k in ['FORECL_FLAG', 'RED_25_FLAG', 'RENT_REG_FLAG', 'TAXDST_DIS', 'OWNNM1']:
        A[k] = np.array([r[k] for r in rows], dtype=object)
    cls = np.nan_to_num(A['CLASS']).astype(int)
    res = np.isin(cls, [510, 520, 530])
    cmha = (cls == 645) | np.array([o.startswith('CINCINNATI METRO') for o in A['OWNNM1']])
    sale_cut = 1672531200000  # 2023-01-01 UTC, ms
    recent = res & (A['SALDAT'] >= sale_cut) & (A['SALAMT'] > 10000)
    s = lambda v: float(np.nansum(v))
    med = lambda v: float(np.nanmedian(v)) if np.isfinite(v).any() else None

    def profile(m):
        n_res = int((m & res).sum())
        juris = {}
        for d in A['TAXDST_DIS'][m]:
            if d:
                juris[d] = juris.get(d, 0) + 1
        return {
            'parcels': int(m.sum()),
            'market_value': s(A['MKT_TOTAL_VAL'][m]),
            'annual_taxes': s(A['ANNUAL_TAXES'][m]),
            'delinquent_taxes': s(A['DELQ_TAXES'][m]),
            'parcels_delinquent': int((m & (A['DELQ_TAXES'] > 0)).sum()),
            'parcels_foreclosure': int((m & (A['FORECL_FLAG'] == 'Y')).sum()),
            'res_1to3_family': n_res,
            'single_family': int((m & (cls == 510)).sum()),
            'condo_parcels': int((m & (cls == 550)).sum()),
            'apartment_parcels': int((m & (cls >= 401) & (cls <= 404)).sum()),
            'vacant_res_land': int((m & (cls == 500)).sum()),
            'cmha_parcels': int((m & cmha).sum()),
            'cmha_value': s(A['MKT_TOTAL_VAL'][m & cmha]),
            'exempt_parcels': int((m & (cls >= 600) & (cls < 700)).sum()),
            'owner_occ_share': float((m & res & (A['RED_25_FLAG'] == 'Y')).sum() / n_res) if n_res else None,
            'rental_registered_1to3': int((m & res & (A['RENT_REG_FLAG'] == 'Y')).sum()),
            'median_sf_value': med(np.where(m & (cls == 510) & (A['MKT_TOTAL_VAL'] > 0), A['MKT_TOTAL_VAL'], np.nan)),
            'recent_sales_n': int((m & recent).sum()),
            'median_sale_2023plus': med(np.where(m & recent, A['SALAMT'], np.nan)),
            'tax_district': max(juris, key=juris.get) if juris else None,
            'tax_districts': dict(sorted(juris.items(), key=lambda kv: -kv[1])[:6]),
        }

    x, y = A['lon'], A['lat']
    sna = json.load(open(os.path.join(DATA, 'sna_2020.geojson')))['features']
    tracts = {f['properties']['GEOID']: f['geometry'] for f in json.load(open(os.path.join(DATA, 'tracts_2010_metro.geojson')))['features']}
    cands = [r['tract_code_2010'] for r in csv.DictReader(open(os.path.join(
        ROOT, 'proposed_tracts', 'HOPEVI_Candidate_Neighborhoods_For_Connection_Based_Revitalization.csv')))
        if 'Cincinnati' in r['msa_name'] and r['tract_code_2010'].startswith('39061')]

    out = {'city': profile(A['TAXDST_DIS'] == CITY), 'sna': {}, 'tract': {}, 'tract_sna_weights': {}}
    sna_of = np.full(len(x), -1)
    for i, f in enumerate(sna):
        m = contains(f['geometry'], x, y)
        sna_of[m] = i
        out['sna'][f['properties']['SNA_NAME']] = profile(m)
    # Split each Hamilton County tract across SNAs by where its homes are:
    # share of the tract's residential parcels (1-3 family, condo, apartments) in each SNA.
    homes = res | (cls == 550) | ((cls >= 401) & (cls <= 404))
    for t, g in tracts.items():
        if not t.startswith('39061'):
            continue
        m = contains(g, x, y) & homes
        n = int(m.sum())
        if not n:
            continue
        ids, counts = np.unique(sna_of[m], return_counts=True)
        w = {sna[i]['properties']['SNA_NAME']: round(c / n, 4) for i, c in zip(ids, counts) if i >= 0 and c / n >= 0.02}
        if w:
            out['tract_sna_weights'][t] = w
    for t in cands:
        out['tract'][t] = profile(contains(tracts[t], x, y))
        print('tract', t, out['tract'][t]['parcels'], out['tract'][t]['tax_district'], 'cmha', out['tract'][t]['cmha_parcels'])
    print('SNA parcels total', sum(v['parcels'] for v in out['sna'].values()), 'city district', out['city']['parcels'])
    json.dump(out, open(os.path.join(DATA, 'parcel_profiles.json'), 'w'), indent=1)

    # housing-authority parcels with real outlines, for the map
    feats, lo = [], 0
    while True:
        d = post({'where': "CLASS=645 OR OWNNM1 LIKE 'CINCINNATI METRO%'",
                  'outFields': 'AUDPCLID,OWNNM1,ADDRNO,ADDRST,ADDRSF,CLASS,MKT_TOTAL_VAL,TAXDST_DIS,ACREDEED',
                  'orderByFields': 'OBJECTID', 'resultOffset': lo, 'resultRecordCount': 1000,
                  'outSR': 4326, 'geometryPrecision': 5, 'maxAllowableOffset': 0.00005, 'f': 'geojson'})
        feats += d['features']
        if len(d['features']) < 1000:
            break
        lo += 1000
    json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(DATA, 'cmha_parcels.geojson'), 'w'))
    print('housing-authority parcels', len(feats))


if __name__ == '__main__':
    main()
