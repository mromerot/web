"""Hoja de referencia rápida (cheat sheet) de Typst para MR-Web: una sola fuente para el HTML y el PDF.

Uso (desde la carpeta MR-Web):
    python cyt/data/typst/cheatsheet/construir_cheatsheet.py
Produce:
    cyt/escrituraypublicacionacademica/_typst-cheatsheet.html  fragmento HTML puro, incluido al final del artículo
    cyt/data/typst/cheatsheet/typst-cheatsheet.typ              fuente Typst de la versión imprimible
    cyt/escrituraypublicacionacademica/typst-cheatsheet.pdf     PDF A4 apaisado
Cada ejemplo «ej» se compila con Typst a SVG: el resultado que muestra la hoja lo produce el mismo código.
Usa el constructor común _resumen-visual/kn_cs.py. Requiere Typst (probado con 0.15.0).
No edites a mano los archivos generados: cambia BLOQUES y vuelve a construir.
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]                     # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_cs                                                    # constructor común de las hojas

VERSION = kn_cs.version_typst()
FECHA = '30 de noviembre de 2026'
URL_ART = 'mromerot.github.io/web/cyt/escrituraypublicacionacademica/typst.html'

# (título, color, [(tipo, texto, nota)]) · tipo: ej = código + resultado compilado; cod = solo código; sh = terminal; li = lista
BLOQUES = [
 ('Empezar', '#0279b0', [
  ('sh', 'brew install typst          # macOS\nwinget install --id Typst.Typst  # Windows\ntypst compile doc.typ       # genera doc.pdf\ntypst watch doc.typ         # recompila al guardar\ntypst compile -f png doc.typ  # imagen\ntypst fonts                 # fuentes disponibles\ntypst init @preview/<plantilla>', 'Sin instalar: typst.app. Editor local: extensión Tinymist.')]),
 ('Marcado', '#0279b0', [
  ('ej', '= Título\n== Subtítulo', None),
  ('ej', '*negrita*, _cursiva_ y `código`', None),
  ('ej', '- viñeta\n- otra\n+ numerada\n+ otra', None),
  ('ej', '/ Término: su definición', None),
  ('ej', 'Línea uno \\\nlínea dos', None),
  ('ej', '#link("https://typst.app")[Sitio de Typst]', None),
  ('cod', '// comentario de línea   /* de bloque */', None)]),
 ('Matemáticas', '#6b3fa0', [
  ('ej', 'En línea: $x^2 + y_1$', None),
  ('ej', '$ sum_(k=1)^n k = (n(n+1)) / 2 $', None),
  ('ej', '$ sqrt(x) dot alpha >= beta $', None),
  ('ej', '$ integral_0^1 f(x) dif x $', 'Con espacios dentro de $ … $ la fórmula va centrada en su propia línea.')]),
 ('Reglas set (configurar)', '#0a2f5c', [
  ('cod', '#set page(paper: "a4", margin: 2.5cm)\n#set text(lang: "es", size: 11pt)\n#set par(justify: true)\n#set heading(numbering: "1.1")', 'Rigen de ahí en adelante, hasta el final del bloque que las contiene.'),
  ('ej', '#set text(fill: blue)\nTexto en azul', None)]),
 ('Reglas show (transformar)', '#0a2f5c', [
  ('ej', '#show "Typst": smallcaps\nEscrito con Typst', None),
  ('ej', '#show heading: set text(fill: red)\n== Rojo', None),
  ('cod', '#show link: underline\n#show: plantilla.with(title: [Mi artículo])', 'La última forma aplica una plantilla a todo el documento.')]),
 ('Figuras, tablas y referencias', '#0279b0', [
  ('ej', '#table(columns: 2,\n  [*Municipio*], [*Eventos*],\n  [Bucaramanga], [12])', None),
  ('cod', '#figure(\n  image("mapa.png", width: 80%),\n  caption: [Mapa de amenaza.],\n) <fig-mapa>\nComo muestra la @fig-mapa ...', 'La etiqueta <…> marca; @… referencia y numera.')]),
 ('Bibliografía', '#0279b0', [
  ('cod', 'Según @garcia2024, ...\n#bibliography("referencias.bib", style: "apa")', 'Acepta BibTeX (.bib), Hayagriva (.yml) y estilos CSL.')]),
 ('Código y datos', '#d8572a', [
  ('ej', '#let n = 3\nHay #n casos y #(n * 2) visitas.', None),
  ('ej', '#let saludo(x) = [Hola, *#x*.]\n#saludo("Ana")', None),
  ('ej', '#for m in ("Pasto", "Ipiales") [#m · ]', None),
  ('ej', '#if 5 > 3 [Mayor] else [Menor]', None),
  ('cod', '#let datos = csv("municipios.csv", row-type: dictionary)\n#for fila in datos [\n  #pagebreak(weak: true)\n  = Informe de #fila.municipio\n]', 'Un informe por fila: el ejemplo del tutorial del artículo.')]),
 ('Paquetes y plantillas', '#d8572a', [
  ('cod', '#import "@preview/charged-ieee:0.1.4": ieee\n#show: ieee.with(title: [Mi artículo])', 'Fije la versión y consulte la vigente en Typst Universe.')]),
 ('Typst desde Quarto', '#d8572a', [
  ('cod', '---\ntitle: "Mi informe"\nformat: typst\n---', None)]),
 ('Errores frecuentes', '#9e1f1a', [
  ('li', '*Olvidar el `#`*: `set text(...)` sin él se imprime como texto.\n*Paquetes con versiones viejas* copiados de tutoriales antiguos.\n*Fuentes no instaladas*: Typst avisa y usa otra; el PDF cambia.\n*Dar por hecho que la revista lo acepta*: confírmelo antes.', None)]),
]


H = dict(
    titulo='Typst',
    intro_html='Tres modos en un archivo: <strong>marcado</strong> (texto), <strong>matemáticas</strong> (entre <code>$</code>) y <strong>código</strong> (después de <code>#</code>). Las reglas <code>set</code> configuran y las reglas <code>show</code> transforman.',
    pie=f'Los resultados se compilaron con Typst {VERSION} a partir del mismo código que muestran ({FECHA}). Pasa el cursor por un código para copiarlo.',
    bloques=BLOQUES,
    render=kn_cs.render_typst())

if __name__ == '__main__':
    kn_cs.escribir_html(H, RAIZ / 'cyt/escrituraypublicacionacademica/_typst-cheatsheet.html')
    kn_cs.escribir_pdf(H, Path(__file__).with_name('typst-cheatsheet.typ'), RAIZ / 'cyt/escrituraypublicacionacademica/typst-cheatsheet.pdf', RAIZ,
                       cortes={4, 8}, pie_pdf=f'Hoja de referencia del artículo «Typst» de MR-Web · {URL_ART} #h(1fr) Compilada con Typst {VERSION} el {FECHA} · Mauricio Romero Torres')
