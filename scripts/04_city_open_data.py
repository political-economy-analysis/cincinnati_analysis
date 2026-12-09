"""City of Cincinnati open data (data.cincinnati-oh.gov), summarized by SNA neighborhood:
  - CPD reported crime, last 12 months (t9kw-3jfx), violent and property, by SNA
    (violent crimes also located to HOPE VI candidate tracts via lat/lon)
  - Residential tax abatements (CRA) applied for since 2020 (6ck4-ukva): a signal of private reinvestment
  - Vacant & foreclosed property registrations still open (w3jp-dfxy)
Output: data/city_open_data.json
"""
import datetime as dt, json, os, sys, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importlib import import_module
pip = import_module('03_build_data').pip

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
API = 'https://data.cincinnati-oh.gov/resource/{}.json?'


def soql(ds, **params):
    params.setdefault('$limit', 50000)
    url = API.format(ds) + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=300) as r:
        return json.load(r)


def main():
    end = dt.date.today()
    start = end - dt.timedelta(days=365)
    sna = json.load(open(os.path.join(DATA, 'sna_2020.geojson')))['features']
    tracts = json.load(open(os.path.join(DATA, 'tracts_2010_metro.geojson')))['features']

    def which_sna(lat, lon):
        for f in sna:
            if pip(lon, lat, f['geometry']):
                return f['properties']['SNA_NAME']

    out = {'period': [str(start), str(end)], 'sna': {f['properties']['SNA_NAME']: {} for f in sna}, 'tract': {}}

    rows = soql('t9kw-3jfx', **{'$select': 'snaneighborhood,starscategorytype,count(*) as n',
                                 '$where': f"eventdate >= '{start}T00:00:00'",
                                 '$group': 'snaneighborhood,starscategorytype'})
    unmatched = 0
    for r in rows:
        key = {'Violent Crime': 'violent_12m', 'Property Crime': 'property_12m'}.get(r['starscategorytype'])
        if not key:
            continue
        if r.get('snaneighborhood') in out['sna']:
            out['sna'][r['snaneighborhood']][key] = int(r['n'])
        else:
            unmatched += int(r['n'])
    out['crime_unmatched'] = unmatched

    # violent crime points -> candidate tracts (only tracts inside the city have CPD data)
    pts = soql('t9kw-3jfx', **{'$select': 'lat_x,lon_x', '$where':
               f"eventdate >= '{start}T00:00:00' AND starscategorytype='Violent Crime' AND lat_x IS NOT NULL"})
    for f in tracts:
        if not f['properties']['GEOID'].startswith('39061'):
            continue
        n = sum(1 for p in pts if pip(float(p['lon_x']), float(p['lat_x']), f['geometry']))
        if n:
            out['tract'][f['properties']['GEOID']] = {'violent_12m': n}

    ab = soql('6ck4-ukva', **{'$select': 'latitude,longitude,construction_type',
                              '$where': "application_date >= '2020-01-01T00:00:00' AND latitude IS NOT NULL"})
    for r in ab:
        s = which_sna(float(r['latitude']), float(r['longitude']))
        if s:
            d = out['sna'][s]
            d['abatements_2020plus'] = d.get('abatements_2020plus', 0) + 1
            if (r.get('construction_type') or '').upper().startswith('NEW'):
                d['abatements_new_2020plus'] = d.get('abatements_new_2020plus', 0) + 1

    vac = soql('w3jp-dfxy', **{'$select': 'latitude,longitude', '$where': "status_class != 'CLOS' AND latitude IS NOT NULL"})
    for r in vac:
        s = which_sna(float(r['latitude']), float(r['longitude']))
        if s:
            out['sna'][s]['vacant_open'] = out['sna'][s].get('vacant_open', 0) + 1

    json.dump(out, open(os.path.join(DATA, 'city_open_data.json'), 'w'), indent=1)
    print('violent pts', len(pts), 'abatements', len(ab), 'vacant open', len(vac), 'crime unmatched', unmatched)


if __name__ == '__main__':
    main()
