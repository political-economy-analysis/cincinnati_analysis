// Op-ed: same theme as the memo (memo/memo.typ): Proxima Nova, city navy #00457c + orange #fb7120,
// skyline masthead. No city logo: an op-ed is the author's own voice, not an official city statement.
#let navy = rgb("#00457c")
#let orange = rgb("#fb7120")
#let sans = ("Proxima Nova", "Avenir Next", "Helvetica Neue")

#set document(title: "Op-ed: Winton Hills")
#set page(
  paper: "us-letter",
  margin: (x: 1.05in, top: 0.95in, bottom: 0.95in),
  footer: context {
    line(length: 100%, stroke: 0.5pt + navy)
    v(-0.4em)
    set text(font: sans, size: 7.5pt, fill: luma(90))
    [Op-ed · Winton Hills · Data graphic and appendix submitted separately]
    h(1fr)
    counter(page).display()
  },
)
#set text(font: sans, size: 10.5pt, top-edge: 0.8em, bottom-edge: -0.2em)
#set par(justify: false, leading: 0.5em, spacing: 1.05em)

#place(top + left, dx: -1.05in, dy: -0.95in,
  box(width: 8.5in, height: 1.75in, clip: true, {
    place(top + left, image("/memo/assets/skyline_banner.png", width: 8.5in, height: 1.75in, fit: "cover"))
    place(top + left, rect(width: 100%, height: 100%, stroke: none,
      fill: gradient.linear(navy.transparentize(10%), navy.transparentize(55%), navy.transparentize(100%), angle: 0deg)))
    place(bottom + left, dx: 1.05in, dy: -0.28in, {
      set text(font: sans, fill: white)
      text(22pt, weight: "bold", tracking: 0.18em)[OP-ED]
    })
    place(bottom + left, rect(width: 100%, height: 4pt, fill: orange, stroke: none))
  }))
#v(1.75in - 0.95in + 0.2in)

#block(below: 0.6em, {
  box(width: 7pt, height: 7pt, fill: orange, baseline: -0.5pt)
  h(6pt)
  text(size: 9pt, weight: "semibold", fill: navy, tracking: 0.12em)[CINCINNATI · WINTON HILLS]
})
#block(below: 0.7em, {set par(leading: 0.28em); text(size: 21pt, weight: "bold", fill: navy, hyphenate: false)[#include "oped_headline.typ"]})
#text(size: 10pt, fill: luma(70))[#{include "oped_byline.typ"} · December 10, 2026]
#v(0.2em)
#line(length: 100%, stroke: 1.5pt + orange)
#v(0.3em)

#include "oped_body.typ"
