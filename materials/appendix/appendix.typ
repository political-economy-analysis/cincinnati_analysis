// Appendix to the Winton Hills policy memo, op-ed and graphic: sources, methods and code.
// Build with appendix/build.sh (compiles with --root at final_pre_work so the code listings and data can be read).
#let navy = rgb("#00457c")
#let orange = rgb("#fb7120")
#let ink = rgb("#1d2733")
#let muted = rgb("#5b6672")
#let rule = rgb("#d9dde2")
#let tint = rgb("#f2f5f9")
#let sans = ("Proxima Nova", "Avenir Next", "Helvetica Neue")

#let R = json("/technical/outputs/results.json")
#let TB = json("/appendix/tables.json")
#let A = R.method_A
#let MAIN = "Both complexes excluding Winton Terrace Phase I (main case)"
#let m = A.at(MAIN)

// ---------- number formatting ----------
#let commas(n) = {
  let s = str(calc.abs(n))
  let out = ""
  let k = 0
  for i in range(s.len() - 1, -1, step: -1) {
    out = s.at(i) + out
    k += 1
    if calc.rem(k, 3) == 0 and i > 0 { out = "," + out }
  }
  if n < 0 { "-" + out } else { out }
}
#let fix(x, d) = {
  let r = calc.round(x, digits: d)
  let whole = calc.trunc(r)
  if d == 0 { return commas(int(whole)) }
  let frac = str(calc.round(calc.abs(r - whole) * calc.pow(10, d)))
  while frac.len() < d { frac = "0" + frac }
  commas(int(whole)) + "." + frac
}
#let usd(x) = "$" + commas(int(calc.round(x)))
#let mil(x, d: 1) = "$" + fix(x / 1e6, d) + "M"
#let pct(x, d: 2) = fix(x * 100, d) + "%"

// ---------- page and type ----------
#set document(title: "Appendix: Winton Hills HOPE VI recommendation", author: "Alexander McAllister")
#set page(paper: "us-letter", margin: (x: 0.95in, top: 0.9in, bottom: 0.85in),
  header: context if counter(page).get().first() > 1 {
    set text(font: sans, size: 7.5pt, fill: muted)
    [Appendix · Winton Hills HOPE VI recommendation #h(1fr) Alexander McAllister]
    v(-0.5em); line(length: 100%, stroke: 0.4pt + rule)
  },
  footer: context { line(length: 100%, stroke: 0.5pt + navy); v(-0.4em)
    set text(font: sans, size: 7.5pt, fill: muted); h(1fr); counter(page).display() })
#set text(font: sans, size: 9.8pt, fill: ink, top-edge: 0.8em, bottom-edge: -0.2em)
#set par(justify: false, leading: 0.45em, spacing: 0.95em)
#set list(spacing: 0.6em, marker: text(fill: navy)[•])
#set enum(spacing: 0.6em)
#set heading(numbering: (..n) => if n.pos().len() == 1 { "ABCDEFGHIJ".at(n.pos().first() - 1) + "." } else {
  "ABCDEFGHIJ".at(n.pos().first() - 1) + "." + str(n.pos().at(1)) })
#show heading.where(level: 1): it => {
  v(0.9em)
  block(below: 0.6em, {
    box(width: 8pt, height: 8pt, fill: orange, baseline: -0.5pt); h(7pt)
    text(size: 12.5pt, weight: "semibold", fill: navy, tracking: 0.02em)[#counter(heading).display() #h(3pt) #upper(it.body)]
  })
}
#show heading.where(level: 2): it => block(above: 1.1em, below: 0.55em,
  text(size: 10.5pt, weight: "semibold", fill: navy)[#counter(heading).display() #h(2pt) #it.body])
#show link: it => text(fill: rgb("#0645ad"), it)
#show raw.where(block: true): it => block(width: 100%, fill: tint, inset: 8pt, radius: 2pt,
  text(font: ("Menlo", "Courier New"), size: 6.9pt, it))
#show raw.where(block: false): it => text(font: ("Menlo", "Courier New"), size: 0.9em, fill: navy, it)
#set table(stroke: (x, y) => (bottom: if y == 0 { 0.8pt + navy } else { 0.4pt + rule }), inset: (x: 5pt, y: 4.5pt))
#show table.cell.where(y: 0): set text(weight: "semibold", fill: navy, size: 8.4pt)
#show table: set text(size: 8.6pt)

