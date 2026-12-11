"""Construye grd/politica-publica/plan-nacional-desarrollo.qmd.

Uso (desde la carpeta MR-Web): python grd/data/pnd/construir_articulo_pnd.py
Toma cuerpo_pnd.qmd.txt (análisis escrito a mano; sin extensión .qmd para que Quarto no lo renderice) y genera,
desde pnd_estructura.json, la sección de los siete ejes y las tablas de menciones. Comprueba que las cifras
escritas a mano coincidan con las calculadas.
"""
import json, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(AQUI))
from textos_pnd import EJES, TEMAS

N = json.load(open(AQUI / 'pnd_estructura.json', encoding='utf-8'))
ULTIMA = 496
def nodo(i): return next(n for n in N if n['id'] == i)
def hijos(i, nivel): return [n for n in N if n['nivel'] == nivel and n['id'] and n['id'].rsplit('.', 1)[0] == i]
def desc(e): return [n for n in N if n['id'] and n['id'].split('.')[0] == e]
def pags(e):
    return nodo(e)['pagina'], (nodo(str(int(e) + 1))['pagina'] - 1 if e != '7' else ULTIMA)

INTRO = {
 '1': 'El eje sitúa a los territorios como protagonistas del desarrollo. Agrupa el país en 13 Regiones Milagro, alrededor de las cuales se estructuran megaproyectos y proyectos de alto impacto, y fortalece las capacidades, la información y la coordinación de los gobiernos territoriales.',
 '2': 'Conecta la educación, la formación para el trabajo y el talento científico con el desarrollo social y productivo. Aquí la ciencia, la tecnología y la innovación aparecen como formación de talento (tema 2.3).',
 '3': 'Agrupa seguridad y defensa, justicia, democracia, víctimas y política exterior, bajo la idea de que la seguridad es la base para proteger los derechos y hacer efectivo el orden constitucional.',
 '4': 'Es el eje con más estrategias. Reúne salud y alimentación, pobreza y protección social, cuidado, cultura y deporte, vivienda y servicios públicos, y pueblos étnicos.',
 '5': '«No hay Patria Milagro sin una economía milagro. Y para eso, la misión es crecer». Busca el crecimiento con inversión privada, transformación productiva (donde está la estrategia central de I+D+i, la 5.2.1), comercio exterior y gestión del agua y la biodiversidad.',
 '6': 'Reorganiza el Estado alrededor de cuatro relaciones: con el ciudadano, con el sector productivo, consigo mismo y con las finanzas públicas.',
 '7': 'Responde al sismo del 10 de agosto de 2026 y a los riesgos de desastres del país. Los temas 7.1 a 7.3 atienden la reconstrucción de los municipios afectados y el 7.4, la prevención y la adaptación en todo el territorio. Su análisis a fondo está en la [última sección](#el-eje-7-frente-a-la-gestión-del-riesgo-y-la-ctei).',
}

ejes = [n for n in N if n['nivel'] == 'eje']
out = []
for e in ejes:
    i = e['id']; ini, fin = pags(i); temas = hijos(i, 'tema')
    est = [n for n in desc(i) if n['nivel'] == 'estrategia']
    out += [f"### {i}. {EJES[i][0]} {{#eje-{i}}}", "", INTRO[i], "",
            f"*Páginas {ini} a {fin} · {len(temas)} temas · {len(est)} estrategias.*", "",
            "```{=html}", f"{{{{< include _pnd-rv-eje-{i}.html >}}}}", "```", ""]
    for t in temas:
        es = hijos(t['id'], 'estrategia')
        out += [f"#### {t['id']} {t['titulo']} {{#tema-{t['id'].replace('.', '-')}}}", "",
                f"**Objetivo.** {TEMAS[t['id']]} *(p. {t['pagina']})*", "",
                "| Estrategia | Páginas | Iniciativas con nombre propio (detección automática) |", "|---|---|---|"]
        for x in es:
            ini_ = '; '.join(x['iniciativas']) if x['iniciativas'] else '—'
            out.append(f"| {x['id']} {x['titulo']} | {x['pagina']}-{x['pagina_fin']} | {ini_} |")
        out.append("")
EJES_MD = "\n".join(out)

def tabla(campo, titulo):
    filas = ["| Eje | Menciones | % del total | Estrategias con al menos una |", "|---|---|---|---|"]
    tot = sum(n[campo] for n in N)
    for e in ejes:
        d = desc(e['id']); m = sum(n[campo] for n in d); es = [n for n in d if n['nivel'] == 'estrategia']
        filas.append(f"| {e['id']}. {EJES[e['id']][0]} | {m} | {100 * m / tot:.0f} % | {sum(1 for n in es if n[campo])} de {len(es)} |")
    intro = sum(n[campo] for n in N if n['nivel'] == 'introduccion')
    filas.append(f"| Capítulos de visión | {intro} | {100 * intro / tot:.0f} % | — |")
    filas.append(f"| **Total** | **{tot}** | 100 % | **{sum(1 for n in N if n['nivel'] == 'estrategia' and n[campo])} de {sum(1 for n in N if n['nivel'] == 'estrategia')}** |")
    return "\n".join(filas) + f"\n\n: {titulo}"

# Cifras escritas a mano en el cuerpo
G = sum(n['menciones_desastres'] for n in N); G7 = sum(n['menciones_desastres'] for n in desc('7'))
fuera = [n for n in N if n['nivel'] == 'estrategia' and not n['id'].startswith('7')]
assert (G, G7, round(100 * G7 / G), sum(1 for n in fuera if n['menciones_desastres']), len(fuera)) == (280, 227, 81, 10, 112), (G, G7)
CT = sum(n['menciones_ctei'] for n in N)
assert (CT, sum(1 for n in N if n['nivel'] == 'estrategia' and n['menciones_ctei'])) == (540, 65), CT
assert sum(len(n['iniciativas']) for n in N) == 367
assert len([n for n in desc('4') if n['nivel'] == 'estrategia']) == max(len([n for n in desc(e['id']) if n['nivel'] == 'estrategia']) for e in ejes)

cuerpo = (AQUI / 'cuerpo_pnd.qmd.txt').read_text(encoding='utf-8')
for marca in ('<!--EJES-->', '<!--TABLA_DESASTRES-->', '<!--TABLA_CTEI-->'):
    assert cuerpo.count(marca) == 1, marca
texto = (cuerpo.replace('<!--EJES-->', EJES_MD)
         .replace('<!--TABLA_DESASTRES-->', tabla('menciones_desastres', 'Menciones de términos de desastres por eje (criterio estricto). La bibliografía de cada eje no se cuenta.'))
         .replace('<!--TABLA_CTEI-->', tabla('menciones_ctei', 'Menciones de ciencia, CTeI, I+D, Minciencias, investigación e innovación por eje. La bibliografía no se cuenta.')))
(RAIZ / 'grd/politica-publica/plan-nacional-desarrollo.qmd').write_text(texto, encoding='utf-8')
print('ok', len(texto.split()), 'palabras')
