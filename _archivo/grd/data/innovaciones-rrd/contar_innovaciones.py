"""Cuenta la presencia de las 30 innovaciones de Izumi et al. (2019) en las hojas de vigilancia de Colombia.

Lee Vigilancia-CTeI (titulo, palabras clave y objetivo, 2020-2026), Vigilancia_Patentes (titulo) y
Vigilancia-Repos (titulo y descripcion) por gviz y escribe conteos_AAAA-MM-DD.csv. Los patrones son
expresiones regulares en ingles y espanol; los conteos son indicativos (no se revisaron coincidencia por
coincidencia). Uso: python3 contar_innovaciones.py
"""
import datetime, pandas as pd

ID = "1x83kWcmNX5OJ1-aP36_liBzp7iJOz228xAkrAb5-RkE"
url = lambda s: f"https://docs.google.com/spreadsheets/d/{ID}/gviz/tq?tqx=out:csv&sheet={s}"

INNOVACIONES = [  # (codigo, nombre, patron publicaciones/repos, patron patentes o None)
    ("P01", "SIG y sensores remotos", r"\bgis\b|\bsig\b|sistemas? de informaci[oó]n geogr|remote sensing|teledetecci|percepci[oó]n remota|satellite|sat[eé]lit|sentinel|landsat", r"sat[eé]lit|georreferenc"),
    ("P02", "Drones", r"\buavs?\b|\bdrones?\b|\bdron\b|unmanned aerial|no tripulad", r"\bdron|no tripulad"),
    ("P03", "Redes sociales (SNS)", r"social media|twitter|facebook|whatsapp|redes sociales digitales|medios sociales", r"redes sociales"),
    ("P04", "Concreto y acero en infraestructura", r"reinforced concrete|concreto reforzado|hormig[oó]n armado|steel structure|estructuras? de acero|concrete", r"concreto|hormig[oó]n|acero"),
    ("P05", "Seguros de riesgo de desastres", r"insurance|seguros?|reaseguro|parametric|protecci[oó]n financiera|cat bond|bonos? catastr", r"seguro"),
    ("P06", "Radio de prevencion y telemetria", r"telemetr|radio(?:comunicaci|difusi| de emergencia)|emergency radio|siren|sirena", r"telemetr|sirena|radio"),
    ("P07", "Escuela-refugio frente a ciclones", r"shelter|refugio|albergue", r"refugio|albergue"),
    ("P08", "Codigo sismico", r"seismic code|building code|nsr-?10|c[oó]digo s[ií]smico|norma sismo|reglamento colombiano de construcci", None),
    ("P09", "Microzonificacion sismica", r"micro-?zon|site effect|efectos? de sitio|site amplification|amplificaci[oó]n s[ií]smica", None),
    ("P10", "Alerta sismica temprana", r"earthquake early warning|alerta s[ií]smica|alerta temprana (?:de|por|ante) (?:sismo|terremoto)", r"alerta s[ií]smica|alarma s[ií]smica|antis[ií]smica|terremoto"),
    ("P11", "Radar Doppler", r"doppler|weather radar|radar meteorol", r"radar"),
    ("P12", "Materiales resilientes", r"resilient material|self-healing|autorrepar|fibra(?:s)? de carbono|frp\b|bamb[uú]|guadua|base isolat|aislamiento s[ií]smico|disipador", r"aislador|disipador|amortiguador|s[ií]smico"),
    ("P13", "Cosecha de agua lluvia", r"rainwater harvest|cosecha de agua|captaci[oó]n de agua lluvia|aguas? lluvias?", r"agua lluvia|aguas lluvias"),
    ("P14", "Sondeo de resistividad electrica", r"electrical resistivity|resistividad el[eé]ctrica|\bert\b|sondeo el[eé]ctrico|geoel[eé]ctric", r"resistividad"),
    ("A01", "Gestion comunitaria del riesgo (CBDRR)", r"community-based|comunitari|community participation|participaci[oó]n comunitaria|community resilience|resiliencia comunitaria", None),
    ("A02", "Marco de Hyogo / Sendai", r"hyogo|sendai", None),
    ("A03", "Mapas de amenaza", r"hazard map|susceptibility map|mapa de amenaza|zonificaci[oó]n de (?:la )?amenaza|mapas? de susceptibilidad|hazard zonation|zonificaci[oó]n", None),
    ("A04", "Plataformas nacionales", r"national platform|plataforma nacional", None),
    ("A05", "Escuelas y hospitales seguros", r"safe school|safe hospital|escuela segura|hospital seguro|school safety|seguridad escolar|hospital", None),
    ("A06", "Indices de vulnerabilidad y resiliencia", r"vulnerability index|resilience index|[ií]ndice de vulnerabilidad|[ií]ndice de resiliencia|composite index|[ií]ndice compuesto|indicadores? de (?:riesgo|vulnerabilidad|resiliencia)", None),
    ("A07", "Crowdsourcing", r"crowdsourc|citizen science|ciencia ciudadana|volunteered geographic|participatory mapping|cartograf[ií]a (?:social|participativa)", None),
    ("A08", "Estandar Esfera", r"sphere standard|est[aá]ndar(?:es)? esfera|proyecto esfera|humanitarian standard", None),
    ("A09", "Terminologia de resiliencia y vulnerabilidad", r"terminolog|conceptual framework|marco conceptual|definition of resilience|definici[oó]n de (?:resiliencia|vulnerabilidad)", None),
    ("A10", "Evaluacion de necesidades posdesastre (PDNA)", r"pdna|post-?disaster needs|necesidades post|evaluaci[oó]n de da[nñ]os|damage assessment|edan", None),
    ("A11", "Iniciativas de ciudades resilientes", r"resilient cit|ciudades? resiliente|making cities resilient|mcr2030|100 resilient", None),
    ("A12", "Pagos moviles y transferencias", r"mobile payment|pagos? m[oó]vil|cash transfer|transferencias? monetari|mobile money|billetera", None),
    ("A13", "Costo-beneficio de la prevencion", r"cost-benefit|costo-beneficio|beneficio-costo|benefit-cost|return on investment|retorno de (?:la )?inversi", None),
    ("A14", "Practicas tradicionales y evacuacion", r"evacuat|evacuaci|traditional practice|pr[aá]cticas? tradicional", None),
    ("A15", "Tecnologia indigena para la RRD", r"indigenous|ind[ií]gena|ancestral|traditional knowledge|conocimiento tradicional|saberes", None),
    ("A16", "Ingenieria fluvial", r"river engineering|ingenier[ií]a fluvial|river training|channel|encauzamiento|dique|levee|obras? hidr[aá]ulicas|riverbank|margen", r"dique|muro de contenci|gavi[oó]n|encauz|control de (?:erosi|inundac)"),
]

