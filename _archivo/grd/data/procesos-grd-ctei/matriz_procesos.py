#!/usr/bin/env python3
"""Matriz subproceso de la GRD × tecnología para el artículo «Procesos GRD y CTeI».

Cruza los 12 subprocesos de la Ley 1523 de 2012 (definiciones de UNGRD, 2022) con las 30 tecnologías
e innovaciones del inventario del artículo «Tecnologías e innovaciones» (T01–T30) en dos corpus:

  - Colombia: hoja Vigilancia-CTeI (producción científica colombiana en GRD desde 2020). Cada registro
    se asigna a uno o varios subprocesos de SU PROCESO (columna PROCESO, clasificada a mano) por
    palabras clave en título, título en español, palabras clave y objetivo.
  - Mundo: los 338 documentos del artículo «Tecnologías e innovaciones» (trabajos que citan a Izumi
    et al., 2019, y revisiones de OpenAlex), asignados a subprocesos por palabras clave en inglés.

Uso:  python3 matriz_procesos.py [--csv vigilancia.csv]
Salidas (en esta carpeta): asignacion_colombia_AAAA-MM-DD.csv, matriz_colombia.csv, matriz_mundo.csv,
ejemplos_mundo.csv y, junto al artículo, _procesos-grd-ctei-matriz.html (figura SVG con descripciones
emergentes).
"""
import argparse, csv, datetime, html, io, math, os, re, unicodedata, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
ART = os.path.normpath(os.path.join(AQUI, '..', '..', 'cienciaytecnologia'))
TI = os.path.join(AQUI, '..', 'tecnologias-innovaciones')
HOJA = '1x83kWcmNX5OJ1-aP36_liBzp7iJOz228xAkrAb5-RkE'
URL = f'https://docs.google.com/spreadsheets/d/{HOJA}/gviz/tq?tqx=out:csv&sheet=Vigilancia-CTeI'
HOY = datetime.date.today().isoformat()


def norm(s):
    return unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode()


# --- Subprocesos (Ley 1523 de 2012; UNGRD, 2022) -------------------------------------------------------
# Las respuestas estructurales o hidrológicas no son «respuesta» a emergencias.
NO_RESP = r'(?<!seismic )(?<!structural )(?<!site )(?<!dynamic )(?<!hydrological )(?<!spectral )(?<!seismic )'
SUB = [
    ('C1', 'Conocimiento', 'Identificación y caracterización de escenarios de riesgo',
     r'escenario|scenario|inventari|inventor|caracteriz|characteri[sz]|susceptib|zonific|zoning|zonation|catalog|mapa de amenaza|hazard map|cartograf|mapping'),
    ('C2', 'Conocimiento', 'Análisis y evaluación del riesgo',
     r'risk assessment|risk analys|risk evaluat|evaluacion del riesgo|evaluacion de riesgo|analisis del riesgo|analisis de riesgo|hazard assessment|evaluacion de (la )?amenaza|vulnerab|fragilit|exposure|exposicion|loss(es)? |perdidas|probabilis|risk model|riesgo sismico|seismic risk|damage estimat'),
    ('C3', 'Conocimiento', 'Monitoreo del riesgo',
     r'monitor|early warning|alerta temprana|sensor|telemetr|real.time|tiempo real|gnss|\bgps\b|insar|surveillance|vigilancia|observator|red de estaciones|station network|seguimiento'),
    ('C4', 'Conocimiento', 'Comunicación del riesgo',
     r'communicat|comunicac|percep|awareness|conciencia|educac|education|social media|redes sociales|divulg|apropiacion|citizen science|ciencia ciudadana|risk perception|outreach|museo|museum'),
    ('R1', 'Reduccion', 'Intervención prospectiva del riesgo',
     r'ordenamiento|land.use|land planning|urban planning|planificacion|planeacion|uso del suelo|building code|codigo de construccion|nsr.?10|regulat|reglament|normativ|prevencion|prevention|zonific|zoning|design guide|guia de diseno'),
    ('R2', 'Reduccion', 'Intervención correctiva del riesgo',
     r'mitigat|mitigac|retrofit|reforz|reinforc|estabiliz|stabili[sz]|obras? |protection work|dike|dique|levee|embankment|nature.based|basadas en la naturaleza|restoration|restaurac|reforest|reasentamiento|resettle|relocat|drainage|drenaje|seawall|espolon|groyne|groin|manglar|mangrove'),
    ('R3', 'Reduccion', 'Protección financiera',
     r'insur|seguro|financ|fiscal|catastrophe bond|bono catastrof|parametric|risk transfer|transferencia del riesgo|transferencia de riesgo|retencion|presupuest|budget|cost.benefit|costo.beneficio'),
    ('M1', 'Manejo', 'Preparación para la respuesta',
     r'prepared|preparac|simulac|simulation exercise|drill|contingen|evacua|emergency plan|plan de emergencia|training|capacitac|entrenamiento|logistic|stockpil|preposition'),
    ('M2', 'Manejo', 'Ejecución de la respuesta',
     NO_RESP + r'(disaster|emergency|humanitarian)? ?response|respuesta (a|ante|de) (la )?(emergencia|desastre|humanitari)|rescue|rescate|humanitari|relief|ayuda|atencion de (la )?emergencia|damage assessment|evaluacion de danos|triage|victim|shelter|albergue|first aid|search and'),
    ('M3', 'Manejo', 'Preparación para la recuperación',
     r'recovery plan|plan(es)? de recuperacion|pre.disaster recovery|preparacion para la recuperacion|build back better|reconstruir mejor|recovery preparedness|recovery framework|marco de recuperacion'),
    ('M4', 'Manejo', 'Ejecución de la recuperación',
     r'recover|recuperac|reconstruc|rehabilit|post.disaster|posdesastre|postdesastre|post.pandemi|postpandemi|pdna|resettlement after'),
]
# Términos de recuperación y respuesta que en Conocimiento o Reducción tienen otro sentido.
EXCL = re.compile(r'seismic response|structural response|site response|respuesta sismica|respuesta estructural|respuesta dinamica|respuesta hidrolog|hydrological response|response spectr|espectro de respuesta|dynamic response')

