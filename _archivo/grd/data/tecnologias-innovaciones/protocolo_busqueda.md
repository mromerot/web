# Protocolo de búsqueda: Tecnologías e innovaciones (2026-12-02)

1. Catálogo de 30 innovaciones (Izumi et al., 2019a): ya analizado en grd/cienciaytecnologia/innovaciones-rrd.qmd.
2. Trabajos que citan Izumi et al. (2019b), DOI 10.1016/j.pdisas.2019.100033 (OpenAlex W2953834240):
   filtro `cites:W2953834240`, 197 trabajos (2019-2026), 152 con resumen -> citantes_izumi2019_openalex.csv.
   Google Académico (cites=1944110833696070771) no se descargó: no permite descarga automática.
3. Libro Sakurai y Shaw (2021), DOI 10.1007/978-981-16-0360-0: PDF completo (262 páginas), leído.
4. Revisiones en OpenAlex: filtro `title.search:disaster|disasters`, `title_and_abstract.search:<familia>`,
   `type:review`, `from_publication_date:2019-01-01`, orden por citas; 16 familias; 462 identificados;
   15 por familia descargados; 142 únicos -> revisiones_openalex_2026-12-02.csv.
5. Corpus combinado: 338 documentos únicos con título y resumen. Conteo por expresiones regulares en título y
   resumen -> frecuencia_tecnologias_2026-12-02.csv. Periodos 2019-2022 (142) y 2023-2026 (196).
6. Criterio de emergencia: % crece >= 1,5 veces o aparece en el segundo periodo, y >= 10 documentos;
   señal débil si < 10 documentos. Referencias clave verificadas en OpenAlex -> referencias_clave.csv.
