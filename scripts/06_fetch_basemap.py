"""Vector base map for the dashboard, from US Census TIGERweb (current vintage):
states, counties, incorporated places (Cincinnati and neighbors), major water
(rivers, lakes) and interstates, clipped to the dashboard's extent.
Output: data/basemap.js (window.BASEMAP)
"""
import json, os, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
TW = 'https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/'
BBOX = '-84.95,38.88,-84.1,39.58'  # xmin,ymin,xmax,ymax (WGS84)


def q(layer, where='1=1', fields='NAME', offset=0.0005):
    params = {'where': where, 'outFields': fields, 'geometry': BBOX, 'geometryType': 'esriGeometryEnvelope',
              'inSR': 4326, 'spatialRel': 'esriSpatialRelIntersects', 'outSR': 4326,
              'geometryPrecision': 5, 'maxAllowableOffset': offset, 'f': 'geojson'}
    req = urllib.request.Request(TW + layer + '/query', data=urllib.parse.urlencode(params).encode())
    with urllib.request.urlopen(req, timeout=300) as r:
        g = json.load(r)
    assert not g.get('exceededTransferLimit'), layer
    print(layer, where[:60], len(g['features']))
    return g


out = {
    'states': q('tigerWMS_Current/MapServer/80', fields='NAME,STUSAB', offset=0.001),
    'counties': q('tigerWMS_Current/MapServer/82', fields='NAME,STATE', offset=0.0008),
    'places': q('tigerWMS_Current/MapServer/28', fields='GEOID,BASENAME,NAME,INTPTLAT,INTPTLON,AREALAND', offset=0.0003),
    # rivers and lakes larger than ~0.15 km² (drops ponds and retention basins)
    'water': q('Hydro/MapServer/1', where='AREAWATER > 150000', fields='NAME,AREAWATER', offset=0.0002),
    # major streams that read as boundaries in Cincinnati (Mill Creek valley, the Miamis, Licking River)
    'streams': q('Hydro/MapServer/0', where="NAME LIKE 'Mill Crk%' OR NAME LIKE '%Miami Riv%' OR NAME LIKE 'Licking Riv%' "
                 "OR NAME LIKE 'Ohio Riv%' OR NAME LIKE 'Banklick%' OR NAME LIKE 'Dry Fork%'", fields='NAME', offset=0.0002),
    'interstates': q('Transportation/MapServer/2', where="RTTYP='I'", fields='NAME,BASENAME', offset=0.0003),
}
for f in out['places']['features']:
    p = f['properties']
    f['properties'] = {'id': p['GEOID'], 'name': p['BASENAME'], 'lat': float(p['INTPTLAT']), 'lon': float(p['INTPTLON']),
                       'area': p['AREALAND']}
with open(os.path.join(DATA, 'basemap.js'), 'w') as fh:
    fh.write('window.BASEMAP = ')
    json.dump(out, fh, separators=(',', ':'))
    fh.write(';\n')
print('MB', os.path.getsize(os.path.join(DATA, 'basemap.js')) / 1e6)
