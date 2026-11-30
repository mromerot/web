// Generado con kn_cs.py; no editar a mano.
#let panel = rgb("#f4f6fa")
#let linea = rgb("#dde2ec")
#set document(title: "Base de datos RAG: hoja de referencia rápida", author: "Mauricio Romero Torres")
#set page(paper: "a4", flipped: true, margin: (x: 1.1cm, top: 1.0cm, bottom: 1.0cm),
  footer: context [#set text(7pt, fill: luma(110)); Hoja de referencia del artículo «Base de datos RAG» de MR-Web · mromerot.github.io/web/datascience/base-datos-rag.html #h(1fr) Consultas ejecutadas con SQLite 3.51.0 el 30 de noviembre de 2026 · Mauricio Romero Torres])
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
  text(size: 20pt, weight: "bold", fill: rgb("#0a2f5c"), "Base de datos RAG"),
  [#text(size: 11pt, weight: "bold", fill: rgb("#0a2f5c"))[Hoja de referencia rápida] \
   #text(size: 7.8pt, "Siete pasos: preguntas de prueba, inventario, extracción, fragmentos con archivo y página, índice, respuesta con cita y evaluación. Empieza léxico (FTS5), mide y añade embeddings si la medición lo pide.")])
#v(2pt)
#columns(3, gutter: 9pt)[
#bloque("1 · Instalación", rgb("#0279b0"))[
  #sh("brew install poppler            # macOS: pdftotext\napt install poppler-utils       # Debian/Ubuntu\npython3 -m venv .venv && source .venv/bin/activate\npip install fastembed numpy     # capa vectorial (opcional)\npip install anthropic           # generación con cita (opcional)")
  #nota("Probado con Python 3.13.9, SQLite 3.51.0 y pdftotext 26.04.0. El índice léxico no necesita pip.")
]
#bloque("2 · Los cinco programas del tutorial", rgb("#0279b0"))[
  #sh("python rag_indexar.py corpus rag.db          # pasos 2 a 5\npython rag_indexar.py corpus rag.db --palabras 300 --solape 45\npython rag_buscar.py rag.db \"consulta es + en\" --k 5\npython rag_vectorial.py rag.db               # embeddings\npython rag_vectorial.py rag.db \"pregunta\" --modo hibrido\npython rag_evaluar.py rag.db preguntas.csv --modo lexico\npython rag_preguntar.py rag.db \"pregunta\" --consulta \"palabras clave\"")
  #nota("Código en datascience/data/rag/tutorial/ del repositorio. rag_preguntar.py no se ejecutó (sin crédito en la API).")
]
#bloque("3 · Esquema SQLite + FTS5", rgb("#0a2f5c"))[
  #cod("CREATE TABLE documentos (id INTEGER PRIMARY KEY,\n  archivo TEXT, sha256 TEXT UNIQUE,\n  paginas INTEGER, paginas_sin_texto INTEGER);\nCREATE TABLE fragmentos (id INTEGER PRIMARY KEY,\n  doc_id INTEGER REFERENCES documentos(id),\n  pagina INTEGER, texto TEXT);\nCREATE VIRTUAL TABLE fragmentos_fts USING fts5(\n  texto, content='fragmentos', content_rowid='id',\n  tokenize='unicode61 remove_diacritics 2');")
  #nota("Cada fragmento conserva documento y página: eso es lo que permite citar.")
]
#colbreak()
#bloque("4 · Consultas FTS5", rgb("#0a2f5c"))[
  #cod("CREATE VIRTUAL TABLE t USING fts5(texto,\n  tokenize='unicode61 remove_diacritics 2');\nINSERT INTO t(texto) VALUES\n ('La lluvia intensa activó un deslizamiento en la vía.'),\n ('El sistema de alerta temprana avisó de la inundacion a tiempo.'),\n ('El mapa de amenaza por inundación orienta el ordenamiento.'),\n ('Gestión del riesgo de desastres y deslizamientos en Colombia.');")
  #nota("Tabla de ejemplo sobre la que se ejecutan las consultas de este bloque.")
  #cod("SELECT rowid, texto FROM t\nWHERE t MATCH 'inundación';")
  #nota("Sin tildes en el índice: encuentra «inundacion» e «inundación».")
  #cod("SELECT rowid, round(bm25(t), 2) AS bm25\nFROM t WHERE t MATCH 'lluvia OR deslizamiento OR riesgo'\nORDER BY bm25(t);")
  #nota("bm25() es negativo: menor = mejor. Sin OR, las palabras se unen con AND.")
  #cod("SELECT rowid FROM t\nWHERE t MATCH '\"alerta temprana\"';")
  #nota("Frase exacta entre comillas dobles.")
  #cod("SELECT rowid, texto FROM t\nWHERE t MATCH 'desliz*';")
  #nota("Prefijo: deslizamiento, deslizamientos.")
  #cod("SELECT rowid FROM t\nWHERE t MATCH 'NEAR(lluvia deslizamiento, 5)';")
  #nota("Las dos palabras a 5 o menos de distancia.")
  #cod("SELECT snippet(t, 0, '[', ']', '…', 5) AS fragmento\nFROM t WHERE t MATCH 'alerta';")
  #nota("Extracto con la coincidencia marcada.")
]
#bloque("5 · Parámetros de partida", rgb("#d8572a"))[
  #table(columns: 3, stroke: 0.4pt + linea, inset: 3pt, [*Parámetro*], [*Valor de partida*], [*Fuente*], [Tamaño del fragmento], [150 a 500 palabras], [Tutorial: 180; RAG-GRD: 300 a 500], [Solape], [15 % a 25 %], [Tutorial: 40 de 180; RAG-GRD: 15 %], [Fragmentos entregados (k)], [5], [Más no es mejor (Liu et al., 2024)], [Constante de RRF (c)], [60], [Cormack et al. (2009)], [Texto máximo del modelo de embeddings], [128 tokens (MiniLM del tutorial)], [Ficha del modelo en Hugging Face], [Corpus que cabe sin RAG], [menos de ~200 000 tokens], [Anthropic (2024)], [Preguntas de prueba], [10 a 30, con algunas reservadas], [Propuesta del artículo])
]
#bloque("6 · Métricas de evaluación", rgb("#d8572a"))[
  #table(columns: 3, stroke: 0.4pt + linea, inset: 3pt, [*Métrica*], [*Qué mide*], [*Cómo*], [Acierto\@k], [La fuente correcta está entre los k primeros], [Pregunta con archivo y página esperados], [MRR], [Qué tan arriba sale la primera fuente correcta], [Promedio de 1/posición; 0 si no aparece], [Fidelidad], [La respuesta solo dice lo que dicen los fragmentos], [Modelo como juez (RAGAS) y revisión humana], [Pertinencia], [La respuesta contesta la pregunta], [Modelo como juez (RAGAS)])
  #nota("RAGAS: Es et al. (2024). Un juez automático compara versiones; no reemplaza leer una muestra.")
]
#colbreak()
#bloque("7 · Lista de verificación de los siete pasos", rgb("#6b3fa0"))[
  #list(marker: [☐], [1\. Hay de 10 a 30 preguntas de prueba con documento y página de la respuesta], [2\. Cada PDF tiene huella SHA-256 y, si existe, DOI o ID de la hoja], [3\. Las páginas sin texto están marcadas y los escaneados pasaron por OCR], [4\. Ningún fragmento quedó sin archivo y página], [5\. El índice responde en menos de un segundo], [6\. Cada afirmación de la respuesta lleva cita], [7\. Se midió el acierto\@5 y se indexa solo lo nuevo])
]
#bloque("8 · Errores frecuentes", rgb("#9e1f1a"))[
  #list([*Pregunta en español, PDF en inglés*: consulta con palabras clave en los dos idiomas o embeddings multilingües.], [*Listas de referencias entre los primeros resultados*: corta el texto después de «References».], [*`fts5: syntax error`*: limpia la pregunta y pon cada palabra entre comillas.], [*Ningún resultado*: FTS5 usa AND por defecto; une con OR.], [*Palabras cortadas o pegadas*: limpia los guiones de corte; prueba `pdftotext -layout`.], [*Duplicados*: detecta copias por SHA-256.], [*Fiarse de la cita*: lee el fragmento citado antes de usar una cifra.])
]
#bloque("9 · Fragmentos para Claude con cita", rgb("#8a93a6"))[
  #cod("{\"type\": \"search_result\",\n \"source\": \"sendai_es.pdf#page=12\",\n \"title\": \"sendai_es.pdf, p. 12\",\n \"content\": [{\"type\": \"text\", \"text\": \"...\"}],\n \"citations\": {\"enabled\": true}}")
  #nota("No ejecutado. La respuesta trae, en cada frase citada, title, cited_text y search_result_index (documentación de la API de Claude, consultada el 30/11/2026).")
]
]
