# Cincinnati HOPE VI dashboard

Open `index.html` in a browser (needs internet for map tiles and Leaflet).

- `data/notes.js`: shortlist and notes; edit and refresh.
- `reports/neighborhood_profiles.md`: printable profiles of all 33 metro candidate tracts and 50 Cincinnati neighborhoods.

Rebuild all data (from this folder):

    python3 scripts/01_fetch_boundaries.py      # SNA + 2010 tract boundaries
    python3 scripts/06_fetch_basemap.py         # vector base map: city limits, water, counties, interstates
    /usr/bin/python3 scripts/02_parcel_stats.py # Hamilton County parcels (needs numpy; caches data/raw/, ~2 min)
    python3 scripts/04_city_open_data.py        # crime, tax abatements, vacant registrations
    python3 scripts/03_build_data.py            # merge -> data/data.js
    python3 scripts/05_reports.py               # -> reports/neighborhood_profiles.md

## Policy materials

The op-ed, data graphic, appendix and cost and bond model that use this dashboard are in [`materials/`](materials/).
