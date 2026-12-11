# Resúmenes visuales de los artículos KN

`kn_rv.py` es el constructor común de los tableros que abren los artículos KN del sitio (skill `articulo-kn`). Reutiliza el CSS y el JavaScript del tablero de referencia de la serie CRC (`construir.py` de `scr-ungrd/cuadernos-reproducibles-crc000/_templates/resumen-visual/`) y agrega lo propio de los artículos KN:

- la insignia del tipo;
- en cada caja, una etiqueta de estatus epistémico (Documentado, Reportado, Inferido o Propuesta propia) y un enlace a su sección;
- una fila de acción;
- la nomenclatura de Quarto: `#rv`, `rv-dd` y `body.quarto-dark`;
- cajas numeradas «1 · …», sin la palabra «fase».

Cada artículo tiene su especificación junto a sus datos:

| Artículo | Generador | Salida |
|---|---|---|
| DOFA (KN-MTH) | `gestiondeproyectos/data/dofa/resumen_visual/construir_dofa.py` | `gestiondeproyectos/_dofa-resumen-visual.html` |
| Código abierto y riesgo de desastres (KN-CS) | `cyt/data/github-grd/resumen_visual/construir_github.py` (calcula las cifras con los CSV del artículo) | `cyt/_github-resumen-visual.html` |
| Escritura y publicación académica (KN-MTH · curso, 8 cajas) | `cyt/data/escritura/resumen_visual/construir_escritura.py` (lee módulos y conteos del curso y el informe de enlaces) | `cyt/_escritura-resumen-visual.html` |
| Prospectiva de CTeI (KN-REV) | `cyt/data/prospectiva/resumen_visual/construir_prospectiva.py` (anterior al constructor común) | `cyt/_prospectiva-resumen-visual.html` |

```bash
CRC=<ruta a cuadernos-reproducibles-crc000>/_templates/resumen-visual/construir.py
python gestiondeproyectos/data/dofa/resumen_visual/construir_dofa.py $CRC gestiondeproyectos/_dofa-resumen-visual.html
python cyt/data/github-grd/resumen_visual/construir_github.py $CRC cyt/_github-resumen-visual.html
quarto render <artículo>.qmd
```

El encabezado no lleva fila de contadores (decisión del autor, 2026-11-30): `kn_rv.py` la omite si la especificación no trae `kp_js`. Ningún generador del sitio la usa desde el 2026-11-30.

El tablero admite de 4 a 8 cajas (si son impares, la última ocupa todo el ancho) y necesita una función `drawFlow()` que redibuja el panel principal al abrir el desplegable.

## Hojas de referencia rápida (cheat sheets)

`kn_cs.py` es el constructor común de las hojas de referencia rápida, un componente opcional que va al final del artículo, en el callout `#cheat-sheet` (cuándo aplica: `references/cheat-sheet.md` del skill `articulo-kn`). Una misma especificación produce el fragmento HTML (`_<slug>-cheatsheet.html`) y, si se quiere, el PDF imprimible con Typst. Los ejemplos con resultado (`ej`) se compilan o ejecutan; nunca se escriben a mano.

| Artículo | Generador | Salida |
|---|---|---|
| Typst (KN-MTH) | `cyt/data/typst/cheatsheet/construir_cheatsheet.py` | `cyt/escrituraypublicacionacademica/_typst-cheatsheet.html` y `typst-cheatsheet.pdf` |
