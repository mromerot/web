"""Resúmenes visuales del artículo «Plan Nacional de Desarrollo 2026-2030» (MR-Web, grd/politica-publica/plan-nacional-desarrollo.qmd).

Uso: python construir_pnd_rv.py <ruta a construir.py de CRC000> <carpeta de salida>
Produce 8 fragmentos con el constructor común kn_rv.py:
  _pnd-rv-general.html   una caja por eje (7)
  _pnd-rv-eje-N.html     una caja por tema del eje N (de 3 a 6)
Las cifras (páginas, estrategias, menciones) salen de ../pnd_estructura.json, generado por segmentar_pnd.py.
Las frases de cada eje y tema resumen el objetivo que declara el documento; si el artículo cambia, actualízalas aquí.
"""
import importlib.util, json, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
SALIDA = Path(sys.argv[2])
NODOS = json.load(open(AQUI.parent / 'pnd_estructura.json', encoding='utf-8'))
ULTIMA_PAGINA = 496

sys.path.insert(0, str(AQUI.parent))
from textos_pnd import EJES, TEMAS

def nodo(i): return next(n for n in NODOS if n['id'] == i)
def hijos(i, nivel): return [n for n in NODOS if n['nivel'] == nivel and n['id'] and n['id'].rsplit('.', 1)[0] == i]
def descendientes(e): return [n for n in NODOS if n['id'] and n['id'].split('.')[0] == e]
def corto(t, m=46): return t if len(t) <= m else t[:m].rsplit(' ', 1)[0] + '…'
def paginas_eje(e):
    ini = nodo(e)['pagina']; sig = [nodo(str(int(e) + 1))['pagina']] if e != '7' else [ULTIMA_PAGINA + 1]
    return ini, sig[0] - 1

ES = lambda s: s.replace('\\', '\\\\').replace('`', "'").replace('${', '$ {')

CSS = """#crcd #crcd-flow{height:118px}
#crcd .lst{margin:6px 0 0;padding-left:18px;font-size:12.5px;line-height:1.35}
#crcd .lst li{margin:0 0 2px}"""

BARS_JS = r"""
const hb=(f,p,L,col,u,sf)=>{const W=f.clientWidth,H=f.clientHeight,top=u?17:0,n=L.length,rh=Math.min(26,(H-2-top)/n),lw=Math.min(170,W*.5),mx=Math.max(...L.map(r=>r[1]),1);
  const cap=u?`<text x="0" y="11" class="ax" style="font-size:10.5px;font-weight:700;fill:var(--muted)">${esc(u)}</text><text x="${W-2}" y="11" text-anchor="end" class="ax" style="font-size:10.5px;fill:var(--muted)">máx. ${mx}${sf||''}</text>`:'';
  return cap+L.map(([t,v,tt],k)=>{const q=ease(p*1.6-k*.08),y=top+k*rh;return `<g data-t="${esc((tt||t)+': '+v+(sf||''))}"><text x="0" y="${y+rh/2+3.5}" style="font-size:${rh<14?9:10.5}px">${esc(t.length>Math.floor(lw/(rh<14?5:5.8))?t.slice(0,Math.floor(lw/(rh<14?5:5.8))-1)+'…':t)}</text><rect x="${lw}" y="${y+2}" width="${(W-lw-40)*v/mx*q}" height="${Math.max(3,rh-5)}" rx="2" fill="${col}"/><text x="${W-2}" y="${y+rh/2+3.5}" text-anchor="end" style="font-size:${rh<14?9:10.5}px;font-weight:700">${v}${sf||''}</text></g>`;}).join('');};
const DR=T.map((c,k)=>p=>hb(figs[k],p,c.bars,c.col||'#0279b0',c.u,c.sf));
"""

