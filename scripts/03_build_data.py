"""Merge tract data (HOPE VI paper replication files), boundaries and parcel
profiles into dashboard/data/data.js (loaded by index.html as window.DATA).

Tract -> SNA assignment uses the tract centroid (lat/lon from the paper's file).
SNA-level census figures are population-weighted averages of tract values, so
"median income" for an SNA is an approximation (weighted mean of tract medians).
"""
import csv, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
ROOT = os.path.join(HERE, '..', '..')
ALL = os.path.join(ROOT, 'proposed_tracts', 'optional', 'HOPEVI_All_Candidate_Neighborhoods.csv')


def num(s):
    s = (s or '').replace(',', '').replace('$', '').replace('%', '').strip()
    if s == '':
        return None
    try:
        return float(s)
    except ValueError:
        return None


def pct(s):
    v = num(s)
    return None if v is None else v / 100


def pip(x, y, geom):
    polys = [geom['coordinates']] if geom['type'] == 'Polygon' else geom['coordinates']
    for poly in polys:
        inside = False
        for ring in poly:  # even-odd over all rings handles holes
            n = len(ring)
            for i in range(n):
                x1, y1 = ring[i]
                x2, y2 = ring[(i + 1) % n]
                if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                    inside = not inside
        if inside:
            return True
    return False


def miles(a, b):
    lat1, lon1, lat2, lon2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 3958.8 * 2 * math.asin(math.sqrt(h))


def main():
    tracts_geo = json.load(open(os.path.join(DATA, 'tracts_2010_metro.geojson')))
    sna = json.load(open(os.path.join(DATA, 'sna_2020.geojson')))
    parcels = json.load(open(os.path.join(DATA, 'parcel_profiles.json')))
    cmha = json.load(open(os.path.join(DATA, 'cmha_parcels.geojson')))
    opendata = json.load(open(os.path.join(DATA, 'city_open_data.json')))
    geoids = {f['properties']['GEOID'] for f in tracts_geo['features']}

    rows = {}
    for r in csv.DictReader(open(ALL)):
        if r['tract_code_2010'] not in geoids:
            continue
        rows[r['tract_code_2010']] = {
            'id': r['tract_code_2010'], 'city': r['city'], 'nbhd': r['neighborhood'], 'state': r['state'],
            'lat': num(r['lat']), 'lon': num(r['lon']), 'land_area': num(r['land_area']),
            'mobility': num(r['upward_mobility']), 'nbr_income': num(r['adult_income_nearest_10_tracts']),
            'gap': num(r['opportunity_gap']), 'pop': num(r['total_pop_2020']), 'kids': num(r['child_pop_2020']),
            'share_white': pct(r['share_white_2020']), 'share_black': pct(r['share_black_2020']),
            'share_kids': pct(r['share_children_2020']), 'poverty': pct(r['poverty_rate_2020']),
            'income': num(r['median_household_income_2020']), 'rent': num(r['median_rent_2020']),
            'pop_2010': num(r['total_pop_2010']), 'poverty_2010': pct(r['poverty_rate_2010']),
            'income_2010': num(r['median_household_income_2010']), 'rent_2010': num(r['median_rent_2010']),
            'disadv': r['flag_residential_disadvantaged'] == '1', 'selected': r['flag_selected'] == '1',
            'sna': None,
        }

    # tract -> SNA weights: share of the tract's homes (residential parcels) in each SNA
    W = parcels['tract_sna_weights']
    for t in rows.values():
        w = W.get(t['id'], {})
        t['sna_weights'] = w
        if w:
            name, share = max(w.items(), key=lambda kv: kv[1])
            if share >= 0.5:  # tract mostly inside this neighborhood (so inside the city)
                t['sna'] = name

    # 10 nearest tracts within 5 miles (the paper's comparison set), from tracts with mobility data
    pool = [t for t in rows.values() if t['lat'] is not None and t['mobility'] is not None]
    for t in rows.values():
        if not t['selected']:
            continue
        d = sorted(((miles((t['lat'], t['lon']), (o['lat'], o['lon'])), o['id']) for o in pool if o['id'] != t['id']))
        t['neighbors'] = [i for dist, i in d if dist <= 5][:10]
        t['parcels'] = parcels['tract'].get(t['id'])
        t['violent_12m'] = opendata['tract'].get(t['id'], {}).get('violent_12m', 0) if t['sna'] else None

    def wavg(ts, key, w):
        # ts: list of (tract, share of tract in area)
        s = sum(t[w] * a for t, a in ts if t[key] is not None and t[w])
        return sum(t[key] * t[w] * a for t, a in ts if t[key] is not None and t[w]) / s if s else None

    def summary(ts):
        return {'pop': sum((t['pop'] or 0) * a for t, a in ts), 'kids': sum((t['kids'] or 0) * a for t, a in ts),
                'poverty': wavg(ts, 'poverty', 'pop'), 'poverty_2010': wavg(ts, 'poverty_2010', 'pop_2010'),
                'income': wavg(ts, 'income', 'pop'), 'rent': wavg(ts, 'rent', 'pop'),
                'share_black': wavg(ts, 'share_black', 'pop'), 'mobility': wavg(ts, 'mobility', 'kids')}

    sna_out = {}
    for f in sna['features']:
        name = f['properties']['SNA_NAME']
        ts = [(t, t['sna_weights'][name]) for t in rows.values() if name in t['sna_weights']]
        sna_out[name] = {
            'name': name, 'number': f['properties']['SNA_NUMBER'], 'acres': f['properties']['ACRES'],
            'tracts': [t['id'] for t, a in sorted(ts, key=lambda ta: -ta[1]) if a >= 0.1],
            'tract_shares': {t['id']: a for t, a in ts},
            'candidates': [t['id'] for t, a in ts if t['selected'] and a >= 0.25],
            **summary(ts),
            'parcels': parcels['sna'].get(name),
            'open': opendata['sna'].get(name, {}),
        }

    city_ts = [(t, sum(t['sna_weights'].values())) for t in rows.values() if t['sna_weights']]
    city = {**summary(city_ts),
            'parcels': parcels['city'],
            'open': {k: sum(v.get(k, 0) for v in opendata['sna'].values()) for k in
                     ('violent_12m', 'property_12m', 'abatements_2020plus', 'abatements_new_2020plus', 'vacant_open')},
            'open_period': opendata['period']}

    for f in tracts_geo['features']:
        f['properties'] = {'id': f['properties']['GEOID']}
    for f in cmha['features']:
        p = f['properties']
        f['properties'] = {'addr': ' '.join(str(x) for x in (p.get('ADDRNO'), p.get('ADDRST'), p.get('ADDRSF')) if x),
                           'owner': p.get('OWNNM1'), 'cls': p.get('CLASS'), 'val': p.get('MKT_TOTAL_VAL'),
                           'dist': p.get('TAXDST_DIS'), 'acres': p.get('ACREDEED'), 'pid': p.get('AUDPCLID')}

    out = {'tracts': rows, 'sna': sna_out, 'city': city, 'geo': {'tracts': tracts_geo, 'sna': sna, 'cmha': cmha}}
    with open(os.path.join(DATA, 'data.js'), 'w') as fh:
        fh.write('window.DATA = ')
        json.dump(out, fh, separators=(',', ':'))
        fh.write(';\n')
    print('tracts', len(rows), 'selected', sum(t['selected'] for t in rows.values()),
          'in city SNAs', len(city_ts), 'city pop', round(city['pop']), 'size MB', os.path.getsize(os.path.join(DATA, 'data.js')) / 1e6)


if __name__ == '__main__':
    main()
