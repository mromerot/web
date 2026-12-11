"""Construye datascience/cienciadedatos.qmd («Aprender ciencia de datos», KN-MTH).

Uso (desde la carpeta MR-Web):
    python datascience/data/cienciadedatos/construir_articulo.py

- Toma el cuerpo nuevo (cuerpo.qmd.txt, escrito a mano; no lleva extensión .qmd para que Quarto no lo renderice) y le inserta en <!--BIBLIOTECA--> la lista original de
  recursos, leída de la versión de la página en el commit 64e14080, reubicada por bloques según los pasos de la ruta.
  Cada bloque se copia por número de línea, con assert sobre su primera línea: no se pierde ninguna línea.
- Actualiza los enlaces que cambiaron de dirección (ACTUALIZAR), quita los de servicios retirados o dominios
  inexistentes (RETIRADOS) y marca con «(enlace por actualizar)» los que siguen rotos según el informe de enlaces.
- Quita las líneas de viñeta repetidas de forma idéntica (la sección de estadística tenía un bloque duplicado).
"""
import csv
import re
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).resolve().parent
ORIGEN = subprocess.run(["git", "show", "64e14080:datascience/cienciadedatos.qmd"], cwd=RAIZ,
                        capture_output=True, text=True, check=True).stdout.split("\n")
L = lambda i: ORIGEN[i - 1]                                    # líneas numeradas desde 1, como en el editor

# (primera línea, última línea, título del bloque, inicio esperado de la primera línea)
BLOQUES = [
    (7, 13, "Para empezar: lecturas", "# **Lecturas**"),
    (14, 59, "Paso 1 · Entorno de trabajo y ayuda", "# **Entornos de desarrollo"),
    (64, 75, "Paso 2 · Fundamentos de programación y computación", "# Aprender ciencias de la computación"),
    (76, 222, "Pasos 2 a 5 · R", "# R"),
    (223, 240, "Pasos 2 a 4 · Python", "# Phyton"),
    (241, 260, "Paso 2 · Otros lenguajes: Julia y Matlab", "## Julia"),
    (60, 63, "Paso 4 · Herramientas de visualización", "# Herramientas visualización de datos"),
    (351, 524, "Paso 5 · Álgebra lineal, redes y estadística", "## ALGEBRA LINEAL"),
    (261, 290, "Paso 6 · Git y reproducibilidad", "## GIT"),
    (309, 350, "Paso 7 · Análisis espacial y Google Earth Engine", "## ANALISIS ESPACIAL"),
    (525, 535, "Paso 7 · Cienciometría", "## CIENCIOMETRIA"),
    (291, 308, "Blogs, eventos y servicios", "## RECURSOS WEB"),
    (536, 550, "Otros temas: datos, imágenes y ontologías", "## VARIOS TEMAS"),
]
cubiertas = sorted(i for a, b, *_ in BLOQUES for i in range(a, b + 1))
assert cubiertas == list(range(7, 551)), "Los bloques deben cubrir las líneas 7 a 550 sin repetir"