# --- Tecnologías e innovaciones (inventario T01–T30) ------------------------------------------------
TEC = [
    ('T01', 'Sensores remotos y satélites', 1, r'remote sens|teledetec|percepcion remota|sensores remotos|satelit|satellite|sentinel|landsat|modis|\bsar\b|insar|radar de apertura|earth observation|observacion de la tierra'),
    ('T02', 'Drones', 1, r'\bdron|\buav|unmanned aerial|vehiculo aereo no tripulado|\brpas\b'),
    ('T03', 'Internet de las cosas y sensores', 1, r'internet of things|\biot\b|internet de las cosas|wireless sensor|sensor network|red de sensores|low.cost sensor|sensores de bajo costo|crowdsens|smartphone sens|accelerometer|acelerometro'),
    ('T04', 'Radar meteorológico y telemetría', 1, r'weather radar|radar meteorolog|doppler|telemetr'),
    ('T05', 'Inteligencia artificial y aprendizaje automático', 2, r'artificial intelligence|inteligencia artificial|machine learning|aprendizaje automatico|deep learning|aprendizaje profundo|neural network|red(es)? neuronal|random forest|bosques? aleatorio|support vector|xgboost|convolutional|\blstm\b|\bcnn\b'),
    ('T06', 'Big data y analítica', 2, r'big data|data analytics|analitica de datos|grandes datos|data mining|mineria de datos'),
    ('T07', 'Sistemas de información geográfica', 2, r'\bgis\b|\bsig\b|geographic information|informacion geografica|geoespacial|geospatial|arcgis|qgis'),
    ('T08', 'Modelación y simulación', 2, r'numerical model|modelo numerico|modelacion|modelizacion|simulation|simulacion|hydrodynamic|hidrodinamic|hec.ras|iber\b|swmm|wrf\b|agent.based|basado en agentes|finite element|elementos finitos'),
    ('T09', 'Gemelos digitales y sistemas ciberfísicos', 2, r'digital twin|gemelo digital|cyber.physical|ciberfisic'),
    ('T10', 'Sistemas de alerta temprana', 3, r'early warning|alerta temprana|alarm system|sistema de alarma|\bsat\b'),
    ('T11', 'Redes sociales', 3, r'social media|redes sociales|twitter|facebook|whatsapp|tweets?\b'),
    ('T12', 'Crowdsourcing y ciencia ciudadana', 3, r'crowdsourc|citizen science|ciencia ciudadana|volunteered geographic|participatory mapping|cartografia participativa|mapeo participativo|openstreetmap'),
    ('T13', 'Comunicaciones móviles y 5G', 3, r'\b5g\b|mobile communic|comunicaciones moviles|mobile phone|telefon(o|ia) movil|celular|cell phone|\bsms\b|ad hoc network'),
    ('T14', 'Sistemas de apoyo a la decisión', 4, r'decision support|apoyo a la (toma de )?decision|situational awareness|conciencia situacional|dashboard|tablero|command and control|sistema de soporte'),
    ('T15', 'Computación en la nube y en el borde', 4, r'cloud comput|computacion en la nube|edge comput|google earth engine|fog comput'),
    ('T16', 'Blockchain', 4, r'blockchain|cadena de bloques'),
    ('T17', 'Realidad virtual, aumentada y juegos serios', 5, r'virtual reality|realidad virtual|augmented reality|realidad aumentada|serious game|juegos? serios?|gamif|mixed reality|realidad mixta|metaverse'),
    ('T18', 'Códigos de construcción y materiales resilientes', 6, r'building code|codigo de construccion|nsr.?10|norma sismo|seismic design|diseno sismo|retrofit|reforzamiento|concrete|concreto|steel|acero|bamboo|guadua|material(es)? resilient|resilient material|masonry|mamposteria|base isolat|aislamiento'),
    ('T19', 'Ingeniería fluvial', 6, r'river engineering|ingenieria fluvial|levee|dike|dique|embankment|jarillon|channel|canalizacion|bank protection|proteccion de orillas|check dam|presa'),
    ('T20', 'Robótica', 6, r'robot'),
    ('T21', 'Soluciones basadas en la naturaleza', 6, r'nature.based|basadas en la naturaleza|ecosystem.based|basada en ecosistemas|green infrastructure|infraestructura verde|mangrove|manglar|reforest|bioingenier|bioengineer'),
    ('T22', 'Seguros y financiamiento del riesgo', 7, r'insur|seguro|catastrophe bond|bono catastrof|parametric|risk financ|financiacion del riesgo|financiamiento del riesgo|risk transfer|transferencia del riesgo|proteccion financiera|financial protection'),
    ('T23', 'Pagos móviles y transferencias', 7, r'mobile money|mobile payment|pago movil|cash transfer|transferencias? monetari|cash.based|cash assistance|ayuda en efectivo'),
    ('T24', 'Gestión comunitaria del riesgo', 8, r'community.based|comunitari|community participation|participacion comunitaria|community resilience|resiliencia comunitaria|local communit'),
    ('T25', 'Mapas de amenaza', 8, r'hazard map|mapa de amenaza|mapas de amenaza|susceptibility map|mapa de susceptibilidad|zonificacion de amenaza|hazard zonation|microzon'),
    ('T26', 'Índices de vulnerabilidad y resiliencia', 8, r'vulnerability index|indice de vulnerabilidad|resilience index|indice de resiliencia|indice de riesgo|risk index|resilience indicator|indicadores de (vulnerabilidad|resiliencia|riesgo)'),
    ('T27', 'Plataformas nacionales y de información', 8, r'national platform|plataforma nacional|information system|sistema de informacion|data platform|plataforma de datos|geoportal|repositor'),
    ('T28', 'Evaluación de necesidades y estándares humanitarios', 8, r'needs assessment|evaluacion de necesidades|pdna|sphere|esfera|damage assessment|evaluacion de danos|edan\b|humanitarian standard'),
    ('T29', 'Conocimiento indígena y local', 8, r'indigenous|indigena|local knowledge|conocimiento local|traditional knowledge|conocimiento tradicional|saberes|ancestral|afro'),
    ('T30', 'Industria 4.0 y ciudades inteligentes', 8, r'industry 4|industria 4|smart cit|ciudades? inteligente'),
]
FAM = {1: 'Observación', 2: 'Datos y modelación', 3: 'Comunicación y alerta', 4: 'Decisión',
       5: 'Form.', 6: 'Infraestructura', 7: 'Finanzas', 8: 'Enfoques'}
