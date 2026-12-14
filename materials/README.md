# Winton Hills HOPE VI recommendation: materials

Final materials recommending a $34.2M local bond to redevelop CMHA's Findlater Gardens and Winton Terrace in Winton Hills, Cincinnati, as a mixed-income neighborhood. Coursework, Brown University, December 2026. The candidate neighborhoods come from Chetty, Diamond, Foster, Katz, Porter, Staiger and Tach (2026), *Creating High-Opportunity Neighborhoods: Evidence from the HOPE VI Program*.

| File | What it is |
|---|---|
| `policy_memo_winton_hills_mcallister.pdf` | Policy memo (1,000 words) to the Mayor of Cincinnati |
| `oped_winton_hills_mcallister.pdf` | Op-ed (800 words) |
| `data_graphic_winton_hills_mcallister.pdf` / `.png` | Data graphic published with the op-ed |
| `appendix_winton_hills_mcallister.pdf` | Appendix: sources, methods, cost and bond model, code |
| `technical/cost_bond_model.py` | Local investment estimate (CPI-adjusted HOPE VI costs, 4% 30-year bond, millage and General Fund share). Standard library only. Outputs in `technical/outputs/`. |
| `technical/data/` | CPI-U (BLS), historical HOPE VI site costs, Cincinnati FY27 General Fund by agency |
| `technical/research_inputs.md` | Research notes: CPI, budget, tax base, Choice Neighborhoods |
| `memo/`, `appendix/`, `graphic/`, `oped/` | Typst sources and scripts that build the documents and the map panel |

The interactive dashboard and its data pipeline are in the repository root (`index.html`, `scripts/`, `data/`).

The build scripts were written for the original project folder, where the dashboard sat in `dashboard/` beside these folders, and they use a local macOS font path. The model runs as is: `python3 technical/cost_bond_model.py`.

The skyline banner photo used in the memo and op-ed (from the City of Cincinnati website) is not included in this repository, so the memo and op-ed need it in `memo/assets/` to rebuild.
