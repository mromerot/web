"""Segmenta las Bases del PND 2026-2030 en ejes, temas y estrategias, y cuenta términos por nodo.

Uso: python segmentar_pnd.py <Bases_PND 2026-2030.pdf> <estructura.json> [<texto_completo.json>]
- estructura.json (se versiona): ejes, temas, estrategias, páginas, iniciativas y conteos, sin el texto.
- La estructura sale del índice (páginas 2 a 8), cuyos números de página coinciden con los del PDF.
- El texto de cada nodo va desde su encabezado hasta el encabezado siguiente (nivel de línea).
- Cuenta menciones de términos de desastres y de ciencia, tecnología e innovación (CTeI) con expresiones regulares
  sin distinguir mayúsculas ni tildes, y guarda las oraciones donde aparecen.
Requiere pdftotext (poppler).
"""
import json, re, subprocess, sys, unicodedata

pdf, salida = sys.argv[1], sys.argv[2]
txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout
paginas = txt.split("\f")

def norm(s):
    s = unicodedata.normalize("NFKD", s.replace("ﬁ", "fi").replace("ﬂ", "fl"))
    return "".join(c for c in s if not unicodedata.combining(c)).lower()

# 1. Índice: páginas 2 a 8 del PDF
indice = "\n".join(paginas[1:8]).replace("ﬁ", "fi")
indice = indice[indice.index("CONTENIDO") + len("CONTENIDO"):]
lineas, buf = [], ""
for ln in indice.split("\n"):
    s = ln.strip()
    if not s or re.fullmatch(r"\d+", s) or s in ("CONTENIDO",):
        continue
    buf = (buf + " " + s).strip() if buf else s
    if re.search(r"\.{3,}\s*\d+\s*$|\s\d{2,3}$|[a-záéíóúñ]\d{3}\s*$", buf):
        lineas.append(buf); buf = ""
nodos = []
for l in lineas:
    m = re.match(r"^(\d)(?:\.(\d{1,2}))?(?:\.(\d{1,2}))?\.?\s+(.*?)[\s.]*(\d{1,3})\s*$", l)
    if not m:
        t = re.match(r"^(.*?)[\s.]*(\d{1,3})\s*$", l)
        nodos.append({"id": None, "nivel": "introduccion", "titulo": t.group(1).strip(), "pagina": int(t.group(2))})
        continue
    a, b, c, titulo, pag = m.groups()
    nivel = "estrategia" if c else ("tema" if b else "eje")
    titulo = re.sub(r"^(Tema|Estrategia)\s*[-–]\s*", "", titulo).strip()
    nodos.append({"id": ".".join(x for x in (a, b, c) if x), "nivel": nivel, "titulo": titulo, "pagina": int(pag)})

# 2. Ubicar cada encabezado en el cuerpo (línea), a partir de su página
cuerpo = []          # (página, línea)
for p, pg in enumerate(paginas, start=1):
    for ln in pg.split("\n"):
        cuerpo.append((p, ln))
def buscar(n, desde):
    if n["nivel"] == "eje":                      # los ejes empiezan con una portada que solo trae su número
        return next(i for i in range(desde, len(cuerpo)) if cuerpo[i][0] == n["pagina"])
    clave = norm(n["titulo"])[:25]
    for i in range(desde, len(cuerpo)):
        p, ln = cuerpo[i]
        if p < n["pagina"] - 1:
            continue
        if p > n["pagina"] + 2:
            break
        l = norm(ln)
        if n["id"]:
            if re.match(r"^\s*" + re.escape(n["id"]) + r"\.?\s", l) and clave[:12] in norm(ln + " " + cuerpo[i + 1][1]):
                return i
        elif l.strip().startswith(clave[:12]):
            return i
    return None
pos = 0
for n in nodos:
    i = buscar(n, pos)
    if i is None:
        sys.exit(f"No se encontró el encabezado {n['id']} {n['titulo']} (p. {n['pagina']})")
    n["linea"] = i; pos = i + 1
BIBLIO = [i for i, (_, ln) in enumerate(cuerpo) if ln.strip() == "BIBLIOGRAFÍA"]
def fin_de(k):
    """Fin del nodo k: el encabezado siguiente o, si antes aparece, la bibliografía del eje (se excluye de los conteos)."""
    fin = nodos[k + 1]["linea"] if k + 1 < len(nodos) else len(cuerpo)
    return min([b for b in BIBLIO if nodos[k]["linea"] < b < fin] + [fin])
for k, n in enumerate(nodos):
    fin = fin_de(k)
    # el texto de un eje o tema llega hasta el siguiente nodo de cualquier nivel (su introducción propia)
    n["texto"] = re.sub(r"\s+", " ", " ".join(ln for _, ln in cuerpo[n["linea"]:fin]).replace("ﬁ", "fi").replace("ﬂ", "fl"))
    n["pagina_fin"] = cuerpo[fin - 1][0]
    n["palabras"] = len(n["texto"].split())