ACTUALIZAR = {   # dirección vieja -> dirección vigente (comprobada el 2026-11-30)
    "https://github.com/rstudio/cheatsheets/raw/master/rstudio-ide.pdf": "https://rstudio.github.io/cheatsheets/rstudio-ide.pdf",
    "http://github.com/rstudio/cheatsheets/raw/master/base-r.pdf": "https://rstudio.github.io/cheatsheets/base-r.pdf",
    "https://github.com/rstudio/cheatsheets/raw/master/data-import.pdf": "https://rstudio.github.io/cheatsheets/data-import.pdf",
    "https://github.com/rstudio/cheatsheets/raw/master/data-visualization.pdf": "https://rstudio.github.io/cheatsheets/data-visualization.pdf",
    "https://github.com/rstudio/cheatsheets/raw/master/shiny.pdf": "https://rstudio.github.io/cheatsheets/shiny.pdf",
    "https://www.rstudio.com/resources/cheatsheets/": "https://rstudio.github.io/cheatsheets/",
    "http://barabasi.com/networksciencebook/": "https://networksciencebook.com/",
    "http://docs.ggplot2.org/current/index.html": "https://ggplot2.tidyverse.org/reference/",
    "https://imagej.nih.gov/ij/download.html": "https://imagej.net/ij/download.html",
    "https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/lecture-videos/": "https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/",
    "https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/6-042j-mathematics-for-computer-science-spring-2015/probability/": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/",
    "https://ocw.mit.edu/courses/mathematics/18-650-statistics-for-applications-fall-2016/lecture-videos/": "https://ocw.mit.edu/courses/18-650-statistics-for-applications-fall-2016/",
    "https://foundations.projectpythia.org/core/data-formats/netcdf-cf.html": "https://foundations.projectpythia.org/core/data-formats/netcdf-cf",
    "https://cran.r-project.org/web/packages/bibliometrix/vignettes/bibliometrix-vignette.html": "https://www.bibliometrix.org/",
    "https://rawgit.com/andrewcparnell/tsme_course/master/Timetable.html": "https://github.com/andrewcparnell/tsme_course",
    "https://ourcodingclub.github.io/2017/01/16/piping.html": "https://ourcodingclub.github.io/tutorials/piping/",
    "https://www.unidata.ucar.edu/software/netcdf/docs/netcdf_working_with_netcdf_files.html": "https://docs.unidata.ucar.edu/netcdf-c/current/",
    "http://arohatgi.info/WebPlotDigitizer/index.html": "https://automeris.io/",
    "https://google.github.io/styleguide/Rguide.xml": "https://google.github.io/styleguide/Rguide.html",
    "https://www.datacamp.com/courses/free-introduction-to-": "https://www.datacamp.com/courses/free-introduction-to-r",
    "https://rstudio.cloud/": "https://posit.cloud/",
    # segunda revisión (30/11/2026): direcciones nuevas encontradas una por una
    "http://blog.datacamp.com/": "https://www.datacamp.com/blog",
    "https://carpentries.org/latam-tf/": "https://carpentries.readthedocs.io/en/latest/topic_folders/regional_communities/carpentries_en_latinoamerica.html",
    "https://www.infoworld.com/video/series/8563/do-more-with-r": "https://www.infoworld.com/article/2262286/do-more-with-r-video-tutorials.html",
    "https://www.lynda.com/Business-Intelligence-tutorials/Data-Science-Tips/479799-2.html": "https://www.linkedin.com/learning/",
    "https://www.kaggle.com/jessemostipak/dive-into-dplyr-tutorial": "https://www.kaggle.com/code/jessemostipak/dive-into-dplyr-tutorial-1",
    "http://www.seascapemodels.org/rstats/2017/03/23/summarize-by-genera.html": "https://www.seascapemodels.org/posts/2017-03-23-summarize-by-genera/index.html",
    "http://www.seascapemodels.org/Rstats/": "https://www.seascapemodels.org/code.html",
    "http://www.seascapemodels.org/research%20rstats/2016/07/08/rstats-for-conservation.html": "https://www.seascapemodels.org/posts/2016-07-08-rstats-for-conservation/index.html",
    "http://www.seascapemodels.org/rstats/2017/04/14/glmm-comparison.html": "https://www.seascapemodels.org/posts/2017-04-14-glmm-comparison/index.html",
    "http://www.seascapemodels.org/rstats/2018/10/16/understanding-the-glm-link.html": "https://www.seascapemodels.org/posts/2018-10-16-understanding-the-glm-link/index.html",
    "http://www.seascapemodels.org/rstats/rspatial/2015/06/22/R_Spatial_course.html": "https://www.seascapemodels.org/posts/2015-06-22-R_Spatial_course/2015-06-22-R_Spatial_course.html",
    "https://es.coursera.org/learn/exploratory-data-analysis/lecture/UlFGr/ggplot2-part-1": "https://www.coursera.org/learn/exploratory-data-analysis",
    "https://www.coursera.org/lecture/exploratory-data-analysis/ggplot2-part-2-qBzHS": "https://www.coursera.org/learn/exploratory-data-analysis",
    "https://www.coursera.org/lecture/exploratory-data-analysis/ggplot2-part-3-idcsq": "https://www.coursera.org/learn/exploratory-data-analysis",
    "https://www.coursera.org/learn/designexperiments/lecture/4kVEo/30-introduction-to-mixed-effects-models": "https://www.coursera.org/learn/designexperiments",
    "https://courses.edx.org/courses/UTAustinX/UT.5.01x/1T2014/course/": "https://www.edx.org/learn/linear-algebra/the-university-of-texas-at-austin-linear-algebra-foundations-to-frontiers",
    "https://sites.google.com/site/bctnet/measures/list": "https://sites.google.com/view/bctnet/measures/list",
    "https://code.env.duke.edu/projects/mget/wiki/Converting%20HDFs%20to%20ArcGIS%20rasters": "https://mgel.env.duke.edu/mget/",
    "http://statistics.ucd.ie/parnell/presentations.html": "https://andrewcparnell.github.io/",
    "https://coraltraits.org/procedures": "https://coraltraits.org/",
}
# Enlaces que fallaron en el informe del 30/11/2026 pero respondían en la segunda revisión del mismo día
VIGENTES = {"https://www.kaggle.com/learn", "http://crantastic.org/", "http://xcelab.net/rm/statistical-rethinking/", "https://jasp-stats.org/"}
RETIRADOS = {   # dominio inexistente o servicio retirado con reemplazo anunciado
    "https://beta.openai.com/examples": "el sitio beta de OpenAI ya no existe",
    "https://lab.github.com/": "GitHub Learning Lab se retiró; su reemplazo, GitHub Skills, ya está en la lista",
    "http://ip-science.thomsonreuters.com/thanks/histcite/": "HistCite se retiró y el dominio ya no existe",
    "https://eosweb.larc.nasa.gov/HBDOCS/hdf_data_manipulation.html": "el dominio ya no existe",
    "https://promis.tamu.edu/projects/sbetoolbox/wiki/SBEToolbox_User_Manual": "el dominio ya no existe",
    "https://www.introds.eu/": "el dominio ya no existe",
    "https://ecoinformatica.net/GCMcompareR.html": "el dominio ya no existe",
    "https://owi.usgs.gov/blog/boxplots/": "el dominio ya no existe",
    "http://do1.dr-chuck.com/pythonlearn/ES_es/pythonlearn.pdf": "PDF retirado; la versión en español sigue en es.py4e.com, en la misma línea",
}