#let note(body) = block(width: 100%, fill: tint, inset: 9pt, radius: 2pt, stroke: (left: 2.5pt + orange), body)

// ---------- title ----------
#grid(columns: (auto, 1fr), align: (left + horizon, right + horizon),
  [],
  text(11pt, weight: "bold", fill: navy, tracking: 0.16em)[APPENDIX],
)
#v(-0.1em)
#line(length: 100%, stroke: 2.5pt + navy)
#v(-0.85em)
#line(length: 100%, stroke: 1pt + orange)
#v(0.4em)
#text(19pt, weight: "bold", fill: navy)[Winton Hills: sources, methods and code]
#v(-0.3em)
#text(10.5pt, fill: muted)[Supporting material for the policy memo, op-ed and data graphic recommending a #mil(m.local_bond) local bond to redevelop CMHA's Findlater Gardens and Winton Terrace as a mixed-income neighborhood.]
#v(0.2em)
#text(9pt, fill: muted)[Alexander McAllister · December 10, 2026 · Interactive map: #link("https://political-economy-analysis.github.io/cincinnati_analysis/")[political-economy-analysis.github.io/cincinnati_analysis] · Code: #link("https://github.com/political-economy-analysis/cincinnati_analysis")[github.com/political-economy-analysis/cincinnati_analysis]]

#v(0.3em)
#note[
  *Key numbers.* Scope #commas(m.units) units · public cost #mil(m.public_cost) (2026 \$) · *local bond #mil(m.local_bond)* · federal match #mil(m.federal_match) · payment #mil(m.annual_payment, d: 2) a year for 30 years at 4% · #fix(m.property_tax_mills, 2) mills (#usd(m.property_tax_per_100k_home) a year per \$100,000 of home value) · #pct(m.share_of_general_fund) of the General Fund.
]

#text(10.5pt, weight: "semibold", fill: navy)[Contents]
#outline(title: none, depth: 1, indent: 0pt)

= Materials and how to reproduce them

#table(columns: (1.3fr, 2.2fr), align: left,
  [Item], [Files (in the `final_pre_work/` folder)],
  [Policy memo (≤1,000 words)], [`submission/policy_memo_winton_hills.pdf`; source `memo/memo_draft.md`, template `memo/memo.typ`, build `memo/build.sh`],
  [Data graphic], [`graphic/winton_hills_graphic.pdf` / `.png`; map `graphic/make_map.py`, layout `graphic/graphic.typ`, build `graphic/build.sh`],
  [Cost, bond and offsets], [`technical/cost_bond_model.py` → `technical/outputs/results.md`, `results.json` (§D–F; listing in §J.1)],
  [Candidate tables], [`appendix/make_tables.py` → `appendix/tables.json` (§B; listing in §J.2)],
  [Interactive dashboard], [`dashboard/` (Leaflet). Data pipeline `dashboard/scripts/01`–`06`. Published with GitHub Pages.],
  [Research notes], [`technical/research_inputs.md` (CPI, budget, tax base, Choice Neighborhoods), `winton_hills_brief/` (site brief), `stakeholders.md`],
)

*To reproduce:* `python3 technical/cost_bond_model.py`, `python3 appendix/make_tables.py`, then `graphic/build.sh`, `memo/build.sh` and `appendix/build.sh`. The two Python analysis scripts use only the standard library; the map needs `matplotlib`; documents are typeset with Typst 0.15.

= How the candidate sites are identified

== The paper's method
Chetty, Diamond, Foster, Katz, Porter, Staiger and Tach (2026) find that children who lived in HOPE VI revitalized public housing earned more as adults, and that the gains ran through new social connections with higher-income neighbors. Their candidate list (Appendix E and the accompanying data file) applies that logic to every neighborhood in the 100 largest metro areas:

+ *Screen.* Keep residential, disadvantaged tracts: relatively low income today and low upward mobility. Upward mobility is the average adult household income rank (national percentile) of children from families at the 25th percentile who grew up in the tract (Opportunity Atlas).
+ *Measure the opportunity gap.* Find the 10 nearest tracts (within five miles) and average the adult income rank of children who grew up in them. The gap is that average minus the tract's own upward mobility.
+ *Select.* Keep tracts with a gap above the 75th percentile, plus the five largest gaps in each of the 50 largest cities.

