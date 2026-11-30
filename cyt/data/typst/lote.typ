#set text(lang: "es")
#let datos = csv("municipios.csv", row-type: dictionary)
#for fila in datos [
  #pagebreak(weak: true)
  = Informe de #fila.municipio
  En #fila.anio se registraron #fila.eventos eventos.
]