def flujo_js(items, titulo_sel):
    """Panel principal: nodos clicables (temas o niveles) con su descripción."""
    return r"""
const PS=""" + json.dumps(items, ensure_ascii=False) + r""";
const flEl=$('crcd-flow');let sel=0;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=PS.length,dx=(W-40)/Math.max(n-1,1),y=H*.42,X=k=>n===1?W/2:20+k*dx;
  let s=`<line x1="${X(0)}" x2="${X(n-1)}" y1="${y}" y2="${y}" class="ed"/>`;
  PS.forEach((p,k)=>{const on=k===sel,c='#0a2f5c';s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${X(k)}" cy="${y}" r="${on?17:14}" fill="${on?c:css('--bg')}" stroke="${c}" stroke-width="2"/><text x="${X(k)}" y="${y+4.5}" text-anchor="middle" style="font-weight:800;font-size:11.5px;fill:${on?'#fff':c}">${p.c}</text><text x="${X(k)}" y="${y+(dx<80&&k%2?50:34)}" text-anchor="${k===0&&n>1?'start':k===n-1&&n>1?'end':'middle'}" style="font-size:${dx<80?9.5:10.5}px">${esc(p.e)}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setPaso(k){sel=k;const p=PS[k];$('crcd-paso').innerHTML=`<h5>${esc(p.h)}</h5><div>${esc(p.d)}</div>`+(p.l&&p.l.length?`<ul class="lst">${p.l.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`:'');drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPaso(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setPaso(+g.dataset.k);});
setPaso(0);
"""

def selector_js(opciones):
    """Segundo panel: barras con un selector de medida."""
    return r"""
const OP=""" + json.dumps(opciones, ensure_ascii=False) + r""";
$('crcd-asp').innerHTML=OP.map((o,k)=>`<button data-a="${k}" aria-pressed="${k===0}">${o.n}</button>`).join('');
const cmpEl=$('crcd-cmp');
function setAsp(k){R.querySelectorAll('#crcd-asp button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.a===k));const o=OP[k],mx=Math.max(...o.v.map(r=>r[1]),1);
  cmpEl.innerHTML=`<div style="font-size:12px;margin:6px 0 4px">${esc(o.d)}</div>`+o.v.map(([t,v])=>`<div style="display:grid;grid-template-columns:minmax(0,46%) 1fr 52px;gap:6px;align-items:center;font-size:11.5px;margin:2px 0"><span>${esc(t)}</span><span style="background:var(--panel);border-radius:3px;height:11px"><span style="display:block;height:11px;border-radius:3px;width:${100*v/mx}%;background:${o.c}"></span></span><b style="text-align:right;white-space:nowrap">${v}${o.u||''}</b></div>`).join('');}
R.querySelectorAll('#crcd-asp button').forEach(b=>b.addEventListener('click',()=>setAsp(+b.dataset.a)));setAsp(0);
"""

def tiles_js(T):
    return 'const T=' + json.dumps(T, ensure_ascii=False) + ';\n'

MAIN_HTML = """<div class="tl" data-i="m"><div class="lb">{a}</div><div class="tx">{b}</div>
    <div class="fg mainfg" id="crcd-flow"><svg></svg></div><div class="pn" id="crcd-paso"></div></div>
  <div class="tl" data-i="f"><div class="lb">{c}</div><div class="tx">Toca una medida.</div>
    <div class="sg" role="group" aria-label="Medida" id="crcd-asp"></div><div class="pn" id="crcd-cmp"></div></div>"""

PIE = 'Fuente: Bases del PND 2026-2030, versión del 13 de noviembre de 2026. Páginas del PDF; conteos automáticos (ver la nota de método). Las barras miden la extensión en el documento, no la importancia ni el presupuesto.'

def construir(nombre, S):
    kn_rv.construir(C, S, SALIDA / nombre)

# 1. Resumen general: una caja por eje
ejes = [n for n in NODOS if n['nivel'] == 'eje']
T, items = [], []
for e in ejes:
    i = e['id']; temas = hijos(i, 'tema'); est = [n for n in descendientes(i) if n['nivel'] == 'estrategia']
    ini, fin = paginas_eje(i)
    T.append({'l': f"{i} · {EJES[i][0]}", 'b': f"{len(est)} estrategias", 't': EJES[i][1],
              'n': f"{len(temas)} temas · páginas {ini}-{fin}.", 's': 'doc', 'a': f"eje-{i}",
              'bars': [[corto(f"{t['id']} {t['titulo']}", 34), len(hijos(t['id'], 'estrategia')), f"{t['id']} {t['titulo']}"] for t in temas],
              'u': 'Barras: número de estrategias de cada tema', 'sf': '',
              'col': '#d8572a' if i == '7' else '#0279b0'})
