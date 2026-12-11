"""Primer proyecto reproducible: emergencias reportadas a la UNGRD, 2019-2022.

Uso (desde la carpeta del proyecto):
    python python/analisis.py
Descarga los datos abiertos (datos.gov.co, conjunto wwkg-r6te, licencia CC BY-SA 4.0) si no están,
los ordena y produce una tabla y una figura en resultados/.
"""
from pathlib import Path
import urllib.request

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

URL = "https://www.datos.gov.co/resource/wwkg-r6te.csv?$limit=50000"
CRUDOS = Path("datos/crudos/emergencias_ungrd.csv")
RESULTADOS = Path("resultados")

# 1. Importar: los datos crudos se descargan una vez y no se editan a mano
if not CRUDOS.exists():
    CRUDOS.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(URL, CRUDOS)
df = pd.read_csv(CRUDOS)

# 2. Ordenar: tipos correctos y nombres uniformes
df["fecha"] = pd.to_datetime(df["fecha"])
df["anio"] = df["fecha"].dt.year
df["evento"] = df["evento"].str.strip().str.upper()

# 3. Transformar: eventos por tipo y año, y familias afectadas
top = df["evento"].value_counts().head(6).index
tabla = (df[df["evento"].isin(top)]
         .pivot_table(index="evento", columns="anio", values="fecha", aggfunc="count", fill_value=0))
tabla["total"] = tabla.sum(axis=1)
tabla = tabla.sort_values("total", ascending=False)
RESULTADOS.mkdir(exist_ok=True)
tabla.to_csv(RESULTADOS / "eventos_por_anio.csv")

# 4. Visualizar
ax = tabla.drop(columns="total").T.plot(marker="o", figsize=(7, 4))
ax.set_xlabel("Año"); ax.set_ylabel("Emergencias reportadas")
ax.set_title("Seis tipos de emergencia más frecuentes, UNGRD 2019-2022")
ax.legend(fontsize=8, frameon=False)
plt.tight_layout(); plt.savefig(RESULTADOS / "eventos_por_anio.png", dpi=150)

# 5. Comunicar: un resumen que el informe puede citar
print(f"Registros: {len(df)} · periodo {df['anio'].min()}-{df['anio'].max()} · "
      f"tipos de evento: {df['evento'].nunique()} · municipios: {df['divipola'].nunique()}")
print(tabla)
