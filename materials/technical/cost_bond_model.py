"""Winton Hills HOPE VI-style redevelopment: local investment, bond payment and offsets.

Appendix code for the policy memo. Standard library only. Run from anywhere:
    python3 technical/cost_bond_model.py
Writes technical/outputs/results.md and results.json.

Inputs (see technical/research_inputs.md for sources):
  - CPI-U annual averages and 2026 monthly values, BLS (data/cpi_u_bls.csv)
  - HOPE VI Revitalization grants as originally awarded, 260 developments (data/hopevi_sites.csv,
    parsed from hopevi_resources/HopeVI_SiteList.pdf)
  - Cost per revitalized unit from Chetty et al. (2026): $168,200 public / $310,800 total, 2022 dollars
  - City of Cincinnati Approved FY2027 Budget Update: earnings tax, property tax, General Fund
"""
import csv, json, os, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
DATA, OUT = os.path.join(HERE, 'data'), os.path.join(HERE, 'outputs')

# ---------------- assumptions ----------------
UNITS = {  # scope: CMHA family units in tract 80 (ProPublica/HUD unit counts)
    'Findlater Gardens': 649,
    'Winton Terrace': 608,
}
SCENARIOS = {  # sensitivity on scope
    'All units, both complexes': 649 + 608,
    'Both complexes excluding Winton Terrace Phase I (main case)': 649 + 608 - 185,  # Phase I (185 units) already financed
    'Findlater + Winton Terrace units not yet in a filed phase (608-402=206)': 649 + 206,
    'Findlater Gardens only': 649,
}
MAIN = 'Both complexes excluding Winton Terrace Phase I (main case)'
COST_PUBLIC_2022 = 168_200    # public funds per revitalized unit, 2022 $ (Chetty et al. 2026)
COST_TOTAL_2022 = 310_800     # incl. private developer investment, 2022 $
FED_PER_LOCAL = 5             # $1 local unlocks $5 federal  -> local share = 1/6 of public funds
RATE, YEARS = 0.04, 30        # bond terms set by the assignment
N_DEVELOPMENTS = 2            # Winton Terrace and Findlater Gardens (HOPE VI awarded grants per development)

# City of Cincinnati, Approved FY2027 Budget Update
GF_TOTAL = 624.3e6            # General Fund revenue & transfers in
GF_PUBLIC_SAFETY = 385.6e6
EARNINGS_TAX_GF = 393.5e6     # General Fund share = 1.55 percentage points of the 1.8% earnings tax
EARNINGS_TAX_GF_PTS = 1.55
PROPERTY_TAX_GF = 50.0e6      # 6.1 operating mills
PROPERTY_MILLS = 6.1
ASSESSMENT_RATIO = 0.35       # Ohio assesses real property at 35% of market value

# ---------------- inputs ----------------
cpi = {}
with open(os.path.join(DATA, 'cpi_u_bls.csv')) as fh:
    for r in csv.DictReader(fh):
        months = [float(r[f'm{i:02d}']) for i in range(1, 13) if r[f'm{i:02d}']]
        cpi[int(r['year'])] = {'annual': float(r['annual_avg_bls']) if r['annual_avg_bls'] else None, 'months': months}
CPI_2026 = statistics.mean(cpi[2026]['months'])        # Jan-Oct 2026 average (latest available)
CPI_OCT_2026 = cpi[2026]['months'][-1]
def to_2026(amount, year):
    return amount * CPI_2026 / cpi[year]['annual']

sites = list(csv.DictReader(open(os.path.join(DATA, 'hopevi_sites.csv'))))
for s in sites:
    s['award'] = float(s['award_musd']) * 1e6
    s['award_2026'] = to_2026(s['award'], int(s['fy']))


def annual_payment(principal, r=RATE, n=YEARS):
    return principal * r / (1 - (1 + r) ** -n)


def offsets(payment):
    per_pt = EARNINGS_TAX_GF / (EARNINGS_TAX_GF_PTS * 100)         # $ per 0.01 percentage point
    per_mill = PROPERTY_TAX_GF / PROPERTY_MILLS
    mills = payment / per_mill
    return {
        'earnings_tax_increase_pct_points': payment / per_pt / 100,
        'property_tax_mills': mills,
        'property_tax_per_100k_home': mills / 1000 * 100_000 * ASSESSMENT_RATIO,
        'share_of_general_fund': payment / GF_TOTAL,
        'cut_share_non_public_safety_gf': payment / (GF_TOTAL - GF_PUBLIC_SAFETY),
    }