nt = sum(1 for n in NODOS if n['nivel'] == 'tema'); ne = sum(1 for n in NODOS if n['nivel'] == 'estrategia'); ni = sum(len(n['iniciativas']) for n in NODOS)
niveles = [
 {'c': '8', 'e': 'Cap. de visión', 'h': 'Capítulos de visión (8)', 'd': 'Textos de visión, sin numeración, en las páginas 9 a 98: 1 general, «La Patria Milagro», y 1 por cada uno de los 7 ejes.', 'l': []},
 {'c': '7', 'e': 'Ejes', 'h': 'Ejes estratégicos (7)', 'd': 'El documento dice que «la Patria Milagro articula siete ejes». Cada eje es una gran apuesta de política con su visión y su meta a 2030; no es un programa.', 'l': ['Ejemplo: 5. Milagro económico']},
 {'c': str(nt), 'e': 'Temas', 'h': f'Temas ({nt})', 'd': 'Cada tema plantea un problema con diagnóstico y cifras y declara un objetivo («el objetivo de este tema es…»). Equivale al nivel de objetivo.', 'l': ['Ejemplo: 5.1 Recuperación y fortalecimiento de la inversión privada']},
 {'c': str(ne), 'e': 'Estrategias', 'h': f'Estrategias ({ne})', 'd': 'Líneas de acción que agrupan las iniciativas de un tema. No tienen metas ni presupuesto propios en el documento.', 'l': ['Ejemplo: 5.1.1 Reglas de juego, seguridad jurídica y estabilidad regulatoria']},
 {'c': f'~{ni}', 'e': 'Iniciativas', 'h': f'Iniciativas (unas {ni}, detección automática)', 'd': 'El nivel operativo: una entidad responsable «implementará» un programa, plan, sistema, proyecto o política con nombre propio.', 'l': ['Ejemplo: «Obras que avanzan» (5.1.1)', 'Ejemplo: «Sistema Nacional de Información para la Gestión del Riesgo de Desastres» (7.4.1)']},
]
opciones = [
 {'n': 'Estrategias', 'd': 'Número de estrategias de cada eje.', 'c': '#0279b0', 'u': '', 'v': [[f"{e['id']} {EJES[e['id']][0]}", sum(1 for n in descendientes(e['id']) if n['nivel'] == 'estrategia')] for e in ejes]},
 {'n': 'Páginas', 'd': 'Número de páginas de cada eje en el PDF, incluida su bibliografía.', 'c': '#0a2f5c', 'u': ' pp.', 'v': [[f"{e['id']} {EJES[e['id']][0]}", paginas_eje(e['id'])[1] - paginas_eje(e['id'])[0] + 1] for e in ejes]},
 {'n': 'Desastres', 'd': 'Número de menciones de términos de desastres (criterio estricto).', 'c': '#d8572a', 'u': '', 'v': [[f"{e['id']} {EJES[e['id']][0]}", sum(n['menciones_desastres'] for n in descendientes(e['id']))] for e in ejes]},
 {'n': 'CTeI', 'd': 'Número de menciones de ciencia, CTeI, I+D, Minciencias, investigación e innovación.', 'c': '#6b3fa0', 'u': '', 'v': [[f"{e['id']} {EJES[e['id']][0]}", sum(n['menciones_ctei'] for n in descendientes(e['id']))] for e in ejes]},
]
S = dict(tipo='REV', insignia='PND 2026-2030 · Resumen visual', titulo_articulo='Plan Nacional de Desarrollo 2026-2030', datos='{}',
         desplegable='Resumen visual del Plan Nacional de Desarrollo 2026-2030',
         h4='Siete ejes, 30 temas y 123 estrategias; los desastres se concentran en el eje 7',
         pie=PIE, css=CSS, main_html=MAIN_HTML.format(a='Cómo está organizado', b='Toca un nivel: de la visión a las iniciativas.', c='Los ejes comparados'),
         main_js=flujo_js(niveles, '') + selector_js(opciones), tiles_js=tiles_js(T), dr_js=BARS_JS,
         accion_html="""<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Cómo leer este artículo</div>
  <div class="cols"><div><h5>1 · Estructura</h5><ul><li><a href="#cómo-está-organizado-el-documento">Qué es cada nivel</a></li><li><a href="#los-siete-ejes">Los siete ejes, uno por uno</a></li></ul></div>
  <div><h5>2 · Dos temas transversales</h5><ul><li><a href="#desastres-en-el-pnd">Desastres en el PND</a></li><li><a href="#ciencia-y-tecnología-en-el-pnd">Ciencia y tecnología en el PND</a></li></ul></div>
  <div><h5>3 · Eje 7 a fondo</h5><ul><li><a href="#el-eje-7-frente-a-la-gestión-del-riesgo-y-la-ctei">Interacciones con PMGRD, POT, Sendai, sistemas de información y prospectiva</a></li></ul></div></div></div></div>""")
