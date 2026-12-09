"""Download boundary data for the dashboard.
- Cincinnati Statistical Neighborhood Approximations (SNA) 2020, from CAGIS
- 2010 census tracts for the Cincinnati metro core counties, from Census TIGERweb
  (candidate tracts in the HOPE VI paper are keyed on 2010 tract codes)
"""
import json, os, urllib.parse, urllib.request
OUT = os.path.join(os.path.dirname(__file__), '..', 'data')

def get(url, params):
    data = urllib.parse.urlencode(params).encode()
    with urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=180) as r:
        return json.load(r)

SNA = 'https://cagisonline.hamilton-co.org/arcgis/rest/services/CINC_PLANNING/Cincinnati_Neighborhoods/MapServer/0/query'
g = get(SNA, {'where': '1=1', 'outFields': 'SNA_NAME,SNA_NUMBER,ACRES', 'outSR': 4326, 'geometryPrecision': 5, 'f': 'geojson'})
json.dump(g, open(os.path.join(OUT, 'sna_2020.geojson'), 'w'))
print('SNA', len(g['features']))

TR = 'https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/tigerWMS_Census2010/MapServer/14/query'
COUNTIES = [('39', '061'), ('39', '017'), ('39', '025'), ('39', '165'), ('21', '117'), ('21', '037'), ('21', '015')]
feats = []
for st, co in COUNTIES:
    g = get(TR, {'where': f"STATE='{st}' AND COUNTY='{co}'", 'outFields': 'GEOID,BASENAME', 'outSR': 4326,
                 'geometryPrecision': 5, 'maxAllowableOffset': 0.0002, 'f': 'geojson'})
    assert not g.get('exceededTransferLimit'), (st, co)
    print(st + co, len(g['features']))
    feats += g['features']
json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(OUT, 'tracts_2010_metro.geojson'), 'w'))
