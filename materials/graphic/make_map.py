"""Map panel for the op-ed graphic: Winton Hills (tract 80) and its 10 comparison tracts.

Run with /usr/bin/python3 (needs matplotlib). Writes graphic/map.png, which graphic.typ places
beside the chart. Data: dashboard/data (tract values from the Chetty et al. 2026 candidate file and
ACS 2019-23 as packaged in data.js; 2010 tract and place boundaries from Census TIGER).
"""
import json, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as P, Patch
from matplotlib.lines import Line2D
from matplotlib import font_manager as fm

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'dashboard', 'data')
PROXIMA = ('/System/Library/AssetsV2/com_apple_MobileAsset_Font8/'
           'f176934755dc63066ca27be1d95f5a88979424d1.asset/AssetData/ProximaNova.ttc')
if os.path.exists(PROXIMA):
    fm.fontManager.addfont(PROXIMA)
    plt.rcParams['font.family'] = 'Proxima Nova'

# City of Cincinnati web palette (cincinnati-oh.gov site-new.css)
NAVY, ORANGE, INK = '#00457c', '#fb7120', '#1d2733'
# Sequential (one hue, light -> dark) for neighbor median household income
BINS = [(0, 45000, '#d5e1ec', r'Under \$45k'), (45000, 60000, '#8eadcb', r'\$45k–\$60k'),
        (60000, 1e9, '#33689a', r'Over \$60k')]

D = json.loads(open(os.path.join(DATA, 'data.js')).read()[len('window.DATA = '):-2])
T = D['tracts']
tg = json.load(open(os.path.join(DATA, 'tracts_2010_metro.geojson')))
geo = {f['properties']['GEOID']: f['geometry'] for f in tg['features']}
bm = open(os.path.join(DATA, 'basemap.js')).read()
BM = json.loads(bm[bm.index('{'):bm.rindex('}') + 1])
place = {}
for f in BM['places']['features']:
    place.setdefault(f['properties']['name'], f['geometry'])

W = '39061008000'
NB = T[W]['neighbors']
OUT = {'39061025700', '39061022200', '39061025800'}  # outside the City of Cincinnati
LAB = {'39061025700': 'Elmwood Place', '39061008100': 'College Hill', '39061022200': 'Finneytown',
       '39061007300': 'Spring Grove\nVillage', '39061006100': 'Carthage', '39061025800': 'St. Bernard',
       '39061011100': 'College Hill', '39061007500': 'Northside', '39061006400': 'Bond Hill',
       '39061008201': 'College Hill'}
OFF = json.load(open(os.path.join(HERE, '..', 'winton_hills_brief', 'label_offsets.json')))


def polys(g):
    return [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']


def outer(g):
    return [p[0] for p in polys(g)]


def allrings(g):
    return [r for p in polys(g) for r in p]


def cen(g):
    pts = [p for r in outer(g) for p in r]
    return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)


def fill(v):
    return next(c for lo, hi, c, _ in BINS if lo <= v < hi)


fig, ax = plt.subplots(figsize=(6.4, 6.6))
fig.patch.set_alpha(0)
ax.set_facecolor('white')
for gid, g in geo.items():
    for r in outer(g):
        ax.add_patch(P(r, closed=True, fc='#f1f1ef', ec='#e0dfdb', lw=0.4))
for f in BM['interstates']['features']:
    g = f['geometry']
    for ln in ([g['coordinates']] if g['type'] == 'LineString' else g['coordinates']):
        ax.plot([p[0] for p in ln], [p[1] for p in ln], color='#c9c6bf', lw=1.4, zorder=1.5)
for gid in NB:
    for r in outer(geo[gid]):
        ax.add_patch(P(r, closed=True, fc=fill(T[gid]['income']), ec='white', lw=1.6, zorder=2))
for r in outer(geo[W]):
    ax.add_patch(P(r, closed=True, fc=ORANGE, ec='white', lw=1.6, zorder=2))
for r in allrings(place['Cincinnati']):
    ax.plot([p[0] for p in r], [p[1] for p in r], color=INK, lw=2.2, zorder=4, solid_joinstyle='round')

for gid in NB + [W]:
    t = T[gid]
    x, y = cen(geo[gid])
    dx, dy = OFF.get(gid, (0, 0))
    if gid == W:
        ax.text(x, y + 0.001, 'WINTON\nHILLS', ha='center', va='center', fontsize=12.5, color='white',
                linespacing=0.95, zorder=8, fontweight='bold')
        ax.text(x, y - 0.0062, f"\\${t['income']/1000:.0f}k", ha='center', va='center', fontsize=10.5,
                color='white', zorder=8)
        continue
    if abs(dx) + abs(dy) > 0.008:
        ax.plot([x, x + dx], [y, y + dy], color='#5b6672', lw=0.6, zorder=7)
    name = LAB[gid] + ('*' if gid in OUT else '')
    ax.text(x + dx, y + dy, f"{name}\n\\${t['income']/1000:.0f}k", ha='center', va='center', fontsize=8.4,
            color=INK, linespacing=1.0, zorder=8,
            bbox=dict(fc='white', ec='none', alpha=0.88, boxstyle='round,pad=0.22'))

xs = [p[0] for gid in NB + [W] for r in outer(geo[gid]) for p in r]
ys = [p[1] for gid in NB + [W] for r in outer(geo[gid]) for p in r]
ax.set_xlim(min(xs) - .012, max(xs) + .014)
ax.set_ylim(min(ys) - .004, max(ys) + .012)
ax.set_aspect(1 / 0.775)
ax.set_xticks([]); ax.set_yticks([])
for sp in ax.spines.values():
    sp.set_visible(False)

inc = ax.legend(handles=[Patch(fc=c, label=l) for _, _, c, l in BINS],
                title='Neighbor median household income, 2019–23', loc='upper left', bbox_to_anchor=(0.0, 0.0),
                ncol=3, fontsize=8.8, title_fontsize=8.8, frameon=False, handlelength=1.4, columnspacing=1.2,
                alignment='left')
ax.add_artist(inc)
ax.legend(handles=[Patch(fc=ORANGE, label='Winton Hills'),
                   Line2D([], [], color=INK, lw=2.2, label='Cincinnati city limit')],
          loc='upper left', bbox_to_anchor=(0.0, -0.105), ncol=2, fontsize=8.8, frameon=False,
          handlelength=1.4, columnspacing=1.2)
fig.savefig(os.path.join(HERE, 'map.png'), dpi=300, bbox_inches='tight', pad_inches=0.02,
            transparent=True)
print('wrote map.png')