# Enlaces que siguen rotos según el informe (404, 400, 502 o sin respuesta) y no se actualizaron ni se retiraron
informe = list(csv.reader(open(AQUI / "enlaces_2026-11-30.tsv", encoding="utf-8"), delimiter="\t"))[1:]
ROTOS = {u for e, u, *_ in informe if e in {"0", "400", "404", "410", "502"}} - set(ACTUALIZAR) - set(RETIRADOS) - VIGENTES


def limpiar_titulo(t):
    return re.sub(r"[#*]", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)).strip()


def procesar(linea):
    for viejo, nuevo in ACTUALIZAR.items():
        linea = linea.replace(f"({viejo})", f"({nuevo})")
    if "(https://www.linkedin.com/learning/)" in linea and "Lynda.com." in linea:
        linea = linea.replace("Lynda.com.", "Lynda.com (hoy LinkedIn Learning).")
    for url in RETIRADOS:
        if url in linea:
            sin = re.sub(r"\s*\[[^\]]*\]\(" + re.escape(url) + r"\)[*.]*", "", linea)
            if not re.search(r"\]\(https?://", sin):       # no le queda ningún enlace: la línea sale
                return None
            linea = sin
    for url in ROTOS:
        if f"({url})" in linea:
            linea = linea.replace(f"({url})", f"({url})") + " *(enlace por actualizar)*"
    return linea


salida, vistas, quitadas, marcadas = [], set(), [], 0
for a, b, titulo, inicio in BLOQUES:
    assert L(a).startswith(inicio), (a, L(a))
    salida += [f"#### {titulo}", ""]
    for i in range(a + 1, b + 1):
        t = L(i)
        if re.match(r"#{1,3} ", t):                           # subtítulos internos: un nivel debajo del bloque
            salida.append(f"##### {limpiar_titulo(t)}")
            continue
        if t.strip().startswith("-") and t.strip() in vistas:  # viñeta repetida de forma idéntica
            continue
        if t.strip().startswith("-"):
            vistas.add(t.strip())
        nueva = procesar(t)
        if nueva is None:
            quitadas.append(limpiar_titulo(t)[:80])
            continue
        marcadas += nueva.count("*(enlace por actualizar)*")
        salida.append(nueva)
    salida.append("")

pendientes = sorted(u for u in ROTOS if any(f"({u})" in s for s in salida))
salida += [
    '::: {.callout-warning collapse="true" title="Enlaces por actualizar"}',
    f"El 30 de noviembre de 2026 estos {len(pendientes)} enlaces devolvieron error o no respondieron, y no se encontró su dirección nueva. "
    "Casi siempre son páginas que cambiaron de dirección, así que se conservan marcados en la biblioteca hasta revisarlos uno por uno.",
    "",
    *[f"- <{u}>" for u in pendientes],
    ":::",
]

cuerpo = (AQUI / "cuerpo.qmd.txt").read_text(encoding="utf-8")
assert cuerpo.count("<!--BIBLIOTECA-->") == 1
cambios = (f"Entre esta revisión y la segunda se actualizaron {sum(1 for u in ACTUALIZAR)} direcciones que habían cambiado (cheatsheets de Posit, MIT OpenCourseWare, "
           f"Network Science, ImageJ, WebPlotDigitizer, bibliometrix, entre otras). Se quitaron {len(quitadas)} recursos de servicios "
           f"retirados o dominios inexistentes: {'; '.join(quitadas)}. Quedan {len(pendientes)} enlaces por actualizar, marcados en la biblioteca.")
texto = cuerpo.replace("<!--BIBLIOTECA-->", "\n".join(salida)).replace("<!--CAMBIOS_ENLACES-->", cambios).replace("<!--PENDIENTES-->", f"Quedan {len(pendientes)} por actualizar.")
(RAIZ / "datascience/cienciadedatos.qmd").write_text(texto, encoding="utf-8")
print(f"Biblioteca: {len(salida)} líneas · quitadas {len(quitadas)} · marcadas {marcadas} · pendientes {len(pendientes)}")
for q in quitadas:
    print("  quitada:", q)
