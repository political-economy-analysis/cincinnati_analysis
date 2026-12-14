// Op-ed graphic: why Winton Hills. Compile from this folder with build.sh (needs map.png from make_map.py).
// Palette and type follow the City of Cincinnati website: navy #00457c, orange #fb7120, Proxima Nova.
#let navy = rgb("#00457c")
#let orange = rgb("#fb7120")
#let ink = rgb("#1d2733")
#let muted = rgb("#5b6672")
#let rule = rgb("#d9dde2")

// Values (Chetty et al. 2026 candidate file; Opportunity Atlas). Percentiles of the national income distribution.
#let wh = 27.7     // upward mobility: adult income rank of children from low-income families raised in tract 80
#let nbr = 43.8    // average adult income rank of children raised in the 10 nearest tracts
#let axis-max = 60

#set page(width: 11in, height: 7.5in, margin: (x: 0.45in, top: 0.4in, bottom: 0.35in), fill: white)
#set text(font: ("Proxima Nova", "Avenir Next"), size: 10pt, fill: ink)
#set par(leading: 0.5em, justify: false)

// Header
#grid(columns: (1fr, auto), align: (left + bottom, right + bottom),
  {
    box(width: 8pt, height: 8pt, fill: orange, baseline: -0.5pt); h(6pt)
    text(9.5pt, weight: "semibold", fill: navy, tracking: 0.12em)[CINCINNATI #h(0.3em)·#h(0.3em) WINTON HILLS]
    v(0.15em)
    text(21pt, weight: "bold", fill: navy)[Winton Hills children grow up next to opportunity they don't share]
  },
  [],
)
#v(-0.35em)
#text(11.5pt, fill: muted)[Low-income children raised in Winton Hills do worse as adults than in any other candidate neighborhood in the Cincinnati area. In the neighborhoods around it, children do far better.]
#v(0.1em)
#line(length: 100%, stroke: 2.5pt + navy)
#v(-0.85em)
#line(length: 100%, stroke: 1pt + orange)
#v(0.3em)

#let bar(value, color, label, note) = {
  text(10.5pt, weight: "semibold")[#label]
  v(-0.35em)
  grid(columns: (1fr,), {
    let w = value / axis-max * 100%
    box(width: 100%, height: 30pt, {
      place(left + horizon, box(width: w, height: 30pt, fill: color, radius: (right: 3pt)))
      place(left + horizon, dx: w + 6pt,
        text(20pt, weight: "bold", fill: color)[#str(value)])
    })
  })
  v(-0.3em)
  text(9pt, fill: muted)[#note]
}

#let tile(big, small) = block(width: 100%, inset: (x: 10pt, y: 9pt), fill: rgb("#f2f5f9"),
  stroke: (top: 3pt + navy), {
    text(20pt, weight: "bold", fill: navy)[#big]
    linebreak()
    text(9pt, fill: ink)[#small]
  })

#grid(columns: (5.0in, 1fr), column-gutter: 0.4in,
  // Left: map
  {
    text(10.5pt, weight: "semibold", fill: navy)[Poorer than every neighbor]
    linebreak()
    text(9pt, fill: muted)[Winton Hills and the 10 nearest neighborhoods the study compares it to]
    v(0.1em)
    align(center, image("map.png", height: 4.3in))
  },
  // Right: gap chart and key numbers
  {
    text(10.5pt, weight: "semibold", fill: navy)[A 16-point opportunity gap]
    linebreak()
    text(9pt, fill: muted)[Average income as adults, as a national percentile (50th = middle)]
    v(0.7em)
    bar(wh, orange, [Low-income children raised in Winton Hills],
      [Lowest of all 33 Cincinnati-area candidate neighborhoods])
    v(0.6em)
    bar(nbr, navy, [Children raised in the 10 surrounding neighborhoods],
      [Includes St. Bernard and Finneytown, just outside the city limit])
    v(0.2em)
    // axis
    box(width: 100%, {
      line(length: 100%, stroke: 0.6pt + rule)
      for t in (0, 20, 40, 60) {
        place(left, dx: t / axis-max * 100% - (if t == 0 { 0pt } else if t == 60 { 12pt } else { 6pt }), dy: 3pt,
          text(8pt, fill: muted)[#t])
      }
    })
    v(1.5em)
    grid(columns: (1fr, 1fr, 1fr), column-gutter: 8pt,
      tile([2,069], [children live here, the most of any candidate inside the city]),
      tile([1,257], [aging public housing units on land CMHA already owns]),
      tile([\$34M], [local bond that unlocks about \$171M in federal funds]),
    )
  },
)

#v(1fr)
#line(length: 100%, stroke: 0.5pt + rule)
#v(-0.5em)
#text(7.5pt, fill: muted)[\* Outside the Cincinnati city limit. *Sources:* Chetty, Diamond, Foster, Katz, Porter, Staiger & Tach (2026), _Creating High-Opportunity Neighborhoods_, candidate-neighborhood file (Opportunity Atlas measures); American Community Survey 2019–23; Hamilton County Auditor parcel data; Census TIGER boundaries; author's cost model (see appendix). The surrounding-neighborhood figure averages all children who grew up there, as defined in the study. *Graphic:* Alexander McAllister.]