The comparison number (43.8 for Winton Hills) averages *all* children raised in the nearby tracts, not just low-income children; this is the paper's definition, and the memo and graphic describe it that way.

== The Cincinnati-area candidates
The Cincinnati metro has #TB.summary.n_candidates candidate tracts, #TB.summary.n_in_city of them inside the city. They are listed below by opportunity gap. Values are national percentiles. "In city" means the tract falls in a City of Cincinnati Statistical Neighborhood Approximation (SNA). CMHA parcels are counted from Hamilton County Auditor records (Kentucky and Butler County tracts: not counted).

#{
  let rows = TB.candidates
  table(columns: (auto, auto, 1fr, auto, auto, auto, auto, auto, auto, auto),
    align: (right, left, left, center, right, right, right, right, right, right),
    table.header([\#], [Tract], [Place], [In city], [Mobility], [10 nearest], [Gap], [Children], [Poverty], [CMHA]),
    ..rows.map(r => {
      let hl = r.geoid == "39061008000"
      let c(x) = if hl { table.cell(fill: orange.lighten(80%), text(weight: "semibold", x)) } else { x }
      (c(str(r.gap_rank)), c(r.tract + if r.state != "OH" { " (" + r.state + ")" } else { "" }), c(r.name),
       c(if r.in_city { "✓" } else { "" }), c(fix(r.mobility, 1)), c(fix(r.nbr, 1)), c(fix(r.gap, 1)),
       c(commas(r.kids)), c(str(r.poverty) + "%"),
       c(if r.cmha_parcels == none { "–" } else { str(r.cmha_parcels) }))
    }).flatten())
}
#text(8pt, fill: muted)[Source: Chetty et al. (2026) candidate-neighborhood file; ACS 2019–23 (children, poverty); Hamilton County Auditor (CMHA parcels, owner "Cincinnati Metropolitan Housing Authority"). Built by `appendix/make_tables.py`.]

== Why Winton Hills
#let wh = TB.winton_hills
- *Lowest upward mobility in the metro.* Low-income children raised in tract 80 reach the #fix(wh.mobility, 1)th percentile as adults, rank #TB.summary.wh_mobility_rank of #TB.summary.n_candidates. Its #fix(wh.gap, 1)-point gap ranks #TB.summary.wh_gap_rank.
- *Most children inside the city.* #commas(wh.kids) children, the most of the #TB.summary.n_in_city in-city candidates (a larger count, 2,839, is in tract 215.09, outside the city).
- *A HOPE VI site in fact.* CMHA owns #wh.cmha_parcels parcels here, about 142 acres, holding two family developments: Winton Terrace (1940–41, 608 units) and Findlater Gardens (1958, 649 units). Like the original HOPE VI projects, revitalization means redeveloping existing public housing on land the authority already controls.
- *Bondable.* The tract is inside the City of Cincinnati, so a city general-obligation bond can fund it.

*Alternatives considered.*
#table(columns: (1.3fr, 2.6fr), align: left,
  [Candidate], [Why not first],
  [Lincoln Heights (tract 227, gap 25.7)], [Largest gap in the metro, but a separate village. A City of Cincinnati bond cannot fund it; it would need Hamilton County or the village.],
  [Mount Healthy (216.02), Lockland (274)], [Separate municipalities; same bonding problem.],
  [Westwood (109, gap 17.6)], [Largest gap inside the city, but a single CMHA parcel. It would be new construction rather than a HOPE VI-style redevelopment.],
  [College Hill tracts (81, 82.01, 111)], [Candidates themselves, but they are also among Winton Hills' comparison tracts; smaller gaps and few CMHA parcels.],
  [Mount Airy (85.01)], [Poverty already fell from 70% to 38% since 2010, and only scattered CMHA parcels; the former English Woods site is in the adjacent neighborhood.],
)

== Winton Hills and its comparison tracts
#table(columns: (auto, 1fr, auto, auto, auto, auto),
  align: (left, left, right, right, right, center),
  [Tract], [Neighborhood], [Median income], [Poverty 2010→now], [Mobility], [In city],
  [*80*], [*Winton Hills*], [*#usd(wh.income)*], [*#wh.poverty_2010% → #wh.poverty%*], [*#fix(wh.mobility, 1)*], [✓],
  ..TB.neighbors.map(r => (r.tract, r.name, usd(r.income), str(r.poverty_2010) + "% → " + str(r.poverty) + "%",
    fix(r.mobility, 1), if r.in_city { "✓" } else { "" })).flatten())
#text(8pt, fill: muted)[Median household income and poverty: ACS 2019–23 (and ACS 2006–10 for 2010), as packaged in the candidate files. Elmwood Place, Finneytown and St. Bernard are outside the city. Mobility here is each tract's own upward mobility, which differs from the 43.8 comparison measure (§B.1). The memo's examples of improving markets (Carthage 29% → 7%, Northside 28% → 12%, Spring Grove Village 30% → 12%) come from this table.]

= Site facts and redevelopment status

#table(columns: (1.5fr, 2.4fr, 1.6fr), align: left,
  [Fact], [Value], [Source],
  [Population; children], [#commas(int(5323)); #commas(wh.kids) (39% of residents)], [ACS 2019–23],
  [Poverty; median household income], [#wh.poverty% (69% in 2010); #usd(wh.income)], [ACS],
  [CMHA land], [#wh.cmha_parcels parcels, about 142 acres, \$37.3M market value], [Hamilton County Auditor (CAGIS)],
  [Winton Terrace], [1940–41; 608 units; 4848 Winneste Ave; National Register historic district], [HUD records (ProPublica OH004000209); NRHP SG100008657],
  [Findlater Gardens], [1958; 649 units; 590 Dutch Colony Dr; no redevelopment filings found], [HUD records (ProPublica OH004000210); CMHA],
  [Developer agreement], [CMHA–Gorman & Company, 2021 ("The Hills"), covering both complexes], [thehillsoh.com/about; CMHA co-developed sites],
  [Winton Terrace Phase I], [185 units, \$87.2M, 100% subsidized historic rehab (4% LIHTC \$30.7M equity, historic credits \$5.9M); funded April 2026], [OHFA 2025 proposal; City FONSI (Sept 2024); Fox19, 8 Apr 2026],
  [Winton Terrace Phase II], [217 units, \$115.9M, 100% subsidized], [OHFA 2024 proposal],
)

*Implication for scope.* Phase I is already financed as subsidized-only housing. The memo's main case therefore covers the remaining #commas(m.units) units (Findlater Gardens 649 + Winton Terrace 608 − 185) and proposes that these later phases be mixed income, which the paper identifies as the channel for children's gains.

= Estimating the local investment

== Assumptions
#table(columns: (1.6fr, 1.2fr, 2.2fr), align: (left, right, left),
  [Input], [Value], [Source / note],
  [Public cost per revitalized unit (2022 \$)], [\$168,200], [Chetty et al. (2026), cost–benefit section],
  [Total cost per unit incl. private (2022 \$)], [\$310,800], [Same],
  [CPI-U 2022 annual average], [292.655], [BLS, historical CPI-U (Oct 2026 file)],
  [CPI-U 2026 (Jan–Oct average)], [#fix(R.cpi_2026_ytd, 3)], [BLS; October 2025 was never published (shutdown)],
  [Inflation factor 2022 → 2026], [#fix(R.cpi_2026_ytd / 292.655, 3)], [Ratio of the two],
  [Public cost per unit (2026 \$)], [#usd(R.cost_per_unit_public_2026)], [\$168,200 × factor],
  [Total cost per unit (2026 \$)], [#usd(R.cost_per_unit_total_2026)], [\$310,800 × factor],
  [Local : federal match], [1 : 5], [Assignment. Local share = 1/6 of public cost],
  [Bond terms], [4%, 30 years], [Assignment. Level annual payments],
)

== Method A (used in the memo): proportional to HOPE VI spending per unit
Local bond = units × public cost per unit (2026 \$) ÷ 6. Federal match = 5 × local bond.

#table(columns: (2.3fr, auto, auto, auto, auto, auto, auto),
  align: (left, right, right, right, right, right, right),
  [Scope], [Units], [Public cost], [Local bond], [Federal], [Payment/yr], [Mills],
  ..A.pairs().map(((k, v)) => {
    let b(x) = if k == MAIN { text(weight: "semibold", x) } else { x }
    (b(k), b(commas(v.units)), b(mil(v.public_cost)), b(mil(v.local_bond)), b(mil(v.federal_match)),
     b(mil(v.annual_payment, d: 2)), b(fix(v.property_tax_mills, 2)))
  }).flatten())

Main case: public cost #mil(m.public_cost) plus about #mil(m.private_leverage) of private investment (total development #mil(m.total_development)).

== Method B (cross-check): per development, using historical HOPE VI grants
Treat the average HOPE VI revitalization grant (inflated to 2026 \$ by award year) as the federal \$5 for each of the two developments; the local bond is one fifth of that. Grants: 260 awards, FY1993–2010, \$6.26B nominal, from HUD's HOPE VI site list. Cincinnati's own grants were Lincoln Court (1998, \$31.09M) and Laurel Homes (1999, \$35.0M).

#table(columns: (2.4fr, auto, auto, auto, auto),
  align: (left, right, right, right, right),
  [Benchmark], [Grant per development], [Federal (×2)], [Local bond], [Payment/yr],
  ..R.method_B.pairs().map(((k, v)) => (k, mil(v.grant_per_development), mil(v.federal_total), mil(v.local_bond), mil(v.annual_payment, d: 2))).flatten())

*Why Method A.* The assignment asks for investment proportional to historical HOPE VI spending. The paper's per-unit cost is the cleanest measure of that spending and scales with the size of the redevelopment, which here (1,257 units across two complexes) is large by HOPE VI standards. Method B ignores size and yields \$15–27M; Method A's #mil(m.local_bond) sits above that range, so it is the conservative (higher-cost) estimate.

= Financing the bond

== Bond payment
With principal $B$, rate $r = 0.04$ and term $n = 30$ years, the level annual payment is
$ P = B dot r / (1 - (1 + r)^(-n)) = 0.05783 times B. $

#table(columns: (2fr, 1fr), align: (left, right),
  [Item], [Main case],
  [Principal (local bond)], [#mil(m.local_bond, d: 2)],
  [Annual payment], [#usd(m.annual_payment)],
  [Total repaid over 30 years], [#mil(m.total_repaid_30y)],
  [Of which interest], [#mil(m.interest_30y)],
  [Share of FY2027 General Fund (\$624.3M)], [#pct(m.share_of_general_fund)],
)

== Revenue options (any one covers the payment)
#table(columns: (1.4fr, 1.6fr, 2.2fr), align: left,
  [Option], [Size needed], [Basis],
  [*Dedicated property levy (recommended)*], [*#fix(m.property_tax_mills, 2) mills*, about #usd(m.property_tax_per_100k_home) a year per \$100k of home value], [\$50.0M from 6.1 operating mills = \$8.2M per mill; Ohio assesses at 35% of market value, so 1 mill ≈ \$35 per \$100k. The operating levy is at its 6.1-mill charter cap, so this would be a voted debt levy.],
  [Earnings tax], [+#fix(m.earnings_tax_increase_pct_points, 4) points (1.800% → #fix(1.8 + m.earnings_tax_increase_pct_points, 3)%)], [\$393.5M General Fund share from 1.55 points = \$2.54M per 0.01 point. Needs voter approval.],
  [Spending cuts], [#mil(R.cuts.total, d: 2) a year], [Package in §E.3],
)

== Spending-cut fallback (FY2027 General Fund line items)
#table(columns: (2.6fr, 1fr, 1fr), align: (left, right, right),
  [Cut], [Line / base], [Savings],
  [Hold back half of this update's increase in Enterprise Software & Licenses (+#mil(R.cuts.software_increase_this_update, d: 2) vs. the original FY27 budget)], [#mil(R.cuts.software_line_fy27_update, d: 2)], [#mil(R.cuts.cut_software, d: 2)],
  [#pct(R.cuts.efficiency_rate) efficiency target on departments outside police, fire, non-departmental accounts and Opportunity & Resident Services], [#mil(R.cuts.efficiency_base)], [#mil(R.cuts.cut_efficiency, d: 2)],
  [*Total*], [], [*#mil(R.cuts.total, d: 2)*],
)
Police, fire and the human-services line are protected: cutting services for low-income residents would undercut the purpose of the investment. The line-item table (128 agencies, reconciling to \$596.75M) is `technical/data/cincinnati_fy27_general_fund_by_agency.csv`, extracted from the Approved FY2027 Budget Update.

== Budget context
FY2027 General Fund revenue and transfers \$624.3M; earnings tax \$393.5M; property tax \$50.0M; public safety \$385.6M (61.8%). The city closed a \$29.5M deficit this year with \$20.2M in cuts and \$17.2M in new revenue, which is why the memo recommends a dedicated levy over General Fund cuts. Debt limits (Ohio Revised Code §133.05): voted plus unvoted debt ≤ 10.5% of assessed value, unvoted ≤ 5.5%; a #mil(m.local_bond) voted bond is well within them.

= Where the federal \$5 comes from

The 1:5 match is the assignment's assumption, not a statutory rule. HOPE VI's successor, HUD's *Choice Neighborhoods* program, requires only a 5% local match, and its funding is small: \$25M nationally in FY2026 (P.L. 119-75), with a \$26M award cap, down from \$75M in FY2025. An implementation award also requires a prior planning grant, and Winton Hills has never had one; HUD has not issued a planning NOFO since FY2024.

The federal share is therefore a *stack*, as in Winton Terrace Phase I:
- a Choice Neighborhoods implementation grant (≤ \$26M);
- 4% low-income housing tax credit equity with tax-exempt bonds (Phase I: \$30.7M on 185 units);
- federal historic tax credits for the Winton Terrace historic district (Phase I: \$5.9M);
- project-based vouchers through RAD or Section 18;
- HOME and CDBG.

*Safeguard in the memo:* issue the bond only as federal commitments are secured, so the 5:1 leverage is assured before local money is spent.

= Evidence behind the memo's claims

#table(columns: (2.2fr, 2fr), align: left,
  [Claim], [Source],
  [Children who lived in revitalized units from birth earned about 50% more as adults; gains ran through connections with higher-income neighbors], [Chetty et al. (2026), main results and mechanisms; nontechnical summary],
  [Adults' earnings unchanged; neighborhood poverty fell about 10 points as higher-income families moved in], [Chetty et al. (2026); nontechnical summary],
  [Each revitalized unit raises children's lifetime earnings by about \$500,000, about three times the \$168,200 public cost], [Chetty et al. (2026), cost–benefit section (MVPF 5.42)],
  [HOPE VI replaced 262 distressed developments], [Chetty et al. (2026), abstract],
  [27.7 vs. 43.8; gap 16; lowest of 33 candidates; 2,069 children], [Candidate file; §B.2],
  [19 parcels, about 142 acres, 1,257 units], [Hamilton County Auditor; HUD records; §C],
  [Gorman agreement 2021; Phase I 185 units fully subsidized], [Gorman/"The Hills"; OHFA; City FONSI; Fox19],
  [Community partners: Community Council, WinMed, Winton Hills Academy, 2026 Reds/P&G Community Makeover], [`stakeholders.md`; MLB press release; Local 12; LISC],
  [Cost, bond, levy and cut figures], [`technical/cost_bond_model.py`; §D–E],
)

= Limitations

- *Cost per unit.* The paper's \$168,200 is an average over HOPE VI projects; Winton Terrace's historic-rehab phases cost more per unit (Phase I about \$471,000 in total development cost). The estimate scales the program average, as the assignment asks, rather than pricing this site.
- *Inflation measure.* CPI-U is used; construction costs have risen faster than general prices since 2022, so the true cost may be higher.
- *Bond costs.* Issuance costs, capitalized interest and reserve requirements are ignored.
- *Levy yield.* Mills are converted at the operating levy's actual collections (\$8.2M per mill), which already reflects abatements and delinquency.
- *Comparison measure.* The 10-nearest-tract average includes children of all incomes; the gap therefore mixes place effects with neighbors' family incomes, as in the paper.
- *Tract boundaries.* Candidate data use 2010 tracts; neighborhood names come from the city's SNA boundaries.

= Sources

- Chetty, R., Diamond, R., Foster, L., Katz, L., Porter, S., Staiger, M., & Tach, L. (2026). _Creating High-Opportunity Neighborhoods: Evidence from the HOPE VI Program._ Paper, nontechnical summary, slides, and candidate-neighborhood files with codebooks (proposed tracts; all tracts screened).
- Opportunity Atlas: #link("https://www.opportunityatlas.org")[opportunityatlas.org].
- U.S. Bureau of Labor Statistics, Historical CPI-U, October 2026 file: #link("https://www.bls.gov/cpi/tables/supplemental-files/")[bls.gov/cpi/tables/supplemental-files]; CPI news release: #link("https://www.bls.gov/news.release/cpi.htm")[bls.gov/news.release/cpi.htm].
- HUD, HOPE VI Revitalization grants site list (FY1993–2010), parsed to `technical/data/hopevi_sites.csv`.
- City of Cincinnati, Approved FY2027 Budget in Brief: #link("https://www.cincinnati-oh.gov/sites/budget/assets/Approved-FY27-Budget-in-Brief-website.pdf")[cincinnati-oh.gov/…/Approved-FY27-Budget-in-Brief-website.pdf].
- City of Cincinnati, Approved FY2027 Budget Update (Budget Book): #link("https://www.cincinnati-oh.gov/sites/budget/assets/_City-of-Cincinnati-Budget-Book-Update-Approved-10.12-FINAL-website.pdf")[cincinnati-oh.gov/…/Budget-Book-Update-Approved].
- Fox19, "City Council approves 2027 budget," 17 June 2026: #link("https://www.fox19.com/2026/06/17/city-council-approves-2027-budget-despite-disagreements-looming-deficit/")[fox19.com].
- HUD, Choice Neighborhoods FY2025 Implementation NOFO (FR-6900-N-34); Congressional Research Service R48927 on FY2026 HUD appropriations.
- Hamilton County Auditor parcel data via CAGIS; City of Cincinnati open data portal: #link("https://data.cincinnati-oh.gov")[data.cincinnati-oh.gov]; Census TIGER 2010 tracts and places.
- City of Cincinnati, Notice of FONSI and Intent to Request Release of Funds: Winton Terrace Phase 1 (3 Sept 2024).
- Ohio Housing Finance Agency proposal summaries: Winton Terrace Phase I (2025, 4% LIHTC) and Phase II (2024).
- CMHA: #link("https://cintimha.com")[cintimha.com], co-developed sites page; board agendas, January and April 2026.
- Gorman & Company, "The Hills": #link("https://www.thehillsoh.com/about")[thehillsoh.com/about].
- Fox19, "CMHA gets funding for housing in Winton Terrace," 8 Apr 2026: #link("https://www.fox19.com/video/2026/04/08/cmha-gets-funding-housing-winton-terrace/")[fox19.com].
- ProPublica HUD property records OH004000209 and OH004000210: #link("https://projects.propublica.org/hud")[projects.propublica.org/hud]; NRHP nomination SG100008657 (Winton Terrace Historic District).
- MLB, "2026 Community Makeover": #link("https://www.mlb.com/press-release/2026-community-makeover")[mlb.com]; LISC, WinMed: #link("https://www.lisc.org/our-resources/resource/winmed-city-west/")[lisc.org].
- City of Cincinnati boards and commissions directory: #link("https://www.cincinnati-oh.gov/noncms/digs/commission/index.cfm?action=main.mayor")[cincinnati-oh.gov/noncms/digs/commission].
- Banner photo in the memo: Cincinnati skyline (City of Cincinnati website). Logo: City of Cincinnati.

= Code

== Cost, bond and offset model (`technical/cost_bond_model.py`)
#raw(read("/technical/cost_bond_model.py"), lang: "python", block: true)

== Candidate tables (`appendix/make_tables.py`)
#raw(read("/appendix/make_tables.py"), lang: "python", block: true)

== Graphic map panel (`graphic/make_map.py`)
#raw(read("/graphic/make_map.py"), lang: "python", block: true)

== Output of the cost model (`technical/outputs/results.md`)
#raw(read("/technical/outputs/results.md"), lang: "markdown", block: true)