def size(local):
    pay = annual_payment(local)
    return {'local_bond': local, 'federal_match': local * FED_PER_LOCAL, 'annual_payment': pay,
            'total_repaid_30y': pay * YEARS, 'interest_30y': pay * YEARS - local, **offsets(pay)}


# ---------------- method A: per revitalized unit (recommended) ----------------
cost_pub_2026 = to_2026(COST_PUBLIC_2022, 2022)
cost_tot_2026 = to_2026(COST_TOTAL_2022, 2022)
A = {}
for name, units in SCENARIOS.items():
    public = units * cost_pub_2026
    A[name] = {'units': units, 'public_cost': public, 'private_leverage': units * (cost_tot_2026 - cost_pub_2026),
               'total_development': units * cost_tot_2026, **size(public / (1 + FED_PER_LOCAL))}

# ---------------- method B: per development, HOPE VI grant as the federal $5 ----------------
real = [s['award_2026'] for s in sites]
cin = [s for s in sites if s['city'] == 'Cincinnati']
B = {
    'National mean grant (2026 $)': statistics.mean(real),
    'National median grant (2026 $)': statistics.median(real),
    'Cincinnati mean grant, Lincoln Court & Laurel Homes (2026 $)': statistics.mean(s['award_2026'] for s in cin),
}
B = {k: {'grant_per_development': v, 'federal_total': v * N_DEVELOPMENTS,
         **size(v * N_DEVELOPMENTS / FED_PER_LOCAL)} for k, v in B.items()}

# ---------------- report ----------------
M = lambda x: f"${x/1e6:,.1f}M"
lines = ['# Cost, bond and offset results', '',
         f"Generated by `technical/cost_bond_model.py`. Dollars are 2026 dollars, deflated with CPI-U: the Jan–Oct 2026 average is {CPI_2026:.3f}, "
         f"versus 292.655 for 2022 (factor {CPI_2026/cpi[2022]['annual']:.3f}). Bond terms: {RATE:.0%}, {YEARS} years, level annual payments "
         f"(payment = {annual_payment(1):.5f} × principal).", '',
         f"Cost per revitalized unit in 2026 $: public **${cost_pub_2026:,.0f}**; total, including private, **${cost_tot_2026:,.0f}**.", '',
         '## Method A (recommended): per revitalized unit, local share = 1/6 of public cost', '',
         '| Scope | Units | Public cost | Local bond | Federal match | Annual payment | Earnings tax | Property tax | Per $100k home/yr | Share of General Fund |',
         '|---|---|---|---|---|---|---|---|---|---|']
for k, v in A.items():
    lines.append(f"| {'**'+k+'**' if k == MAIN else k} | {v['units']:,} | {M(v['public_cost'])} | **{M(v['local_bond'])}** | {M(v['federal_match'])} | "
                 f"{M(v['annual_payment'])} | +{v['earnings_tax_increase_pct_points']:.4f} pts | {v['property_tax_mills']:.2f} mills | "
                 f"${v['property_tax_per_100k_home']:.2f} | {v['share_of_general_fund']:.2%} |")
a = A[MAIN]
lines += ['', f"Main case: {a['units']:,} units, public cost {M(a['public_cost'])}, plus about {M(a['private_leverage'])} in private investment "
              f"(total development about {M(a['total_development'])}). The **local bond is {M(a['local_bond'])}**, unlocking {M(a['federal_match'])} in federal funds. "
              f"The annual payment of {M(a['annual_payment'])} is repaid {M(a['total_repaid_30y'])} over 30 years (interest {M(a['interest_30y'])}).", '',
          '## Method B (cross-check): per development, average HOPE VI grant as the federal $5', '',
          f"Based on {len(sites)} HOPE VI Revitalization grants (FY1993–2010, total ${sum(s['award'] for s in sites)/1e9:.2f}B nominal), inflated by award year, times {N_DEVELOPMENTS} developments.", '',
          '| Benchmark | Grant per development | Federal total | Local bond | Annual payment | Earnings tax | Property tax | Per $100k home/yr |',
          '|---|---|---|---|---|---|---|---|']
