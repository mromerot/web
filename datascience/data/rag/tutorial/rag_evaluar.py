"""Paso 7: evaluación de la recuperación con acierto@k (hit rate) y MRR.

Uso:
    python rag_evaluar.py rag.db preguntas.csv [--k 5] [--modo lexico|vectorial|hibrido]

preguntas.csv lleva las columnas: pregunta, archivo, pagina.
Una pregunta acierta si, entre los k primeros fragmentos, hay uno del archivo esperado
en la página esperada. MRR promedia 1/posición del primer acierto (0 si no hay).
"""
import argparse
import csv


def evaluar(db: str, ruta_csv: str, k: int, modo: str) -> None:
    if modo == "lexico":
        from rag_buscar import buscar
    else:
        from rag_vectorial import buscar_hibrido, buscar_vectorial
        buscar = buscar_hibrido if modo == "hibrido" else buscar_vectorial

    with open(ruta_csv, encoding="utf-8") as f:
        preguntas = list(csv.DictReader(f))
    aciertos, rr = 0, 0.0
    for p in preguntas:
        resultados = buscar(db, p["pregunta"], k)
        pos = next(
            (i for i, r in enumerate(resultados, start=1)
             if r["archivo"] == p["archivo"] and r["pagina"] == int(p["pagina"])),
            None,
        )
        aciertos += pos is not None
        rr += 1 / pos if pos else 0
        marca = f"✓ ({pos})" if pos else "✗"
        print(f"{marca:6} {p['pregunta'][:80]}")
    n = len(preguntas)
    print(f"\n{modo}: acierto@{k} = {aciertos}/{n} ({100 * aciertos / n:.0f} %) · MRR = {rr / n:.2f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("db")
    ap.add_argument("preguntas")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--modo", choices=["lexico", "vectorial", "hibrido"], default="lexico")
    a = ap.parse_args()
    evaluar(a.db, a.preguntas, a.k, a.modo)