construir('_pnd-rv-general.html', S)

# 2. Un resumen por eje: una caja por tema
for e in ejes:
    i = e['id']; temas = hijos(i, 'tema')
    T, items = [], []
    for t in temas:
        est = hijos(t['id'], 'estrategia')
        T.append({'l': f"{t['id']} · {corto(t['titulo'], 60)}", 'b': f"{len(est)} estrategia{'s' if len(est) != 1 else ''}", 't': TEMAS[t['id']],
                  'n': f"Páginas {t['pagina']}-{max([x['pagina_fin'] for x in est] + [t['pagina_fin']])}.", 's': 'doc', 'a': f"tema-{t['id'].replace('.', '-')}",
                  'bars': [[corto(f"{x['id']} {x['titulo']}", 34), max(1, x['pagina_fin'] - x['pagina'] + 1), f"{x['id']} {x['titulo']}"] for x in est],
                  'u': 'Barras: páginas de cada estrategia en el PDF', 'sf': ' pp.',
                  'col': '#d8572a' if i == '7' else '#0279b0'})
        items.append({'c': t['id'], 'e': corto(t['titulo'], 22), 'h': f"{t['id']} {t['titulo']}", 'd': TEMAS[t['id']], 'l': [f"{x['id']} {x['titulo']}" for x in est]})
    opciones = [
     {'n': 'Estrategias', 'd': 'Número de estrategias de cada tema.', 'c': '#0279b0', 'u': '', 'v': [[f"{t['id']} {corto(t['titulo'], 28)}", len(hijos(t['id'], 'estrategia'))] for t in temas]},
     {'n': 'Desastres', 'd': 'Número de menciones de términos de desastres en el tema y sus estrategias (criterio estricto).', 'c': '#d8572a', 'u': '',
      'v': [[f"{t['id']} {corto(t['titulo'], 28)}", t['menciones_desastres'] + sum(x['menciones_desastres'] for x in hijos(t['id'], 'estrategia'))] for t in temas]},
     {'n': 'CTeI', 'd': 'Número de menciones de ciencia, CTeI, I+D, Minciencias, investigación e innovación.', 'c': '#6b3fa0', 'u': '',
      'v': [[f"{t['id']} {corto(t['titulo'], 28)}", t['menciones_ctei'] + sum(x['menciones_ctei'] for x in hijos(t['id'], 'estrategia'))] for t in temas]},
    ]
    ini, fin = paginas_eje(i)
    S = dict(tipo='REV', insignia=f'PND 2026-2030 · Eje {i}', titulo_articulo='Plan Nacional de Desarrollo 2026-2030', datos='{}',
             desplegable=f'Resumen visual del eje {i}: {EJES[i][0]}',
             h4=f'{EJES[i][0]}: {EJES[i][1][0].lower() + EJES[i][1][1:]}',
             pie=f'Eje {i}, páginas {ini}-{fin}. ' + PIE, css=CSS,
             main_html=MAIN_HTML.format(a='Los temas del eje', b='Toca un tema para ver su objetivo y sus estrategias.', c='Los temas comparados'),
             main_js=flujo_js(items, '') + selector_js(opciones), tiles_js=tiles_js(T), dr_js=BARS_JS, accion_html='')
    construir(f'_pnd-rv-eje-{i}.html', S)
