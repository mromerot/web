"""Hoja de referencia rápida (cheat sheet) del artículo «Base de datos RAG» de MR-Web: una sola fuente para el HTML y el PDF.

Uso (desde la carpeta MR-Web):
    python datascience/data/rag/cheatsheet/construir_cheatsheet.py
Produce:
    datascience/_base-datos-rag-cheatsheet.html   fragmento HTML puro, incluido al final del artículo
    datascience/data/rag/cheatsheet/base-datos-rag-cheatsheet.typ   fuente Typst de la versión imprimible
    datascience/base-datos-rag-cheatsheet.pdf     PDF A4 apaisado
Cada ejemplo «ej» es una consulta SQL que se ejecuta con sqlite3 sobre la tabla de ejemplo del bloque 4:
el resultado que muestra la hoja lo produce el mismo código. Usa el constructor común _resumen-visual/kn_cs.py.
No edites a mano los archivos generados: cambia BLOQUES y vuelve a construir.
"""
import html
import sqlite3
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]                     # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_cs

FECHA = '30 de noviembre de 2026'
URL_ART = 'mromerot.github.io/web/datascience/base-datos-rag.html'
SQLITE = sqlite3.sqlite_version

DEMO = """CREATE VIRTUAL TABLE t USING fts5(texto,
  tokenize='unicode61 remove_diacritics 2');
INSERT INTO t(texto) VALUES
 ('La lluvia intensa activó un deslizamiento en la vía.'),
 ('El sistema de alerta temprana avisó de la inundacion a tiempo.'),
 ('El mapa de amenaza por inundación orienta el ordenamiento.'),
 ('Gestión del riesgo de desastres y deslizamientos en Colombia.');"""


def render_sql(txt, k):
    """Ejecuta la consulta sobre la tabla de ejemplo y devuelve el resultado como tabla HTML."""
    con = sqlite3.connect(':memory:')
    con.executescript(DEMO)
    cur = con.execute(txt)
    cols = [d[0] for d in cur.description]
    filas = cur.fetchall()
    if not filas:
        sys.exit(f'La consulta {k} no devolvió filas: revisa el ejemplo.')
    cab = ''.join(f'<th>{html.escape(c)}</th>' for c in cols)
    cuerpo = ''.join('<tr>' + ''.join(f'<td>{html.escape(str(v))}</td>' for v in f) + '</tr>' for f in filas)
    return f'<table style="font-size:11px"><thead><tr>{cab}</tr></thead><tbody>{cuerpo}</tbody></table>'


