// Palette taken from the City of Cincinnati website stylesheet (cincinnati-oh.gov, site-new.css):
//   primary navy #00457c, deep navy #003b64, mid blue #1a6196, sky #00aeef, accent orange #fb7120.
// Typeface: Proxima Nova, the face the city site uses throughout. Logo: the site header logo (defaultLogo.png).
#import "button.typ": dashbtn
#let navy = rgb("#00457c")
#let deep = rgb("#003b64")
#let orange = rgb("#fb7120")
#let sans = ("Proxima Nova", "Avenir Next", "Helvetica Neue")

#set document(title: "Policy memo: Winton Hills")
#set page(
  paper: "us-letter",
  margin: (x: 1.05in, top: 0.95in, bottom: 0.95in),
  footer: context {
    line(length: 100%, stroke: 0.5pt + navy)
    v(-0.4em)
    set text(font: sans, size: 7.5pt, fill: luma(90))
    h(1fr)
    counter(page).display()
  },
)
#set text(font: sans, size: 10.5pt, top-edge: 0.8em, bottom-edge: -0.2em)
#set par(justify: false, leading: 0.42em, spacing: 0.95em)
#set list(spacing: 0.55em, marker: text(fill: navy)[•])
#set enum(spacing: 0.55em, numbering: n => text(font: sans, size: 9.5pt, weight: "semibold", fill: navy)[#n.])
#show heading: it => {
  v(0.6em)
  block(below: 0.45em, {
    box(width: 7pt, height: 7pt, fill: orange, baseline: -0.5pt)
    h(6pt)
    text(font: sans, size: 11.5pt, weight: "semibold", fill: navy, tracking: 0.02em, upper(it.body))
  })
}
#show strong: set text(weight: "semibold")
#show link: it => if type(it.body) == content and it.body.func() == box { it } else { underline(text(fill: rgb("#0645ad"), it)) }
#let horizontalrule = line(length: 100%, stroke: 1.5pt + orange)
#let divider() = line(length: 100%, stroke: 1.5pt + orange)

// Masthead: full-bleed skyline photo with a navy wash and title, then dashboard button row and color rules
#place(top + left, dx: -1.05in, dy: -0.95in,
  box(width: 8.5in, height: 1.75in, clip: true, {
    place(top + left, image("assets/skyline_banner.png", width: 8.5in, height: 1.75in, fit: "cover"))
    place(top + left, rect(width: 100%, height: 100%, stroke: none,
      fill: gradient.linear(navy.transparentize(10%), navy.transparentize(55%), navy.transparentize(100%), angle: 0deg)))
    place(bottom + left, dx: 1.05in, dy: -0.28in, {
      set text(font: sans, fill: white)
      text(22pt, weight: "bold", tracking: 0.18em)[MEMORANDUM]
    })
    place(bottom + left, rect(width: 100%, height: 4pt, fill: orange, stroke: none))
  }))
#v(1.75in - 0.95in + 0.15in)
#grid(columns: (auto, 1fr), align: (left + horizon, right + horizon),
  [],
  dashbtn(),
)
#v(0.1em)
#include "memo_body.typ"