CORTO = {'T01': 'Sensores remotos', 'T02': 'Drones', 'T03': 'Internet de las cosas', 'T04': 'Radar y telemetría',
         'T05': 'Inteligencia artificial', 'T06': 'Big data', 'T07': 'SIG', 'T08': 'Modelación', 'T09': 'Gemelos digitales',
         'T10': 'Alerta temprana', 'T11': 'Redes sociales', 'T12': 'Ciencia ciudadana', 'T13': 'Móviles y 5G',
         'T14': 'Apoyo a la decisión', 'T15': 'Nube y borde', 'T16': 'Blockchain', 'T17': 'Realidad virtual',
         'T18': 'Códigos y materiales', 'T19': 'Ingeniería fluvial', 'T20': 'Robótica', 'T21': 'Basadas en naturaleza',
         'T22': 'Seguros', 'T23': 'Pagos móviles', 'T24': 'Gestión comunitaria', 'T25': 'Mapas de amenaza',
         'T26': 'Índices', 'T27': 'Plataformas', 'T28': 'Necesidades (PDNA)', 'T29': 'Saber indígena y local',
         'T30': 'Ciudades inteligentes'}
CORTO_SUB = {'C1': 'Escenarios de riesgo (identificación)', 'C2': 'Análisis y evaluación del riesgo'}
SUBRE = [(c, p, n, re.compile(rx)) for c, p, n, rx in SUB]
TECRE = [(c, n, f, re.compile(rx)) for c, n, f, rx in TEC]