BLOQUES = [
 ('Instalación', '#0279b0', [
  ('sh', 'brew install poppler            # macOS: pdftotext\napt install poppler-utils       # Debian/Ubuntu\npython3 -m venv .venv && source .venv/bin/activate\npip install fastembed numpy     # capa vectorial (opcional)\npip install anthropic           # generación con cita (opcional)',
   'Probado con Python 3.13.9, SQLite 3.51.0 y pdftotext 26.04.0. El índice léxico no necesita pip.')]),
 ('Los cinco programas del tutorial', '#0279b0', [
  ('sh', 'python rag_indexar.py corpus rag.db          # pasos 2 a 5\npython rag_indexar.py corpus rag.db --palabras 300 --solape 45\npython rag_buscar.py rag.db "consulta es + en" --k 5\npython rag_vectorial.py rag.db               # embeddings\npython rag_vectorial.py rag.db "pregunta" --modo hibrido\npython rag_evaluar.py rag.db preguntas.csv --modo lexico\npython rag_preguntar.py rag.db "pregunta" --consulta "palabras clave"',
   'Código en datascience/data/rag/tutorial/ del repositorio. rag_preguntar.py no se ejecutó (sin crédito en la API).')]),
 ('Esquema SQLite + FTS5', '#0a2f5c', [
  ('cod', "CREATE TABLE documentos (id INTEGER PRIMARY KEY,\n  archivo TEXT, sha256 TEXT UNIQUE,\n  paginas INTEGER, paginas_sin_texto INTEGER);\nCREATE TABLE fragmentos (id INTEGER PRIMARY KEY,\n  doc_id INTEGER REFERENCES documentos(id),\n  pagina INTEGER, texto TEXT);\nCREATE VIRTUAL TABLE fragmentos_fts USING fts5(\n  texto, content='fragmentos', content_rowid='id',\n  tokenize='unicode61 remove_diacritics 2');",
   'Cada fragmento conserva documento y página: eso es lo que permite citar.')]),
 ('Consultas FTS5', '#0a2f5c', [
  ('cod', DEMO, 'Tabla de ejemplo sobre la que se ejecutan las consultas de este bloque.'),
  ('ej', "SELECT rowid, texto FROM t\nWHERE t MATCH 'inundación';", 'Sin tildes en el índice: encuentra «inundacion» e «inundación».'),
  ('ej', "SELECT rowid, round(bm25(t), 2) AS bm25\nFROM t WHERE t MATCH 'lluvia OR deslizamiento OR riesgo'\nORDER BY bm25(t);", 'bm25() es negativo: menor = mejor. Sin OR, las palabras se unen con AND.'),
  ('ej', "SELECT rowid FROM t\nWHERE t MATCH '\"alerta temprana\"';", 'Frase exacta entre comillas dobles.'),
  ('ej', "SELECT rowid, texto FROM t\nWHERE t MATCH 'desliz*';", 'Prefijo: deslizamiento, deslizamientos.'),
  ('ej', "SELECT rowid FROM t\nWHERE t MATCH 'NEAR(lluvia deslizamiento, 5)';", 'Las dos palabras a 5 o menos de distancia.'),
  ('ej', "SELECT snippet(t, 0, '[', ']', '…', 5) AS fragmento\nFROM t WHERE t MATCH 'alerta';", 'Extracto con la coincidencia marcada.')]),
 ('Parámetros de partida', '#d8572a', [
  ('tabla', 'Parámetro | Valor de partida | Fuente\nTamaño del fragmento | 150 a 500 palabras | Tutorial: 180; RAG-GRD: 300 a 500\nSolape | 15 % a 25 % | Tutorial: 40 de 180; RAG-GRD: 15 %\nFragmentos entregados (k) | 5 | Más no es mejor (Liu et al., 2024)\nConstante de RRF (c) | 60 | Cormack et al. (2009)\nTexto máximo del modelo de embeddings | 128 tokens (MiniLM del tutorial) | Ficha del modelo en Hugging Face\nCorpus que cabe sin RAG | menos de ~200 000 tokens | Anthropic (2024)\nPreguntas de prueba | 10 a 30, con algunas reservadas | Propuesta del artículo', None)]),
 ('Métricas de evaluación', '#d8572a', [
  ('tabla', 'Métrica | Qué mide | Cómo\nAcierto@k | La fuente correcta está entre los k primeros | Pregunta con archivo y página esperados\nMRR | Qué tan arriba sale la primera fuente correcta | Promedio de 1/posición; 0 si no aparece\nFidelidad | La respuesta solo dice lo que dicen los fragmentos | Modelo como juez (RAGAS) y revisión humana\nPertinencia | La respuesta contesta la pregunta | Modelo como juez (RAGAS)', 'RAGAS: Es et al. (2024). Un juez automático compara versiones; no reemplaza leer una muestra.')]),
 ('Lista de verificación de los siete pasos', '#6b3fa0', [
  ('check', '1. Hay de 10 a 30 preguntas de prueba con documento y página de la respuesta\n2. Cada PDF tiene huella SHA-256 y, si existe, DOI o ID de la hoja\n3. Las páginas sin texto están marcadas y los escaneados pasaron por OCR\n4. Ningún fragmento quedó sin archivo y página\n5. El índice responde en menos de un segundo\n6. Cada afirmación de la respuesta lleva cita\n7. Se midió el acierto@5 y se indexa solo lo nuevo', None)]),
 ('Errores frecuentes', '#9e1f1a', [
  ('li', '*Pregunta en español, PDF en inglés*: consulta con palabras clave en los dos idiomas o embeddings multilingües.\n*Listas de referencias entre los primeros resultados*: corta el texto después de «References».\n*`fts5: syntax error`*: limpia la pregunta y pon cada palabra entre comillas.\n*Ningún resultado*: FTS5 usa AND por defecto; une con OR.\n*Palabras cortadas o pegadas*: limpia los guiones de corte; prueba `pdftotext -layout`.\n*Duplicados*: detecta copias por SHA-256.\n*Fiarse de la cita*: lee el fragmento citado antes de usar una cifra.', None)]),
 ('Fragmentos para Claude con cita', '#8a93a6', [
  ('cod', '{"type": "search_result",\n "source": "sendai_es.pdf#page=12",\n "title": "sendai_es.pdf, p. 12",\n "content": [{"type": "text", "text": "..."}],\n "citations": {"enabled": true}}',
   'No ejecutado. La respuesta trae, en cada frase citada, title, cited_text y search_result_index (documentación de la API de Claude, consultada el 30/11/2026).')]),
]

H = dict(
    titulo='Base de datos RAG',
    intro_html='Siete pasos: <strong>preguntas de prueba</strong>, inventario, extracción, <strong>fragmentos con archivo y página</strong>, índice, respuesta con cita y <strong>evaluación</strong>. Empieza léxico (FTS5), mide y añade embeddings si la medición lo pide.',
    pie=f'Las consultas del bloque 4 se ejecutaron con SQLite {SQLITE} sobre la tabla de ejemplo que muestran ({FECHA}). Pasa el cursor por un código para copiarlo.',
    bloques=BLOQUES,
    render=render_sql)

if __name__ == '__main__':
    kn_cs.escribir_html(H, RAIZ / 'datascience/_base-datos-rag-cheatsheet.html')
    kn_cs.escribir_pdf(H, Path(__file__).with_name('base-datos-rag-cheatsheet.typ'), RAIZ / 'datascience/base-datos-rag-cheatsheet.pdf', RAIZ,
                       cortes={4, 7}, ej_typst=False,
                       pie_pdf=f'Hoja de referencia del artículo «Base de datos RAG» de MR-Web · {URL_ART} #h(1fr) Consultas ejecutadas con SQLite {SQLITE} el {FECHA} · Mauricio Romero Torres')
