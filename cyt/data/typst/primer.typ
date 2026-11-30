#set page(paper: "a4", margin: 2.5cm)
#set text(lang: "es", size: 11pt)
#set heading(numbering: "1.")

= Introducción

Typst permite escribir texto con *énfasis*, _cursiva_ y listas:

- Compilación rápida
- Sintaxis simple

+ Elemento numerado uno
+ Elemento numerado dos

La suma de los primeros $n$ números es:

$ sum_(k=1)^n k = (n(n+1)) / 2 $

#figure(
  table(
    columns: 3,
    [*Municipio*], [*Eventos*], [*Año*],
    [Bucaramanga], [12], [2024],
    [Floridablanca], [7], [2024],
  ),
  caption: [Tabla de ejemplo.],
) <tab-ejemplo>

Como se ve en la @tab-ejemplo, las referencias cruzadas son automáticas.
