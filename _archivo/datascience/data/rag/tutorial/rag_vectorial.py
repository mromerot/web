"""Capa opcional: embeddings multilingües y búsqueda híbrida (BM25 + vectores, fusión RRF).

Uso:
    python rag_vectorial.py rag.db                      # calcula los vectores que falten
    python rag_vectorial.py rag.db "pregunta" [--k 5] [--modo vectorial|hibrido]

- Los vectores se guardan en la misma base SQLite (tabla `vectores`, float32 normalizados).
- La búsqueda vectorial es un producto punto con numpy: basta para decenas de miles de
  fragmentos. Para millones, usa una extensión o base vectorial (sqlite-vec, pgvector, Chroma).
- La fusión RRF (Cormack et al., 2009) suma 1/(60 + posición) de cada lista.

Requisitos: `pip install fastembed numpy`. El modelo (~0,22 GB) se descarga la primera vez.
"""
import argparse
import sqlite3

import numpy as np
from fastembed import TextEmbedding

from rag_buscar import buscar as buscar_lexico

MODELO = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
_modelo = None


def modelo() -> TextEmbedding:
    global _modelo
    if _modelo is None:
        _modelo = TextEmbedding(MODELO)
    return _modelo


def vectorizar(db: str) -> None:
    con = sqlite3.connect(db)
    con.execute("CREATE TABLE IF NOT EXISTS vectores (frag_id INTEGER PRIMARY KEY, vec BLOB NOT NULL)")
    pendientes = con.execute(
        "SELECT id, texto FROM fragmentos WHERE id NOT IN (SELECT frag_id FROM vectores)"
    ).fetchall()
    if not pendientes:
        print("Sin fragmentos nuevos.")
        return
    ids, textos = zip(*pendientes)
    for fid, v in zip(ids, modelo().embed(list(textos), batch_size=32)):
        v = np.asarray(v, dtype=np.float32)
        con.execute("INSERT INTO vectores VALUES (?, ?)", (fid, (v / np.linalg.norm(v)).tobytes()))
    con.commit()
    print(f"{len(ids)} fragmentos vectorizados con {MODELO}")


def buscar_vectorial(db: str, texto: str, k: int = 5) -> list[dict]:
    con = sqlite3.connect(db)
    filas = con.execute(
        """SELECT f.id, d.archivo, f.pagina, f.texto, v.vec
           FROM vectores v JOIN fragmentos f ON f.id = v.frag_id JOIN documentos d ON d.id = f.doc_id"""
    ).fetchall()
    matriz = np.vstack([np.frombuffer(r[4], dtype=np.float32) for r in filas])
    q = np.asarray(next(iter(modelo().embed([texto]))), dtype=np.float32)
    sim = matriz @ (q / np.linalg.norm(q))
    orden = np.argsort(-sim)[:k]
    return [
        {"id": filas[i][0], "archivo": filas[i][1], "pagina": filas[i][2],
         "texto": filas[i][3], "puntaje": round(float(sim[i]), 3)}
        for i in orden
    ]


def buscar_hibrido(db: str, texto: str, k: int = 5, profundidad: int = 50, c: int = 60) -> list[dict]:
    listas = [buscar_lexico(db, texto, profundidad), buscar_vectorial(db, texto, profundidad)]
    puntaje, por_id = {}, {}
    for lista in listas:
        for pos, r in enumerate(lista, start=1):
            puntaje[r["id"]] = puntaje.get(r["id"], 0.0) + 1 / (c + pos)
            por_id[r["id"]] = r
    mejores = sorted(puntaje, key=puntaje.get, reverse=True)[:k]
    return [{**por_id[i], "puntaje": round(puntaje[i], 4)} for i in mejores]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("db")
    ap.add_argument("consulta", nargs="?")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--modo", choices=["vectorial", "hibrido"], default="hibrido")
    a = ap.parse_args()
    if a.consulta is None:
        vectorizar(a.db)
    else:
        f = buscar_hibrido if a.modo == "hibrido" else buscar_vectorial
        for n, r in enumerate(f(a.db, a.consulta, a.k), start=1):
            print(f"{n}. {r['archivo']} · p. {r['pagina']} · {r['puntaje']}")
            print(f"   {r['texto'][:220]}…")