for k, v in B.items():
    lines.append(f"| {k} | {M(v['grant_per_development'])} | {M(v['federal_total'])} | **{M(v['local_bond'])}** | {M(v['annual_payment'])} | "
                 f"+{v['earnings_tax_increase_pct_points']:.4f} pts | {v['property_tax_mills']:.2f} mills | ${v['property_tax_per_100k_home']:.2f} |")
lines += ['', '## Offset options for the main case (any one of these covers the payment)', '',
          f"- **Earnings tax:** +{a['earnings_tax_increase_pct_points']:.3f} percentage points, i.e. 1.800% → {1.8 + a['earnings_tax_increase_pct_points']:.3f}% (needs a vote).",
          f"- **Property tax:** a voted debt levy of {a['property_tax_mills']:.2f} mills, about ${a['property_tax_per_100k_home']:.0f} a year per $100k of home market value.",
          f"- **Spending cuts:** {a['share_of_general_fund']:.2%} of the General Fund, or {a['cut_share_non_public_safety_gf']:.2%} of non-public-safety General Fund spending.", '',
          'Notes: ignores bond issuance costs and any federal match beyond 5:1. Method A splits the paper\'s public cost per unit 1:5 between local and federal sources. '
          'Method B treats a historical HOPE VI grant as the federal share. Per-unit sizing scales with the 1,257 units in scope; per-development sizing does not, which is why A is larger.']
# ---------------- spending-cut package (alternative to a tax increase) ----------------
ag = list(csv.DictReader(open(os.path.join(DATA, 'cincinnati_fy27_general_fund_by_agency.csv'))))
for r in ag:
    for k in ('gf_fy26', 'gf_fy27_orig', 'gf_fy27_update', 'change'):
        r[k] = int(r[k])
def line(agency):
    return next(r for r in ag if r['agency'].startswith(agency))
sw = line('Enterprise Software and Licenses')
SAFETY = ('Police', 'Fire')
NOT_IN_BASE = SAFETY + ('Non-Departmental Accounts',)
non_safety_depts = sum(r['gf_fy27_update'] for r in ag if r['department'] not in NOT_IN_BASE)
human_services = line('Opportunity and Resident Services')['gf_fy27_update']   # Human Services Fund, leveraged support: protected
eff_base = non_safety_depts - human_services
need = A[MAIN]['annual_payment']
cut1 = 0.5 * (sw['gf_fy27_update'] - sw['gf_fy27_orig'])      # hold half of this year's software/license increase
cut2 = need - cut1                                          # remainder: efficiency target on the non-safety base
CUTS = {'software_line_fy27_update': sw['gf_fy27_update'], 'software_increase_this_update': sw['gf_fy27_update'] - sw['gf_fy27_orig'],
        'cut_software': cut1, 'efficiency_base': eff_base, 'cut_efficiency': cut2, 'efficiency_rate': cut2 / eff_base, 'total': cut1 + cut2}
lines += ['', '## Spending-cut package for the main case (from FY2027 General Fund line items)', '',
          f"Annual payment to cover: {M(need)}. Police, fire and the human-services and leveraged-support line (Opportunity & Resident Services) are protected.", '',
          '| Cut | Line item (FY27 approved update) | Annual savings |', '|---|---|---|',
          f"| Hold back half of this update's increase in Enterprise Software & Licenses (+{M(CUTS['software_increase_this_update'])} vs. the original FY27 budget) | {M(sw['gf_fy27_update'])} | {M(cut1)} |",
          f"| {CUTS['efficiency_rate']:.2%} efficiency target across non-public-safety departments (excluding human services) | {M(eff_base)} base | {M(cut2)} |",
          f"| **Total** | | **{M(CUTS['total'])}** |", '',
          'Full line-item table: `technical/data/cincinnati_fy27_general_fund_by_agency.csv` (128 agencies; totals reconcile to $596.75M departmental and non-departmental).']
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'results.md'), 'w').write('\n'.join(lines) + '\n')
json.dump({'cpi_2026_ytd': CPI_2026, 'cpi_oct_2026': CPI_OCT_2026, 'cost_per_unit_public_2026': cost_pub_2026,
           'cost_per_unit_total_2026': cost_tot_2026, 'method_A': A, 'method_B': B, 'cuts': CUTS},
          open(os.path.join(OUT, 'results.json'), 'w'), indent=1)
print('\n'.join(lines))