# 2b. Iniciativas: subtítulos dentro de las estrategias (cuarto nivel). Detección heurística: una o dos líneas cortas,
#     precedidas de una línea en blanco y seguidas de un párrafo; se excluyen frases con verbo en futuro.
def es_subtitulo(i):
    """Devuelve el título si la línea i abre un subtítulo de una o dos líneas, o None."""
    p, ln = cuerpo[i]; s = ln.strip()
    if not s or len(s) < 8 or len(s) > 90 or re.match(r"^\d", s) or not s[0].isupper() or s[-1] in ",;:":
        return None
    if s.startswith(("•", "Fuente", "Mapa", "Gráfico", "Tabla", "Figura", "Bases Plan", "Desarrollo 2026", "Colombia, la patria", "Nota")):
        return None
    if s.startswith(("El ", "La ", "Los ", "Las ", "Esta ", "Este ", "Estos ", "Estas ", "En ", "Para ", "Con ", "Se ", "Adicionalmente", "De manera", "Nacional de ", "Así ", "Asimismo")):
        return None
    if cuerpo[i - 1][1].strip() != "" or len(ln) - len(ln.lstrip()) >= 6:
        return None
    sig = cuerpo[i + 1][1].strip() if i + 1 < len(cuerpo) else ""
    sig2 = cuerpo[i + 2][1].strip() if i + 2 < len(cuerpo) else ""
    if len(sig) > 60 and sig[0].isupper() and (s[-1] != "." or len(s) <= 75):
        titulo = s                                            # una línea
    elif sig and len(sig) <= 45 and sig[0].islower() and len(sig2) > 60 and sig2[0].isupper() and s[-1] != ".":
        titulo = s + " " + sig                                # dos líneas: la segunda continúa en minúscula
    else:
        return None
    titulo = titulo.rstrip(".").replace("ﬁ", "fi").replace("ﬂ", "fl")
    if titulo.startswith(("Además", "Sumado", "Climático", "Por ", "También", "Igualmente", "Finalmente", "A su vez", "De igual", "Del mismo")):
        return None
    if titulo.split()[-1].lower() in {"de", "del", "la", "el", "los", "las", "y", "en", "para", "con", "a", "al", "e", "o", "que"}:
        return None                                           # título cortado a mitad de frase
    if len(titulo.split()) > 20 or re.search(r"\b(será|serán|tendrá|podrá|deberá|permitirá|se\s)", titulo):
        return None
    return titulo
for k, n in enumerate(nodos):
    fin = fin_de(k)
    n["iniciativas"] = [t for t in (es_subtitulo(i) for i in range(n["linea"] + 2, fin - 1)) if t] if n["nivel"] == "estrategia" else []

# 3. Términos
TERMINOS = {
    "desastres": {
        "desastre": r"desastre", "gestion del riesgo": r"gestion (integral )?del riesgo", "UNGRD": r"\bungrd\b|unidad nacional para la gestion del riesgo",
        "resiliencia": r"resilien", "reconstruccion": r"reconstrucc", "emergencia": r"emergencia", "amenaza natural": r"amenaza(s)? (natural|hidro|climat|geolog)",
        "inundacion": r"inundac", "fenomeno de la nina/nino": r"fenomeno de la nin|la nina|el nino", "cambio climatico": r"cambio climatico|adaptacion",
        "Sendai": r"sendai", "alerta temprana": r"alerta(s)? temprana", "SNGRD": r"sistema nacional de gestion del riesgo|sngrd",
    },
    "ctei": {
        "ciencia": r"\bciencia", "tecnologia": r"tecnolog", "innovacion": r"innovac", "investigacion": r"investigac", "I+D+i": r"i\+d", 
        "Minciencias": r"minciencias|ministerio de ciencia", "conocimiento": r"conocimiento", "datos e IA": r"inteligencia artificial|\bdatos\b",
    },
}
for n in nodos:
    t = norm(n["texto"])
    n["conteos"] = {g: {k: len(re.findall(r, t)) for k, r in d.items()} for g, d in TERMINOS.items()}
    oraciones = re.split(r"(?<=[.;])\s+", n["texto"])
    n["citas"] = {g: [o.strip()[:400] for o in oraciones if any(re.search(r, norm(o)) for r in
                   ([d[k] for k in ("desastre", "gestion del riesgo", "UNGRD", "resiliencia", "reconstruccion", "alerta temprana", "SNGRD", "Sendai")] if g == "desastres"
                    else [d[k] for k in ("ciencia", "innovacion", "investigacion", "I+D+i", "Minciencias")]))]
                  for g, d in TERMINOS.items()}
# 4. Conteos estrictos usados en el artículo
#    Desastres: términos inequívocos (se excluyen «resiliencia», «alerta temprana» y «gestión del riesgo» a secas,
#    que el documento también usa para seguridad, finanzas, salud o comercio).
#    CTeI: ciencia, CTeI, I+D, Minciencias, investigación e innovación (incluye la innovación empresarial).
GRD = r"desastre|ungrd|unidad nacional para la gestion del riesgo|sngrd|sistema nacional de gestion del riesgo|fngrd|fondo nacional de gestion del riesgo|gestion del riesgo de desastres|damnificad|sismo|terremoto|sismic|fenomeno(s)? de la nina|fenomeno(s)? (de )?el nino|\benos\b|inundaci|movimientos? en masa|incendios? forestal|erosion costera|avenidas? torrencial|amenaza(s)? natural"
CT = r"ciencia|\bctei\b|i\+d|minciencias|ministerio de ciencia|investigaci[oó]n|innovaci"
for n in nodos:
    t = norm(n["texto"])
    n["menciones_desastres"] = len(re.findall(GRD, t)); n["menciones_ctei"] = len(re.findall(CT, t))
if len(sys.argv) > 3:                                       # salida completa con el texto (solo para análisis local)
    json.dump(nodos, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
compacto = [{k: n[k] for k in ("id", "nivel", "titulo", "pagina", "pagina_fin", "palabras", "iniciativas", "menciones_desastres", "menciones_ctei")} for n in nodos]
json.dump(compacto, open(salida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(nodos), "nodos:", {lv: sum(1 for n in nodos if n["nivel"] == lv) for lv in ("introduccion", "eje", "tema", "estrategia")})
