// Generado con kn_cs.py; no editar a mano.
#let panel = rgb("#f4f6fa")
#let linea = rgb("#dde2ec")
#set document(title: "Typst: hoja de referencia rápida", author: "Mauricio Romero Torres")
#set page(paper: "a4", flipped: true, margin: (x: 1.1cm, top: 1.0cm, bottom: 1.0cm),
  footer: context [#set text(7pt, fill: luma(110)); Hoja de referencia del artículo «Typst» de MR-Web · mromerot.github.io/web/cyt/escrituraypublicacionacademica/typst.html #h(1fr) Compilada con Typst 0.15.0 el 30 de noviembre de 2026 · Mauricio Romero Torres])
#set text(lang: "es", size: 7.6pt)
#set par(leading: 0.5em, spacing: 0.6em)
#show raw: set text(size: 6.9pt)
#let bloque(titulo, color, cuerpo) = block(width: 100%, breakable: false, below: 0.55em)[
  #block(width: 100%, fill: color, inset: (x: 5pt, y: 3pt), radius: (top: 3pt), below: 0pt)[#text(fill: white, weight: "bold", size: 8.2pt, titulo)]
  #block(width: 100%, stroke: (paint: linea, thickness: 0.6pt), inset: 5pt, radius: (bottom: 3pt), above: 0pt, cuerpo)]
#let ej(src) = grid(columns: (1.15fr, 1fr), column-gutter: 6pt, row-gutter: 0pt,
  block(width: 100%, fill: panel, inset: 3pt, radius: 2pt, raw(src, lang: "typst")),
  block(width: 100%, inset: (x: 2pt, y: 3pt), eval(src, mode: "markup")))
#let cod(src) = block(width: 100%, fill: panel, inset: 3pt, radius: 2pt, raw(src))
#let sh(src) = block(width: 100%, fill: rgb("#0f1b33"), inset: 4pt, radius: 2pt, text(fill: rgb("#e9eef8"), raw(src, lang: "bash")))
#let nota(t) = text(size: 6.8pt, fill: luma(90), t)

#grid(columns: (auto, 1fr), column-gutter: 10pt, align: horizon,
  text(size: 20pt, weight: "bold", fill: rgb("#0a2f5c"), "Typst"),
  [#text(size: 11pt, weight: "bold", fill: rgb("#0a2f5c"))[Hoja de referencia rápida] \
   #text(size: 7.8pt, "Tres modos en un archivo: marcado (texto), matemáticas (entre $) y código (después de #). Las reglas set configuran y las reglas show transforman.")])
#v(2pt)
#columns(3, gutter: 9pt)[
#bloque("1 · Empezar", rgb("#0279b0"))[
  #sh("brew install typst          # macOS\nwinget install --id Typst.Typst  # Windows\ntypst compile doc.typ       # genera doc.pdf\ntypst watch doc.typ         # recompila al guardar\ntypst compile -f png doc.typ  # imagen\ntypst fonts                 # fuentes disponibles\ntypst init @preview/<plantilla>")
  #nota("Sin instalar: typst.app. Editor local: extensión Tinymist.")
]
#bloque("2 · Marcado", rgb("#0279b0"))[
  #ej("= Título\n== Subtítulo")
  #ej("*negrita*, _cursiva_ y `código`")
  #ej("- viñeta\n- otra\n+ numerada\n+ otra")
  #ej("/ Término: su definición")
  #ej("Línea uno \\\nlínea dos")
  #ej("#link(\"https://typst.app\")[Sitio de Typst]")
  #cod("// comentario de línea   /* de bloque */")
]
#bloque("3 · Matemáticas", rgb("#6b3fa0"))[
  #ej("En línea: $x^2 + y_1$")
  #ej("$ sum_(k=1)^n k = (n(n+1)) / 2 $")
  #ej("$ sqrt(x) dot alpha >= beta $")
  #ej("$ integral_0^1 f(x) dif x $")
  #nota("Con espacios dentro de $ … $ la fórmula va centrada en su propia línea.")
]
#colbreak()
#bloque("4 · Reglas set (configurar)", rgb("#0a2f5c"))[
  #cod("#set page(paper: \"a4\", margin: 2.5cm)\n#set text(lang: \"es\", size: 11pt)\n#set par(justify: true)\n#set heading(numbering: \"1.1\")")
  #nota("Rigen de ahí en adelante, hasta el final del bloque que las contiene.")
  #ej("#set text(fill: blue)\nTexto en azul")
]
#bloque("5 · Reglas show (transformar)", rgb("#0a2f5c"))[
  #ej("#show \"Typst\": smallcaps\nEscrito con Typst")
  #ej("#show heading: set text(fill: red)\n== Rojo")
  #cod("#show link: underline\n#show: plantilla.with(title: [Mi artículo])")
  #nota("La última forma aplica una plantilla a todo el documento.")
]
#bloque("6 · Figuras, tablas y referencias", rgb("#0279b0"))[
  #ej("#table(columns: 2,\n  [*Municipio*], [*Eventos*],\n  [Bucaramanga], [12])")
  #cod("#figure(\n  image(\"mapa.png\", width: 80%),\n  caption: [Mapa de amenaza.],\n) <fig-mapa>\nComo muestra la @fig-mapa ...")
  #nota("La etiqueta <…> marca; @… referencia y numera.")
]
#bloque("7 · Bibliografía", rgb("#0279b0"))[
  #cod("Según @garcia2024, ...\n#bibliography(\"referencias.bib\", style: \"apa\")")
  #nota("Acepta BibTeX (.bib), Hayagriva (.yml) y estilos CSL.")
]
#colbreak()
#bloque("8 · Código y datos", rgb("#d8572a"))[
  #ej("#let n = 3\nHay #n casos y #(n * 2) visitas.")
  #ej("#let saludo(x) = [Hola, *#x*.]\n#saludo(\"Ana\")")
  #ej("#for m in (\"Pasto\", \"Ipiales\") [#m · ]")
  #ej("#if 5 > 3 [Mayor] else [Menor]")
  #cod("#let datos = csv(\"municipios.csv\", row-type: dictionary)\n#for fila in datos [\n  #pagebreak(weak: true)\n  = Informe de #fila.municipio\n]")
  #nota("Un informe por fila: el ejemplo del tutorial del artículo.")
]
#bloque("9 · Paquetes y plantillas", rgb("#d8572a"))[
  #cod("#import \"@preview/charged-ieee:0.1.4\": ieee\n#show: ieee.with(title: [Mi artículo])")
  #nota("Fije la versión y consulte la vigente en Typst Universe.")
]
#bloque("10 · Typst desde Quarto", rgb("#d8572a"))[
  #cod("---\ntitle: \"Mi informe\"\nformat: typst\n---")
]
#bloque("11 · Errores frecuentes", rgb("#9e1f1a"))[
  #list([*Olvidar el `#`*: `set text(...)` sin él se imprime como texto.], [*Paquetes con versiones viejas* copiados de tutoriales antiguos.], [*Fuentes no instaladas*: Typst avisa y usa otra; el PDF cambia.], [*Dar por hecho que la revista lo acepta*: confírmelo antes.])
]
]
