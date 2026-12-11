#!/usr/bin/env python3
"""Redirecciones de las páginas de MR-Web que se mudaron: al portal «Sistema de conocimiento» o a otro repo.

Lee _migradas.yml (ruta en MR-Web → ruta en el portal; lo copia el portal con scripts/redirecciones_web.py)
y reemplaza docs/<ruta>.html por una página corta que lleva a https://mromerot.github.io/<ruta del portal>,
conservando la consulta y el #ancla (sin tildes: el portal no las usa en sus anclas).
Corre solo después de cada `quarto render` (post-render en _quarto.yml); también se puede correr a mano.
La copia .qmd de una página migrada ya no es la fuente: se edita en el portal.
"""
import html
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PORTAL = "https://mromerot.github.io"


def leer(ruta: Path) -> dict[str, str]:
    """YAML plano «clave: valor» (sin depender de PyYAML)."""
    out = {}
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^([^#\s][^:]*):\s*(\S+)\s*$", linea)
        if m:
            out[m.group(1).strip()] = m.group(2).strip()
    return out


def pagina(nueva: str, titulo: str) -> str:
    t = html.escape(titulo)
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{t} · se mudó al Sistema de conocimiento</title>
<link rel="canonical" href="{nueva}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={nueva}">
<script>var h=location.hash;try{{h=decodeURIComponent(h).normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')}}catch(e){{}}
location.replace("{nueva}"+location.search+h)</script></head>
<body><p>Esta página se mudó a <a href="{nueva}">{nueva}</a>.</p></body></html>
"""


def main():
    mig = leer(RAIZ / "_migradas.yml")
    n = 0
    for src, dst in mig.items():
        salida = RAIZ / "docs" / re.sub(r"\.(qmd|ipynb|md)$", ".html", src)
        nueva = PORTAL + "/" + re.sub(r"\.(md|ipynb)$", "", dst)
        titulo = src
        if salida.exists():
            m = re.search(r"<title>(.*?)</title>", salida.read_text(encoding="utf-8", errors="replace"), re.S)
            if m:
                titulo = html.unescape(m.group(1).split(" – ")[0].split(" · se mudó")[0]).strip()
        salida.parent.mkdir(parents=True, exist_ok=True)
        salida.write_text(pagina(nueva, titulo), encoding="utf-8")
        n += 1
    # Páginas que pasaron a otro repo (_reubicadas.yml: ruta → dirección completa) y la portada (→ portal)
    otras = leer(RAIZ / "_reubicadas.yml") if (RAIZ / "_reubicadas.yml").exists() else {}
    otras["index.qmd"] = PORTAL + "/"
    for src, nueva in otras.items():
        salida = RAIZ / "docs" / re.sub(r"\.(qmd|ipynb|md)$", ".html", src)
        titulo = src
        if salida.exists():
            m = re.search(r"<title>(.*?)</title>", salida.read_text(encoding="utf-8", errors="replace"), re.S)
            if m:
                titulo = html.unescape(m.group(1).split(" – ")[0].split(" · se mudó")[0]).strip()
        salida.parent.mkdir(parents=True, exist_ok=True)
        # otro sitio Quarto: sus anclas conservan las tildes, no se normalizan
        texto = pagina(nueva, titulo).replace("se mudó al Sistema de conocimiento", "se mudó")
        texto = texto.replace(".normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')", "")
        assert "normalize" not in texto
        salida.write_text(texto, encoding="utf-8")
        n += 1
    print(f"redirecciones: {n}")


if __name__ == "__main__":
    main()