def main():
    v = pd.read_csv(url("Vigilancia-CTeI")).dropna(subset=["ID"])
    v["AÑO"] = pd.to_numeric(v["AÑO"], errors="coerce")
    v = v[v["AÑO"].between(2020, 2026)]
    tv = v[["TITULO", "TITULO-ESP", "Keywords", "OBJECTIVE", "OBJETIVO"]].fillna("").astype(str).agg(" ".join, axis=1).str.lower()
    tp = pd.read_csv(url("Vigilancia_Patentes")).dropna(subset=["Clase IPC"])["Título"].fillna("").str.lower()
    r = pd.read_csv(url("Vigilancia-Repos"))
    tr = r[["TITULO", "DESCRIPCION"]].fillna("").astype(str).agg(" ".join, axis=1).str.lower()
    filas = []
    for cod, nombre, pv, pp in INNOVACIONES:
        mv = tv.str.contains(pv, regex=True)
        filas.append(dict(cod=cod, innovacion=nombre, pub=int(mv.sum()),
                          pub20_22=int((mv & (v["AÑO"] <= 2022)).sum()), pub23_26=int((mv & (v["AÑO"] >= 2023)).sum()),
                          patentes=int(tp.str.contains(pp, regex=True).sum()) if pp else None,
                          repos=int(tr.str.contains(pv, regex=True).sum())))
    salida = f"conteos_{datetime.date.today()}.csv"
    pd.DataFrame(filas).to_csv(salida, index=False)
    print("Escrito", salida)

if __name__ == "__main__":
    main()
