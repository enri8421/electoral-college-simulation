// A compact title block with no empty affiliation or email rows.
#let article(doc, ..metadata) = {
  let meta = metadata.named()
  let authors = meta.at("authors", default: ())
  set document(
    title: meta.at("title", default: none),
    author: authors.map(author => content-to-string(author.name)).join(", "),
  )
  set text(
    font: meta.at("font", default: ("Libertinus Serif",)),
    size: meta.at("fontsize", default: 11pt),
    lang: "en",
    region: "GB",
  )
  set par(justify: true, leading: 0.62em)
  set heading(numbering: meta.at("sectionnumbering", default: "1.1"))
  block(below: 12pt, width: 100%)[
    #text(size: 21pt, weight: "bold", fill: rgb("#183a56"))[#meta.at("title")]
    #v(4pt)
    #text(size: 12pt, fill: rgb("#52616e"))[#meta.at("subtitle")]
    #v(9pt)
    #for (index, author) in authors.enumerate() {
      if index > 0 { [, ] }
      author.name
    }
    #h(1fr)
    #text(size: 9pt, fill: rgb("#68727a"))[#meta.at("date")]
  ]
  block(below: 10pt, inset: 10pt, fill: rgb("#f5f7f9"), radius: 2pt)[
    #set text(size: 10pt)
    #text(weight: "bold", fill: rgb("#183a56"))[Abstract] #h(0.5em) #meta.at("abstract")
  ]
  doc
}
