# Primer proyecto reproducible: emergencias reportadas a la UNGRD, 2019-2022 (versión en R).
# Uso (desde la carpeta del proyecto):  Rscript R/analisis.R
library(readr); library(dplyr); library(tidyr); library(ggplot2)

url    <- "https://www.datos.gov.co/resource/wwkg-r6te.csv?$limit=50000"
crudos <- "datos/crudos/emergencias_ungrd.csv"

# 1. Importar
if (!file.exists(crudos)) {
  dir.create(dirname(crudos), recursive = TRUE, showWarnings = FALSE)
  download.file(url, crudos, quiet = TRUE)
}
df <- read_csv(crudos, show_col_types = FALSE)

# 2. Ordenar y 3. Transformar
df <- df |> mutate(anio = as.integer(format(fecha, "%Y")), evento = toupper(trimws(evento)))
top <- df |> count(evento, sort = TRUE) |> slice_head(n = 6) |> pull(evento)
tabla <- df |> filter(evento %in% top) |> count(evento, anio) |>
  pivot_wider(names_from = anio, values_from = n, values_fill = 0)
dir.create("resultados", showWarnings = FALSE)
write_csv(tabla, "resultados/eventos_por_anio_R.csv")

# 4. Visualizar
g <- df |> filter(evento %in% top) |> count(evento, anio) |>
  ggplot(aes(anio, n, colour = evento)) + geom_line() + geom_point() +
  labs(x = "Año", y = "Emergencias reportadas", colour = NULL,
       title = "Seis tipos de emergencia más frecuentes, UNGRD 2019-2022") +
  theme_minimal()
ggsave("resultados/eventos_por_anio_R.png", g, width = 7, height = 4, dpi = 150)

# 5. Comunicar
cat(sprintf("Registros: %d · periodo %d-%d · tipos de evento: %d\n",
            nrow(df), min(df$anio), max(df$anio), n_distinct(df$evento)))
print(tabla)
