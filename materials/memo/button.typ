// Dashboard button shared by the masthead and the body (city navy, orange accents).
#let dash-url = "https://political-economy-analysis.github.io/cincinnati_analysis/"
#let dashbtn(label: "Interactive dashboard", size: 9.5pt) = link(dash-url,
  box(fill: rgb("#00457c"), radius: 0.42 * size, inset: (x: 1.15 * size, y: 0.72 * size),
      stroke: (bottom: 0.26 * size + rgb("#fb7120")), {
    set text(font: ("Proxima Nova", "Avenir Next"), size: size, weight: "semibold", fill: white, tracking: 0.04em)
    upper(label)
    h(0.6 * size)
    box(baseline: 0.1 * size, polygon(fill: rgb("#fb7120"), stroke: none,
      (0pt, 0pt), (0.72 * size, 0.42 * size), (0pt, 0.84 * size)))
  }))
