#!/usr/bin/env python3
"""Genera styles/iconos-sidebar.scss: un ícono Lucide estático delante de cada
sección de primer nivel del sidebar (misma técnica que el portal «Sistema de
conocimiento»: ::before con mask-image de un data URI y background-color: currentColor).

Lee website.sidebar.contents de _quarto.yml; el ícono de cada entrada se elige
por la carpeta de su href (tabla ICONOS). Los SVG están en styles/iconos/
(Lucide, licencia ISC). Uso, desde la raíz del sitio:

    python3 styles/iconos_sidebar.py

Vuelve a ejecutarlo si agregas o cambias una sección de primer nivel.
"""
from pathlib import Path
import re
import sys
import urllib.parse

import yaml

RAIZ = Path(__file__).resolve().parent.parent
DIR_ICONOS = RAIZ / "styles" / "iconos"
SALIDA = RAIZ / "styles" / "iconos-sidebar.scss"

# carpeta del href de la sección de primer nivel -> ícono Lucide
ICONOS = {
    "acerca": "info",
    "grd": "triangle-alert",
    "gcc": "thermometer-sun",
    "gestiondeproyectos": "folder-kanban",
    "cyt": "flask-conical",
    "educacion": "book-open",
    "ecolyconserv": "leaf",
    "datascience": "chart-spline",
    "math-stats": "sigma",
    "vidalaboral": "coffee",
}

MENU = "#quarto-sidebar .sidebar-menu-container > ul > li > .sidebar-item-container > a.sidebar-link"


def a_html(href: str) -> str:
    return re.sub(r"\.(qmd|ipynb|md|rmd)$", ".html", href, flags=re.I)


def data_uri(nombre: str) -> str:
    svg = (DIR_ICONOS / f"{nombre}.svg").read_text(encoding="utf-8")
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)      # quita el comentario de licencia
    svg = re.sub(r"\s+", " ", svg).strip()
    svg = svg.replace('stroke="currentColor"', 'stroke="black"')
    return "data:image/svg+xml," + urllib.parse.quote(svg, safe=" =:/\"")


def main() -> int:
    conf = yaml.safe_load((RAIZ / "_quarto.yml").read_text(encoding="utf-8"))
    items = conf["website"]["sidebar"]["contents"]
    reglas, selectores, faltan = [], [], []
    for it in items:
        href = it.get("href") if isinstance(it, dict) else None
        if not href:
            continue
        carpeta = href.split("/")[0]
        nombre = ICONOS.get(carpeta)
        if not nombre:
            faltan.append(href)
            continue
        destino = a_html(href)
        variantes = [destino]
        if destino.endswith("index.html"):
            # el JS de Quarto quita «index.html» de los enlaces al cargar la página
            variantes.append(destino[: -len("index.html")])
        sel = ",\n".join(f'{MENU}[href$="/{v}"]::before' for v in variantes)
        selectores.append(sel)
        uri = data_uri(nombre).replace('"', "%22")
        reglas.append(f'/* {it.get("section") or it.get("text")} -> {nombre} */\n'
                      f'{sel} {{ -webkit-mask-image: url("{uri}"); mask-image: url("{uri}"); }}')
    comun = (",\n".join(selectores) + " {\n"
             '  content: ""; display: inline-block; flex: none;\n'
             "  width: 1.05em; height: 1.05em; margin-right: .55em; vertical-align: -0.15em;\n"
             "  background-color: currentColor;\n"
             "  -webkit-mask-repeat: no-repeat; mask-repeat: no-repeat;\n"
             "  -webkit-mask-position: center; mask-position: center;\n"
             "  -webkit-mask-size: contain; mask-size: contain;\n}")
    texto = ("/*-- scss:rules --*/\n"
             "// GENERADO por styles/iconos_sidebar.py a partir de _quarto.yml: no editar a mano.\n"
             "// Íconos Lucide (https://lucide.dev, licencia ISC).\n\n"
             + comun + "\n\n" + "\n".join(reglas) + "\n")
    SALIDA.write_text(texto, encoding="utf-8")
    print(f"{len(reglas)} íconos -> {SALIDA.relative_to(RAIZ)}")
    if faltan:
        print("Sin ícono asignado (agrégalos a ICONOS):", ", ".join(faltan), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
