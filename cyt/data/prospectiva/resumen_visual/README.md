# Resumen visual de «Prospectiva de CTeI»

Genera `cyt/_prospectiva-resumen-visual.html`, el tablero que abre `cyt/prospectiva-ctei.qmd` (incluido con `{{< include >}}` en un bloque `{=html}`).

```bash
# 1. extraer las tablas del artículo (métodos, 25 artículos, 37 ejercicios en GRD, 25 organizaciones)
python datos.py ../../../prospectiva-ctei.qmd
# 2. construir el tablero; reutiliza el CSS y el JavaScript del generador de la serie CRC
python construir_prospectiva.py <ruta a cuadernos-reproducibles-crc000/_templates/resumen-visual/construir.py> ../../../_prospectiva-resumen-visual.html
# 3. renderizar la página
quarto render cyt/prospectiva-ctei.qmd
```

Los textos de las tarjetas y del ciclo de etapas están en `construir_prospectiva.py` y resumen el artículo; si el artículo cambia, actualízalos allí.
