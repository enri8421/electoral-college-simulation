// Small shared styling rules; the title block is in typst-template.typ.
#set bibliography(title: none)
#show heading: set text(font: "Libertinus Serif", fill: rgb("#183a56"))
#show link: set text(fill: rgb("#225b82"))
#set page(
  header: none,
  footer: context align(center, text(size: 8pt, fill: rgb("#68727a"))[#counter(page).display("1")]),
)
