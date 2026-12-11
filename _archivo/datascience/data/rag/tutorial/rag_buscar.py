"""Paso 6a: recuperación léxica (BM25) sobre el índice FTS5.

Uso:
    python rag_buscar.py rag.db "consulta en español y en inglés" [--k 5]

FTS5 trata cada palabra como obligatoria (AND). Para preguntas en lenguaje natural
conviene un OR entre las palabras: así BM25 ordena por cuántas y cuán raras coinciden.
"""
import argparse
import re
import sqlite3

VACIAS = set(
    "a al como con de del el en es la las lo los o para por que se un una y "
    "the of and to in is for on with what how are which a an".split()
)


def consulta_fts(texto: str) -> str:
    """Convierte una pregunta en una consulta FTS5: palabras sin vacías, unidas con OR."""
    palabras = [p for p in re.findall(r"\w+", texto.lower()) if p not in VACIAS and len(p) > 1]
    return " OR ".join(f'"{p}"' for p in palabras)


def buscar(db: str, texto: str, k: int = 5) -> list[dict]:
    con = sqlite3.connect(db)
    filas = con.execute(
        """
        SELECT f.id, d.archivo, f.pagina, f.texto, bm25(fragmentos_fts) AS puntaje
        FROM fragmentos_fts
        JOIN fragmentos f ON f.id = fragmentos_fts.rowid
        JOIN documentos d ON d.id = f.doc_id
        WHERE fragmentos_fts MATCH ?
        ORDER BY puntaje            -- en FTS5, bm25() es negativo: menor = mejor
        LIMIT ?
        """,
        (consulta_fts(texto), k),
    ).fetchall()
    return [
        {"id": i, "archivo": a, "pagina": p, "texto": t, "puntaje": round(s, 2)}
        for i, a, p, t, s in filas
    ]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("db")
    ap.add_argument("consulta")
    ap.add_argument("--k", type=int, default=5)
    a = ap.parse_args()
    for n, r in enumerate(buscar(a.db, a.consulta, a.k), start=1):
        print(f"{n}. {r['archivo']} · p. {r['pagina']} · BM25 {r['puntaje']}")
        print(f"   {r['texto'][:220]}…")
