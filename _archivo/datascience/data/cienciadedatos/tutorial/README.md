# Emergencias UNGRD 2019-2022: primer proyecto reproducible

Ejemplo del tutorial del artículo «Aprender ciencia de datos» de MR-Web.

```
proyecto/
├── README.md            qué es, cómo se ejecuta, de dónde vienen los datos
├── datos/crudos/        datos descargados: no se editan a mano (ignorados por Git)
├── python/analisis.py   importar → ordenar → transformar → visualizar → comunicar
├── R/analisis.R         lo mismo en R
├── resultados/          tablas y figuras generadas por el código
└── .gitignore
```

Datos: «Emergencias UNGRD», datos.gov.co, conjunto `wwkg-r6te`, licencia CC BY-SA 4.0.

```bash
python python/analisis.py     # o: Rscript R/analisis.R
```
