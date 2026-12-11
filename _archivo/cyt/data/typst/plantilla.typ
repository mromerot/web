#import "@preview/charged-ieee:0.1.4": ieee

#show: ieee.with(
  title: [Mi artículo],
  authors: ((name: "Autor/a", email: "autor@ejemplo.org"),),
)

Texto con una cita @garcia2024.

#bibliography("referencias.bib", style: "apa")
