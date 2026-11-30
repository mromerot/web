"""Pasos 2 a 5 de una base de datos RAG: inventario, extracción, fragmentación e índice léxico.

Uso:
    python rag_indexar.py CARPETA_PDF rag.db [--palabras 180] [--solape 40]

- Recorre los PDF de CARPETA_PDF y calcula el SHA-256 de cada uno (inventario).
- Extrae el texto página por página con `pdftotext` (poppler).
- Parte cada página en fragmentos de ~N palabras con solape, sin cruzar páginas,
  para que cada fragmento conserve archivo y página: la cita exacta.
- Guarda los fragmentos en SQLite con un índice FTS5 (BM25) que ignora tildes.
- Es incremental: un PDF con el mismo SHA-256 no se vuelve a procesar.

Requisitos: Python 3.10+, poppler (`pdftotext`). Sin dependencias de pip.
"""
import argparse
import hashlib
import sqlite3
import subprocess
from pathlib import Path

ESQUEMA = """
CREATE TABLE IF NOT EXISTS documentos (
    id INTEGER PRIMARY KEY,
    archivo TEXT NOT NULL,
    sha256 TEXT NOT NULL UNIQUE,
    paginas INTEGER,
    paginas_sin_texto INTEGER
);
CREATE TABLE IF NOT EXISTS fragmentos (
    id INTEGER PRIMARY KEY,
    doc_id INTEGER NOT NULL REFERENCES documentos(id),
    pagina INTEGER NOT NULL,
    texto TEXT NOT NULL
);
CREATE VIRTUAL TABLE IF NOT EXISTS fragmentos_fts USING fts5(
    texto, content='fragmentos', content_rowid='id',
    tokenize='unicode61 remove_diacritics 2'
);
"""


def sha256(ruta: Path) -> str:
    h = hashlib.sha256()
    with ruta.open("rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def paginas_pdf(ruta: Path) -> list[str]:
    """Texto de cada página. pdftotext separa las páginas con un salto de página (\\f)."""
    salida = subprocess.run(
        ["pdftotext", "-enc", "UTF-8", str(ruta), "-"],
        capture_output=True, text=True, check=True,
    ).stdout
    paginas = salida.split("\f")
    if paginas and not paginas[-1].strip():
        paginas.pop()  # el último \f deja una cadena vacía
    return paginas


def fragmentar(texto: str, palabras: int, solape: int) -> list[str]:
    tokens = texto.split()
    if not tokens:
        return []
    paso = max(1, palabras - solape)
    trozos = []
    for inicio in range(0, len(tokens), paso):
        trozos.append(" ".join(tokens[inicio:inicio + palabras]))
        if inicio + palabras >= len(tokens):
            break
    return trozos


def indexar(carpeta: Path, db: Path, palabras: int, solape: int) -> None:
    con = sqlite3.connect(db)
    con.executescript(ESQUEMA)
    nuevos = 0
    for pdf in sorted(carpeta.glob("*.pdf")):
        huella = sha256(pdf)
        if con.execute("SELECT 1 FROM documentos WHERE sha256 = ?", (huella,)).fetchone():
            print(f"= {pdf.name} (sin cambios)")
            continue
        paginas = paginas_pdf(pdf)
        vacias = sum(1 for p in paginas if len(p.split()) < 20)
        cur = con.execute(
            "INSERT INTO documentos (archivo, sha256, paginas, paginas_sin_texto) VALUES (?, ?, ?, ?)",
            (pdf.name, huella, len(paginas), vacias),
        )
        doc_id = cur.lastrowid
        n = 0
        for num, texto in enumerate(paginas, start=1):
            for trozo in fragmentar(texto, palabras, solape):
                fid = con.execute(
                    "INSERT INTO fragmentos (doc_id, pagina, texto) VALUES (?, ?, ?)",
                    (doc_id, num, trozo),
                ).lastrowid
                con.execute("INSERT INTO fragmentos_fts (rowid, texto) VALUES (?, ?)", (fid, trozo))
                n += 1
        nuevos += 1
        aviso = f" · {vacias} páginas casi sin texto: ¿necesita OCR?" if vacias else ""
        print(f"+ {pdf.name}: {len(paginas)} páginas, {n} fragmentos{aviso}")
    con.commit()
    docs, frags = con.execute(
        "SELECT (SELECT COUNT(*) FROM documentos), (SELECT COUNT(*) FROM fragmentos)"
    ).fetchone()
    print(f"Índice: {docs} documentos, {frags} fragmentos ({nuevos} documentos nuevos)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("carpeta", type=Path)
    ap.add_argument("db", type=Path)
    ap.add_argument("--palabras", type=int, default=180)
    ap.add_argument("--solape", type=int, default=40)
    a = ap.parse_args()
    indexar(a.carpeta, a.db, a.palabras, a.solape)
