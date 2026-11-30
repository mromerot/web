"""Paso 6b: generación con cita. Recupera fragmentos y le pide a Claude una respuesta
que cite archivo y página.

Uso:
    python rag_preguntar.py rag.db "pregunta" [--consulta "palabras clave es + en"] [--k 5]

Cada fragmento va como un bloque `search_result` con `citations` activadas: la API
devuelve, para cada frase citada, el fragmento exacto en que se apoya
(`search_result_location`), así que la cita no depende de que el modelo la escriba bien.

Requisitos: `pip install anthropic` y una credencial (ANTHROPIC_API_KEY o `ant auth login`).
"""
import argparse

import anthropic

from rag_buscar import buscar

MODELO = "claude-opus-5-5"

INSTRUCCIONES = (
    "Responde en español usando solo los resultados de búsqueda que acompañan la pregunta. "
    "Si no bastan para responder, dilo y no completes con conocimiento propio."
)


def preguntar(db: str, pregunta: str, consulta: str | None = None, k: int = 5) -> None:
    fragmentos = buscar(db, consulta or pregunta, k)
    if not fragmentos:
        print("La búsqueda no devolvió fragmentos: reformula la consulta (añade términos en inglés).")
        return
    bloques = [
        {
            "type": "search_result",
            "source": f"{f['archivo']}#page={f['pagina']}",
            "title": f"{f['archivo']}, p. {f['pagina']}",
            "content": [{"type": "text", "text": f["texto"]}],
            "citations": {"enabled": True},
        }
        for f in fragmentos
    ]
    bloques.append({"type": "text", "text": pregunta})

    cliente = anthropic.Anthropic()
    respuesta = cliente.beta.messages.create(
        model=MODELO,
        max_tokens=4000,
        # Si el modelo declina, la API reintenta con otro modelo adecuado.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=INSTRUCCIONES,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": bloques}],
    )
    if respuesta.stop_reason == "refusal":
        print("El modelo declinó responder.")
        return

    fuentes: dict[str, int] = {}
    partes = []
    for bloque in respuesta.content:
        if bloque.type != "text":
            continue
        partes.append(bloque.text)
        for c in bloque.citations or []:
            n = fuentes.setdefault(c.title, len(fuentes) + 1)
            partes.append(f" [{n}]")
    print("".join(partes).strip())
    print("\nFuentes:")
    for titulo, n in fuentes.items():
        print(f"  [{n}] {titulo}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("db")
    ap.add_argument("pregunta")
    ap.add_argument("--consulta", help="palabras clave para la búsqueda, si difieren de la pregunta")
    ap.add_argument("--k", type=int, default=5)
    a = ap.parse_args()
    preguntar(a.db, a.pregunta, a.consulta, a.k)
