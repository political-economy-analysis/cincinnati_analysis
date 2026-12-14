# Technical inputs: inflation, city budget, tax base

Compiled 9 Dec 2026. These are the inputs for the cost, bond and offset calculation (memo section 2 and appendix). Source files are in `technical/sources/`; the CPI series is in `technical/data/cpi_u_bls.csv`.

## 1. Inflation: CPI-U (BLS, U.S. city average, all items, NSA, 1982–84 = 100)

Source: BLS historical CPI-U file `historical-cpi-u-202610.xlsx` (sheet "index averages" for annual averages, sheet 1 for monthly). Saved as `sources/BLS_historical_cpi_u_202610.xlsx`, extracted to `data/cpi_u_bls.csv`.

| Year | Annual avg | | Year | Annual avg |
|---|---|---|---|---|
| 1993 | 144.5 | | 2010 | 218.056 |
| 1995 | 152.4 | | 2015 | 237.017 |
| 1996 | 156.9 | | 2020 | 258.811 |
| 1998 | 163.0 | | **2022** | **292.655** (paper's base year) |
| 1999 | 166.6 | | 2023 | 304.702 |
| 2000 | 172.2 | | 2024 | 313.689 |
| 2005 | 195.3 | | **2025** | **321.943** (latest full year) |
| 2007 | 207.342 | | 2026 Jan–Oct mean | 332.769 (Oct 2025 was never published because of the federal shutdown) |
| 2008 | 215.303 | | **Oct 2026** | **337.511** (latest month) |

**Which base to use:** inflate to **2026 dollars** using the Jan–Oct 2026 average (332.769), or to Oct 2026 (337.511) for "today's dollars." Both choices are defensible; state the one used. Factors:
- 2022 → 2026 (YTD avg): 332.769 / 292.655 = **1.137**. So the paper's $168,200 public cost per unit ≈ **$191,300**, and $310,800 total cost per unit ≈ **$353,400**.
- 1998 → 2026: 2.041. Lincoln Court's $31.09M grant ≈ **$63.5M**. 1999 → 2026: 1.997. Laurel Homes' $35.0M grant ≈ **$69.9M**.

## 2. City of Cincinnati budget (Approved FY 2027 Budget Update, adopted 17 Jun 2026)

| Item | Amount | Source |
|---|---|---|
| General Fund revenue and transfers in | **$624.3M** (up 8.7% from FY26's $574.5M) | Budget in Brief p. 7 |
| General Fund operating budget (Council vote) | $593.3M | Fox19 / citizenportal coverage |
| All-funds budget | $1.799B (operating $1.367B; capital $433.1M) | Budget in Brief p. 6 |
| Earnings tax (General Fund share) | **$393.5M** (63.0–63.6% of General Fund) | Budget Book |
| Property tax (General Fund operating) | **$50.0M** at 6.1 mills (8.0–8.1%) | Budget Book |
| Investment earnings | $28.8M | Budget in Brief |
| FY27 deficit closed | $29.5M deficit, closed with $20.2M in cuts and $17.2M in new revenue | Budget in Brief p. 1 |
| Personnel share of General Fund | 81.8%; public safety is 61.8% of General Fund spending ($385.6M) | Budget in Brief p. 7–8 |
| Rainy-day reserves (end FY26) | $103.7M (policy target: 17% of revenue); separate $50M income-tax refund reserve | Budget in Brief p. 5 |

**Lines that could fund or offset a housing bond** (all FY27):
- Affordable Housing Trust Fund: **$2.45M** (raised by $0.55M this year).
- Neighborhood Development Funding through the new Office of Strategic Growth: **$13.0M** (capital).
- Cincinnati Southern Railway Infrastructure Trust disbursements: **$58M**. Legally restricted to infrastructure, so probably not usable for housing; check before citing.
- One-time capital boosts: an extra $25.4M for fleet and facilities.
- Mid-sized General Fund lines: Recreation $20.7M; Public Services $27.6M; Buildings & Inspections $19.6M; Opportunity & Resident Services $17.1M.

## 3. Tax base and what a bond costs

**Earnings (income) tax:** 1.8% of gross earnings of residents, people who work in the city, and businesses. The split: 1.55% to the General Fund, 0.15% to capital and 0.10% to infrastructure. (The tax was 2.1% until the 0.3% transit portion rolled back in FY2021 under Issue 7.)
- **About $2.54M a year per 0.01 percentage point** ($393.5M ÷ 155 hundredths of a point).
- Raising the rate above the current voter-approved level needs voter approval under Ohio law (Ohio Revised Code ch. 718). **Verify** the citation before using it.

**Property tax:** 13.6 mills in total = 6.1 operating (the charter maximum) + 7.5 for capital-program debt.
- **About $8.2M a year per mill** ($50.0M ÷ 6.1). This uses the city's actual collection estimate, so it already reflects exemptions and abatements.
- Ohio assesses property at 35% of market value, so 1 mill costs **about $35 a year per $100k of home market value**.
- The 6.1-mill operating levy is at its charter cap. A new levy therefore has to be a voter-approved debt levy, which fits the assignment's "bond approved at the next election."

**Debt rules (Budget Book):**
- The city may levy property tax without limit to repay lawfully issued bonds.
- Under Ohio Revised Code §133.05, total voted plus unvoted debt can't exceed **10.5%** of assessed value, and unvoted debt can't exceed **5.5%**.
- The city "primarily utilizes dedicated property tax proceeds" to pay general obligation debt. It had retired ~77% of long-term general obligation debt within 10 years as of 6/30/2026.

**Bond math (4%, 30 years, level annual payment):**
- Annual payment = P × 0.04 / (1 − 1.04⁻³⁰) = **0.05783 × P**.
- Total repaid = 1.735 × P, so interest = 0.735 × P.

| Local bond | Annual payment | As an earnings-tax increase | As property-tax mills | Per $100k home per year |
|---|---|---|---|---|
| $10M | $0.58M | +0.0023 pts | 0.07 mills | ≈ $2.50 |
| $25M | $1.45M | +0.0057 pts | 0.18 mills | ≈ $6 |
| $50M | $2.89M | +0.0114 pts | 0.35 mills | ≈ $12 |

Each payment is under 0.5% of the $624.3M General Fund. The total sizing comes from the HOPE VI benchmarks (§1) and the scope chosen (e.g., Findlater's 649 units).

## Sources
- BLS, Historical CPI-U, October 2026 file: https://www.bls.gov/cpi/tables/supplemental-files/ (xlsx). Oct 2026 index 337.511 confirmed in the CPI news release: https://www.bls.gov/news.release/cpi.htm
- City of Cincinnati, Approved FY 2027 Budget in Brief: https://www.cincinnati-oh.gov/sites/budget/assets/Approved-FY27-Budget-in-Brief-website.pdf
- City of Cincinnati, Approved FY 2027 Budget Update (Budget Book): https://www.cincinnati-oh.gov/sites/budget/assets/_City-of-Cincinnati-Budget-Book-Update-Approved-10.12-FINAL-website.pdf
- Council adoption, 17 Jun 2026: https://www.fox19.com/2026/06/17/city-council-approves-2027-budget-despite-disagreements-looming-deficit/
- HOPE VI cost per unit ($168,200 public / $310,800 total, 2022 $): main paper, cost–benefit section. Site grants: `hopevi_resources/HopeVI_SiteList.pdf`.

## 4. General Fund line items for specific cuts (FY2027 Approved Update)

Extracted from the Budget Book's agency summaries into `data/cincinnati_fy27_general_fund_by_agency.csv`: 128 agencies, General Fund "Operating Total". Columns: FY26 budget, original FY27 budget, FY27 approved update, and **change = original FY27 → approved update** (not year over year). The totals reconcile to the book's $596.75M departmental plus non-departmental General Fund.

**Main case to cover: about $2.32M a year** (the $40.1M bond). Candidate lines, roughly from most to least defensible:

| Line item | FY27 GF | Note |
|---|---|---|
| Enterprise Software & Licenses (non-departmental) | $14.84M | Up **$2.44M** in this update alone. Holding half the increase saves ~$1.2M. |
| Economic Inclusion | $2.58M | Up $0.99M in this update. It merged with Procurement in Sept 2026, so merger savings are a natural target. |
| Enterprise Services – Parking Facilities | $0.46M | Up $0.26M (+127%). |
| Judgments Against the City | $1.40M | Up $0.52M. Not really controllable. |
| Non-public-safety departments, excluding human services | $166.0M | A **0.66%** efficiency target covers the remaining ~$1.1M. The city already uses vacancy savings ($8.5M this year). |
| Affordable Housing Trust Fund | $2.45M | On-mission to *redirect* rather than cut, but it's a separate fund (check whether it's General Fund). |
| Police Patrol (+$16.6M), Fire Response (+$10.4M) | — | Largest increases (recruit classes). Politically off-limits; avoid. |
| Human Services Fund ($9.28M, United Way) and Leveraged Support (~$2.2M) | — | Protected: cutting services for low-income residents undercuts the memo's purpose. |

**Recommended cut package (computed in `cost_bond_model.py`):** hold back half of the software and licenses increase ($1.22M), plus a 0.66% efficiency target on non-public-safety departments excluding human services ($1.10M). Total **$2.32M a year**, about 0.37% of the General Fund.

## 5. Federal successor program: Choice Neighborhoods (HUD)

Choice Neighborhoods replaced HOPE VI (2010–). It uses the same statutory authority (Section 24 of the 1937 Housing Act), and housing authorities and local governments apply jointly.

| Item | Detail | Source |
|---|---|---|
| Latest round | FY2025 Implementation NOFO (FR-6900-N-34): ~$75M available, ~4 awards, applications due 9 Mar 2026, awards expected ~31 Aug 2026 | NOFO; NAHRO |
| Max award | Cut from $50M to **$26M** (or the calculated amount, if lower). One FY2026-start award was $25.1M. | NOFO; grant trackers |
| Funding | FY2025 $75M → **FY2026 enacted $25M** (P.L. 119-75). The President proposed $0 for FY2026 and again for FY2027; the House bill had $0, the Senate $40M. | CRS R48927; Bipartisan Policy Center |
| Statutory match | **5%** of the grant (cash or in-kind), plus a dollar-for-dollar match on supportive-services spending above 5% of the grant. Caps: supportive services ≤15%, critical community improvements ≤10%. | NOFO |
| Eligibility catch | The target neighborhood must have had a prior **Choice Neighborhoods Planning Grant**. HUD has not issued a planning NOFO since FY2024. | NOFO; grantsights |
| Cincinnati history | CMHA planning grants: English Woods ($201,844, 2011; no implementation award followed) and West End, Stanley Rowe/Liberty St ($410,000, 2020). Avondale implementation grant ($29.5M, 2012) went to The Community Builders (private Section 8). **Winton Hills has never had a Choice Neighborhoods grant.** Note: the $29.7M "CMHA" 2014 award was Columbus (Poindexter Village), not Cincinnati. | HUD archives; WCPO |

**Implications for the memo:**
1. **The assignment's 1:5 match is a stylized assumption.** The real Choice Neighborhoods statutory match is only 5%. Treat 1:5 as the assignment's rule, not program law.
2. **$200M federal can't come from Choice Neighborhoods alone.** FY2026's entire national appropriation is $25M, and the award cap is about $26M. Like Winton Terrace Phase I, the federal $5 would be a **stack**:
   - a Choice Neighborhoods implementation grant (≤$26M);
   - federal 4% LIHTC equity plus tax-exempt bonds;
   - federal historic tax credits;
   - project-based vouchers through Section 18 or RAD;
   - HOME and CDBG.

   For comparison, Phase I already draws $30.7M of LIHTC equity and $5.9M of historic credits on 185 units.
3. **Sequencing:** Winton Hills would first need a **planning grant** (none since FY2024). The city's bond can be pitched as making Cincinnati "shovel-ready" for the next round, and as the local leverage that wins tax-credit and other federal money.
4. **Objection to prepare for:** "Federal funding is shrinking or may be zeroed out." Responses: the program survived FY2026 cuts, and most of the federal share flows through tax credits and vouchers, which are not annual grant appropriations.