def subprocesos(texto, proceso=None):
    t = EXCL.sub(' ', texto)
    return [c for c, p, n, rx in SUBRE if (proceso is None or p == proceso) and rx.search(t)]


def tecnologias(texto):
    return [c for c, n, f, rx in TECRE if rx.search(texto)]


def leer_colombia(csv_local):
    if csv_local:
        txt = open(csv_local, encoding='utf-8').read()
    else:
        with urllib.request.urlopen(URL, timeout=90) as r:
            txt = r.read().decode('utf-8')
    filas = list(csv.DictReader(io.StringIO(txt)))
    vistos, out = set(), []
    for f in filas:  # duplicados por DOI o título
        clave = norm(f.get('DOI') or '').strip() or norm(f.get('TITULO') or '').strip()
        if not clave or clave in vistos:
            continue
        vistos.add(clave)
        out.append(f)
    return out


def leer_mundo():
    docs, vistos = [], set()
    for nombre in ('citantes_izumi2019_openalex.csv', 'revisiones_openalex_2026-12-02.csv'):
        for f in csv.DictReader(open(os.path.join(TI, nombre), encoding='utf-8')):
            doi = (f.get('doi') or '').lower()
            if doi in vistos:
                continue
            vistos.add(doi)
            texto = norm(' '.join([f.get('titulo', ''), f.get('resumen', ''), f.get('palabras_clave', '')]))
            docs.append({'doi': f.get('doi', ''), 'anio': f.get('anio', ''), 'titulo': f.get('titulo', ''),
                         'citas': int(float(f.get('citas') or 0)), 'texto': texto})
    return docs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--csv')
    a = ap.parse_args()
    PROC = {'Conocimiento', 'Reduccion', 'Manejo'}

    # Colombia
    col = leer_colombia(a.csv)
    mc = {(s[0], t[0]): [] for s in SUB for t in TEC}
    porsub = {s[0]: 0 for s in SUB}
    sin, asign = {p: 0 for p in PROC}, []
    for f in col:
        p = f.get('PROCESO', '').strip()
        if p not in PROC:
            continue
        txt = norm(' '.join(f.get(k, '') for k in ('TITULO', 'TITULO-ESP', 'Keywords', 'OBJETIVO', 'OBJECTIVE', 'TEMA')))
        ss, tt = subprocesos(txt, p), tecnologias(txt)
        if not ss:
            sin[p] += 1
        for s in ss:
            porsub[s] += 1
            for t in tt:
                mc[(s, t)].append(f)
        asign.append({'ID': f.get('ID'), 'AÑO': f.get('AÑO'), 'PROCESO': p, 'TEMA': f.get('TEMA'),
                      'subprocesos': ';'.join(ss), 'tecnologias': ';'.join(tt), 'TITULO-ESP': f.get('TITULO-ESP') or f.get('TITULO')})
    n_col = len(asign)

    # Mundo
    mun = leer_mundo()
    mm = {(s[0], t[0]): [] for s in SUB for t in TEC}
    porsub_m = {s[0]: 0 for s in SUB}
    for d in mun:
        ss, tt = subprocesos(d['texto']), tecnologias(d['texto'])
        for s in ss:
            porsub_m[s] += 1
            for t in tt:
                mm[(s, t)].append(d)

    # Tablas
    with open(os.path.join(AQUI, f'asignacion_colombia_{HOY}.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(asign[0].keys()))
        w.writeheader(); w.writerows(asign)
    for nombre, m in (('matriz_colombia.csv', mc), ('matriz_mundo.csv', mm)):
        with open(os.path.join(AQUI, nombre), 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh)
            w.writerow(['subproceso'] + [t[0] for t in TEC])
            for s in SUB:
                w.writerow([s[0]] + [len(m[(s[0], t[0])]) for t in TEC])
    with open(os.path.join(AQUI, 'ejemplos_mundo.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['subproceso', 'tecnologia', 'n', 'doi', 'anio', 'citas', 'titulo'])
        for (s, t), docs in mm.items():
            if docs:
                d = max(docs, key=lambda x: x['citas'])
                w.writerow([s, t, len(docs), d['doi'], d['anio'], d['citas'], d['titulo']])
    with open(os.path.join(AQUI, 'resumen_subprocesos.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['subproceso', 'proceso', 'nombre', 'colombia_n', 'mundo_n', 'tec_colombia', 'tec_mundo', 'brechas'])
        for c, p, n, _ in SUB:
            tc = sum(1 for t in TEC if mc[(c, t[0])])
            tm = sum(1 for t in TEC if len(mm[(c, t[0])]) >= 2)
            br = ';'.join(t[0] for t in TEC if len(mm[(c, t[0])]) >= 2 and not mc[(c, t[0])])
            w.writerow([c, p, n, porsub[c], porsub_m[c], tc, tm, br])

    figura(mc, mm, porsub, porsub_m, n_col, len(mun), sin)
    print('Colombia:', n_col, 'registros; sin subproceso:', sin)
    print('por subproceso CO:', porsub)
    print('por subproceso MUNDO:', porsub_m, 'de', len(mun))


COL = {'Conocimiento': '#1E9BD7', 'Reduccion': '#7DB935', 'Manejo': '#1AA36F'}


def figura(mc, mm, porsub, porsub_m, n_col, n_mun, sin):
    """SVG con filas = subprocesos, columnas = tecnologías; círculo lleno = Colombia, anillo = mundo."""
    cw, rh, x0, y0 = 26, 30, 300, 150
    w = x0 + cw * len(TEC) + 70
    h = y0 + rh * len(SUB) + 64 + 3 * 8
    maxc = max(len(v) for v in mc.values()) or 1
    e = lambda s: html.escape(str(s), quote=True)
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="mtz-t mtz-d" '
         f'style="width:100%;min-width:900px;height:auto;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif">',
         '<title id="mtz-t">Matriz de subprocesos de la gestión del riesgo y tecnologías</title>',
         f'<desc id="mtz-d">Círculo lleno: publicaciones colombianas ({n_col} registros de Vigilancia-CTeI) que '
         f'tratan el subproceso y mencionan la tecnología; el tamaño crece con el número. Anillo gris: la literatura '
         f'mundial ({n_mun} documentos) documenta la combinación en al menos dos documentos.</desc>']
    # familias (encabezado superior)
    fams = {}
    for i, (c, n, f, _) in enumerate(TEC):
        fams.setdefault(f, []).append(i)
    for f, idx in fams.items():
        xa, xb = x0 + idx[0] * cw, x0 + (idx[-1] + 1) * cw
        tono = '#F2F4F5' if f % 2 else '#FFFFFF'
        o.append(f'<rect x="{xa}" y="{y0 - 6}" width="{xb - xa}" height="{rh * len(SUB) + 3 * 8 + 6}" fill="{tono}"/>')
        o.append(f'<text x="{(xa + xb) / 2}" y="16" font-size="10.5" font-weight="600" fill="#37474F" text-anchor="middle">{e(FAM[f])}</text>')
        o.append(f'<line x1="{xa + 2}" x2="{xb - 2}" y1="22" y2="22" stroke="#90A4AE" stroke-width="1"/>')
    for i, (c, n, f, _) in enumerate(TEC):
        x = x0 + i * cw + cw / 2
        o.append(f'<text transform="translate({x + 4},{y0 - 12}) rotate(-60)" font-size="10.5" fill="#263238">'
                 f'<title>{e(c)} · {e(n)}</title>{e(c[1:])} {e(CORTO[c])}</text>')
    # filas
    y = y0
    proc_prev = None
    for k, (s, p, nom, _) in enumerate(SUB):
        if proc_prev and p != proc_prev:
            y += 8
        proc_prev = p
        cy = y + rh / 2
        o.append(f'<rect x="4" y="{y + 3}" width="6" height="{rh - 6}" rx="2" fill="{COL[p]}"/>')
        o.append(f'<text x="16" y="{cy + 4}" font-size="11.5" fill="#263238"><tspan font-weight="700">{e(s)}</tspan> {e(CORTO_SUB.get(s, nom))}'
                 f'<title>{e(nom)}: {porsub[s]} publicaciones colombianas; {porsub_m[s]} documentos mundiales</title></text>')
        o.append(f'<line x1="{x0}" x2="{x0 + cw * len(TEC)}" y1="{y + rh}" y2="{y + rh}" stroke="#ECEFF1"/>')
        for i, (c, n, f, _) in enumerate(TEC):
            cx = x0 + i * cw + cw / 2
            nc, nm = len(mc[(s, c)]), len(mm[(s, c)])
            tip = [f'{s} {nom} × {c} {n}', f'Colombia: {nc} publicaciones', f'Mundo: {nm} documentos']
            if nm:
                d = max(mm[(s, c)], key=lambda x: x['citas'])
                tip.append(f'Ejemplo mundial: {d["titulo"]} ({d["anio"]}) {d["doi"]}')
            if nc:
                f0 = mc[(s, c)][0]
                tip.append(f'Ejemplo colombiano: {f0.get("TITULO-ESP") or f0.get("TITULO")} ({f0.get("AÑO")})')
            tip = e('\n'.join(tip))
            g = [f'<g><title>{tip}</title><rect x="{cx - cw / 2}" y="{y}" width="{cw}" height="{rh}" fill="transparent"/>']
            if nm >= 2:
                g.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="none" stroke="#78909C" stroke-width="1.4"/>')
            if nc:
                r = 2.6 + 7.4 * math.sqrt(nc / maxc)
                g.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{COL[p]}" fill-opacity="0.9"/>')
            g.append('</g>')
            o.append(''.join(g))
        y += rh
    # leyenda
    ly = y + 22
    o.append(f'<circle cx="22" cy="{ly}" r="6" fill="#1E9BD7"/><text x="34" y="{ly + 4}" font-size="11" fill="#37474F">Publicaciones colombianas (tamaño ∝ número; máx. {maxc})</text>')
    o.append(f'<circle cx="352" cy="{ly}" r="10" fill="none" stroke="#78909C" stroke-width="1.4"/><text x="368" y="{ly + 4}" font-size="11" fill="#37474F">Documentada en la literatura mundial (≥ 2 documentos)</text>')
    o.append(f'<text x="22" y="{ly + 24}" font-size="11" fill="#37474F">Anillo vacío = brecha: el mundo la usa, Colombia no la investiga</text>')
    o.append('</svg>')
    frag = ('<div class="matriz-procesos" style="overflow-x:auto;margin:1rem 0">\n' + '\n'.join(o) + '\n</div>\n')
    open(os.path.join(ART, '_procesos-grd-ctei-matriz.html'), 'w', encoding='utf-8').write(frag)


if __name__ == '__main__':
    main()
