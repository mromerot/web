# MR-Web

Sitio Quarto personal de Mauricio Romero Torres, publicado en <https://mromerot.github.io/web/> desde la carpeta `docs/` de la rama `main`. No es un blog: es un sistema personal de aprendizaje, investigación, curaduría y documentación técnica. La página [Acerca de](acerca/index.qmd) explica sus objetivos y sus tipos de contenido; léela antes de crear o reorganizar contenido.

## Migración al portal (desde 2026-12-10)

- **Los artículos nuevos van al portal** «Sistema de conocimiento» (`../mromerot.github.io`), no aquí (skill `articulo-kn`).
- **Páginas ya migradas:** todas las de `_migradas.yml` (desde la Fase 3, casi todo el sitio). Su versión viva está en el portal y se edita allá. Aquí, `_scripts/redirecciones.py` (post-render de `_quarto.yml`) reemplaza su `docs/*.html` por una redirección al portal después de cada render. No borrar su `.qmd` todavía.
- **Quedan aquí** solo el curso de R (`math-stats/R/`) y `acerca/index.qmd`; se siguen editando aquí.
- **Fuente todavía aquí, página en el portal:** los artículos que un generador escribe o lee (`grd/politica-publica/plan-nacional-desarrollo.qmd`, `datascience/cienciadedatos.qmd`, el curso de escritura, `cyt/prospectiva-ctei.qmd`) y los que el portal ejecuta como notebook (`cyt/github-innovacion-grd.qmd`, `datascience/graficas-python-r.qmd`). Se editan aquí y se reconvierten desde el portal (ver su `CLAUDE.md`). Los generadores de resúmenes visuales también siguen aquí: tras regenerar uno, `python3 scripts/html_mrweb.py` en el portal.
- `_migradas.yml` lo escribe el portal (`scripts/redirecciones_web.py`): no editarlo a mano.

## Tipos de contenido

- **Artículos KN**, con 10 secciones fijas, ficha, resumen visual y registro de actualización:
  - **KN-REV**: revisión de conocimiento. ¿Qué se sabe y qué está en disputa?
  - **KN-MTH**: metodología, herramienta o curso. ¿Cómo se hace?
  - **KN-CS**: estudio de caso. ¿Qué pasó cuando se hizo aquí?
- **Páginas de apoyo**, que no llevan las 10 secciones: portadas temáticas (las fichas de amenaza de `grd/*/`), índices de sección (`index.qmd`), referencia (glosarios, listas de enlaces), traducciones (Futures Toolkit) y páginas personales.

## Reglas de trabajo

- **Artículos nuevos o convertidos:** usa el skill `articulo-kn`. Allí están la estructura, la búsqueda y jerarquía de fuentes (A/B/C), las plantillas, el verificador (`verificar_articulo.py`) y el revisor de enlaces (`revisar_enlaces.py`).
- **Cursos** (subtipo `curso`, `kn.estructura: original`), por ejemplo `cyt/escrituraypublicacionacademica/escrituraypublicacionacademica.qmd`:
  - son material que el autor ha dictado;
  - no cambies su contenido ni su estructura sin preguntar;
  - solo se les agrega el resumen visual y se les revisan los enlaces;
  - los arreglos se proponen y se aplican si el autor los aprueba.
- **No inventes** fuentes, DOI, cifras ni versiones. Lo que no se pudo verificar se dice en el texto o en el registro.
- **Encabezados y textos en español.** Las citas van en formato autor-año, con enlace.
- **Antes de quitar un enlace,** comprueba que el recurso esté en desuso: servicio retirado, dominio inexistente o reemplazo anunciado. Un 404 casi siempre es una página que cambió de dirección.
- **Al agregar una página,** inclúyela en el sidebar de `_quarto.yml`, en orden alfabético dentro de su sección, y en la tarjeta del `index.qmd` de la sección si existe.

## Resúmenes visuales

- **Qué son:** un tablero HTML autocontenido dentro de un desplegable cerrado, incluido después de la ficha con `{{< include _<slug>-resumen-visual.html >}}`.
- **Cajas:** se numeran 1, 2, 3…, nunca con la palabra «fase». Llevan de 4 a 8 cajas, con 6 por defecto.
- **Cifras:** cada cifra sale del artículo o de sus datos.
- **Cómo se construyen:**
  - constructor común en `_resumen-visual/kn_rv.py`, que reutiliza el `construir.py` del tablero de referencia de la serie CRC;
  - cada artículo tiene su generador junto a sus datos (`cyt/data/<tema>/resumen_visual/`, `grd/data/<tema>/resumen_visual/`, `gestiondeproyectos/data/<tema>/resumen_visual/`);
  - las instrucciones están en `_resumen-visual/README.md`.
- **No edites a mano** el HTML generado: cambia el generador y vuelve a construir.
- **Antes de publicar,** prueba en Chrome a 1280 y 390 px: desplegable cerrado, sin fila de contadores, sin desborde ni errores de JavaScript propios.

## Hojas de referencia rápida (cheat sheets)

- **Qué son:** una página para tener al lado mientras se trabaja: comandos, sintaxis, pasos o valores que se copian, se siguen o se consultan. Son opcionales.
- **Cuándo:**
  - sí, en KN-MTH de herramientas o software y en métodos con pasos que se aplican varias veces;
  - a veces, en cursos y en KN-REV con valores normativos de consulta frecuente;
  - nunca, en revisiones conceptuales ni en estudios de caso.
- **Cómo:** constructor común `_resumen-visual/kn_cs.py`, generador junto a los datos del artículo y fragmento al final del artículo, en el callout `#cheat-sheet`, después de Referencias. Los resultados de los ejemplos se compilan o ejecutan, nunca se escriben a mano.

## Construir y publicar

- **Render de una página:** `quarto render <archivo>.qmd`. Si cambia `_quarto.yml` o `styles.scss`, renderiza el sitio completo con `quarto render`.
- **Error conocido:** a veces el primer render de una página falla con `rename` o `lstat` sobre `site_libs`. Repetir el render lo resuelve.
- **Datos de cada artículo:** en `cyt/data/<tema>/`, incluidos los informes de enlaces (`enlaces_AAAA-MM-DD.tsv`) y las tablas de fuentes.
- **No hagas commit ni push sin orden explícita.** «Despliega los cambios» significa:
  1. render;
  2. commit en `main`;
  3. push a `mromerot/web`;
  4. verificar que termine bien la ejecución «pages build and deployment» en GitHub Actions.
- **No publiques** archivos `.DS_Store` ni cachés de Python.
