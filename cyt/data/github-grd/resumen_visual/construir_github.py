"""Resumen visual del artículo «Código abierto y riesgo de desastres» (MR-Web, cyt/github-innovacion-grd.qmd, KN-CS).

Las cifras se calculan con los mismos CSV y las mismas fórmulas que la celda `setup` del artículo,
así que coinciden con lo que el artículo muestra al renderizar.
Uso: python construir_github.py <ruta a construir.py de CRC000> <salida.html>
"""
import importlib.util, json, sys
from pathlib import Path
import pandas as pd

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]                                  # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

# --- Mismas fórmulas que la celda setup del artículo ---
DATA = AQUI.parent
R = pd.read_csv(DATA / 'vigilancia_repos_20261123.csv')
IG = pd.read_csv(DATA / 'innovation_graph_latam.csv')
COL = pd.read_csv(DATA / 'colaboracion_repos_20261125.csv')
gh = R[R['PLATAFORMA'].eq('GitHub')].copy()
for c in ['N_CONTRIBUYENTES', 'COMMITS_ULT_12M', 'FORKS', 'VERSIONES_PUBLICADAS', 'PUNTAJE_CRITICIDAD', 'ESTRELLAS']:
    gh[c] = pd.to_numeric(gh[c], errors='coerce')
gh['anio_creacion'] = pd.to_datetime(gh['FECHA-CREACION-REPO'], errors='coerce').dt.year
n_total, n_gh = len(R), len(gh)
n_co = int(R['VINCULO_COLOMBIA'].str.startswith('Autor').sum())
pct_indiv = 100 * (gh['N_CONTRIBUYENTES'] <= 1).mean()
pct_activos = 100 * gh['ESTADO'].eq('Activo (<12 meses)').mean()
mediana_crit = gh['PUNTAJE_CRITICIDAD'].median()
pct_2026 = 100 * (gh['anio_creacion'] == 2026).mean()
def parse_ubic(s):
    if not isinstance(s, str) or not s: return {}
    out = {}
    for x in s.split('; '):
        k, v = x.rsplit(' (', 1); out[k.strip()] = int(v.rstrip(')'))
    return out
COL['ubic'] = COL['ubicaciones'].map(parse_ubic)
es_depto = lambda k: not (k.startswith('Exterior') or k.startswith('Colombia'))
COL['deptos'] = COL['ubic'].map(lambda u: sorted(k for k in u if es_depto(k)))
n_multi = len(COL)
M = COL[COL['personas_ubicadas'] >= 2]
n_interdepto = int((M['deptos'].str.len() >= 2).sum())
n_ia = int(COL['commits_asistente_ia'].sum())

coma = lambda x, d: f'{x:.{d}f}'.replace('.', ',')
yr = gh['anio_creacion'].dropna().astype(int).value_counts().sort_index()
dd = R['DEPARTAMENTO'].fillna('')
dd = dd[(dd != '') & ~dd.str.startswith('Exterior') & ~dd.str.startswith('Sin especificar')].value_counts().head(8)
dev = IG[IG['metrica'].eq('developers') & IG['pais'].eq('Colombia')].sort_values(['anio', 'trimestre'])
crit = gh['PUNTAJE_CRITICIDAD'].dropna()
hist = pd.cut(crit, bins=[i / 20 for i in range(0, 11)], include_lowest=True).value_counts().sort_index()
D = dict(yr=[[int(k), int(v)] for k, v in yr.items()],
         dep=[[k.replace(', D.C.', ''), int(v)] for k, v in dd.items()],
         dev=[[f"{int(r.anio)}-T{int(r.trimestre)}", int(r.valor)] for r in dev.itertuples()],
         hist=[[f"{k / 20:.2f}–{(k + 1) / 20:.2f}".replace('.', ','), int(v)] for k, v in enumerate(hist.values)],
         med=round(float(mediana_crit), 3))
print(f'{n_total} repos · {n_gh} en GitHub · {pct_indiv:.0f} % individual · {pct_2026:.0f} % de 2026 · mediana {mediana_crit:.2f} · interdepto {n_interdepto} · IA {n_ia}/{n_multi}')

S = dict(tipo='CS', titulo_articulo='Código abierto y riesgo de desastres', datos=json.dumps(D, ensure_ascii=False, separators=(',', ':')),
    h4=f'El código colombiano sobre riesgo es de autor individual: {pct_indiv:.0f} % de los repositorios tiene un solo contribuyente',
    pie='Resultados e ideas centrales del caso. Cifras calculadas con los datos del artículo (corte de noviembre de 2026).')

S['kp_js'] = (f"const KP=[[{n_total},'repositorios sobre desastres y clima con vínculo con Colombia'],[{pct_2026:.0f},'% de ellos creados en 2026'],"
              f"[60,'puesto de Colombia en GitHub commits (GII 2026)'],[{n_interdepto},'repositorios con colaboración confirmada entre departamentos']];")

S['main_html'] = """<div class="tl" data-i="m"><div class="lb">¿Cuándo se creó este código?</div><div class="tx">Repositorios de GitHub por año de creación. Pasa el cursor por las barras.</div>
    <div class="fg mainfg" id="crcd-anios"><svg></svg></div></div>
  <div class="tl" data-i="f"><div class="lb">¿Dónde está la capacidad?</div><div class="tx">Repositorios por departamento del autor (los ocho primeros).</div>
    <div class="fg mainfg" id="crcd-flow"><svg></svg></div></div>"""

S['main_js'] = r"""
const anEl=$('crcd-anios');
anim(anEl,p=>{if(!anEl.clientWidth)return;const mx=Math.max(...D.yr.map(x=>x[1]));anEl.querySelector('svg').innerHTML=bars(anEl.querySelector('svg'),D.yr.map(([y,v])=>[(D.yr.length>12&&y%2&&y!==2026)?'':String(y).slice(2),v,y===2026?'#d8572a':'#62b6cb',`${y}: ${v} repositorios`,y===2026?String(v):'']),mx*1.08,p,{top:16})+ttl("Año (’26 = 2026)");},1400);
const flEl=$('crcd-flow');
function drawFlow(p=1){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=D.dep.length,lw=Math.min(120,W*.38),rh=(H-4)/n,mx=D.dep[0][1],q=ease(p);
  flEl.querySelector('svg').innerHTML=D.dep.map(([d,v],k)=>{const w=(W-lw-34)*v/mx*q,y=k*rh;return `<g data-t="${esc(d)}: ${v} repositorios"><rect x="0" y="${y}" width="${W}" height="${rh}" fill="transparent"/><text x="${lw-6}" y="${y+rh/2+4}" text-anchor="end" style="font-size:11px">${esc(d)}</text><rect x="${lw}" y="${y+3}" width="${w}" height="${rh-6}" rx="3" fill="${k<3?'#1b4965':'#5fa8d3'}"/><text x="${lw+w+4}" y="${y+rh/2+4}" style="font-size:11px;font-weight:700">${q>.95?v:''}</text></g>`;}).join('');}
anim(flEl,drawFlow,1300);
[anEl,flEl].forEach(el=>{const s=el.querySelector('svg');s.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-t]');g?showTip(e,g.dataset.t):hideTip();});s.addEventListener('mouseleave',hideTip);});
"""

S['tiles_js'] = ("const T=[\n"
 " {l:'1 · Contexto',b:'puesto 60',t:'de Colombia en GitHub commits del GII 2026; en el índice general, puesto 78 de 139.',n:'Desarrolladores en Colombia: de unos 281 000 en 2020 a 1,84 millones en 2026.',s:'doc',a:'el-caso-contexto-y-desarrollo'},\n"
 f" {{l:'2 · Lo que se hizo',b:'{n_total}',t:'repositorios inventariados desde cuatro fuentes y clasificados con la taxonomía HIPs 2025.',n:'{n_gh} están en GitHub; {n_co} tienen autor u organización en Colombia.',s:'doc',a:'el-caso-contexto-y-desarrollo'}},\n"
 " {l:'3 · Cómo se analizó',b:'6',t:'preguntas con las variables de los rankings; las estrellas y los dependientes no se usan.',n:'Estudio descriptivo sobre el universo del inventario, sin inferencia causal.',s:'pro',a:'diseño-de-la-investigación-aplicada'},\n"
 f" {{l:'4 · Resultados',b:'{pct_indiv:.0f} %',t:'de los repositorios tiene un solo contribuyente: es código de autor individual, no de comunidad.',n:'Mediana del Criticality Score: {coma(mediana_crit, 2)}; con actividad en los últimos 12 meses: {pct_activos:.0f} %.',s:'doc',a:'resultados'}},\n"
 " {l:'5 · Discusión',b:'3',t:'explicaciones posibles del auge de 2026, que el inventario no permite separar.',n:'Pueden actuar a la vez.',s:'inf',a:'discusión'},\n"
 " {l:'6 · Lecciones',b:'5',t:'lecciones para la política de CTeI en gestión del riesgo, derivadas de los resultados.',n:'Se transfiere el método, no las cifras.',s:'pro',a:'lecciones-y-transferibilidad'}];\n")

S['dr_js'] = r"""
const VARS=[['Ubicación → departamento',1],['Lenguaje',1],['Contribuyentes',1],['Commits en 12 meses',1],['Versiones',1],['Criticality Score',1],['Colaboración entre lugares',2],['GII e Innovation Graph',3],['Estrellas',0],['Dependientes',0]];
const VC=['#9aa3b5','#1f6f43','#f39a4c','#0279b0'],VT=['No se usa','Sí se usa','Sí, exploratorio','Solo como contexto'];
const EXP=[['Programación asistida por IA','doc','Hay commits de asistentes de IA en parte de los repositorios colaborativos'],['Respuesta al terremoto de agosto','rep','Aparecieron decenas de visores, aplicaciones y tableros ciudadanos'],['Efecto de detección','inf','Es más fácil encontrar repositorios recientes y activos que antiguos o abandonados']];
const LEC=['Medir el software como producto de conocimiento','Pasar del código individual a las comunidades','Apoyar clústeres regionales y conectarlos','Exigir código y datos en la investigación financiada','Archivar el código público'];
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,v=D.dev,n=v.length,top=16,bot=H-14,mx=2e6,X=k=>k/(n-1)*W,Y=x=>bot-x/mx*(bot-top),m=Math.max(2,Math.round(ease(p)*n));
   let d='';for(let k=0;k<m;k++)d+=(k?'L':'M')+X(k).toFixed(1)+' '+Y(v[k][1]).toFixed(1);
   let s=ttl('Desarrolladores en Colombia (millones)')+`<line x1="0" x2="${W}" y1="${bot}" y2="${bot}" stroke="${css('--line')}"/><path d="${d}" fill="none" stroke="#ae2012" stroke-width="2.5"/>`;
   v.forEach((x,k)=>{if(k<m)s+=`<g data-t="${x[0]}: ${fmt(x[1])} desarrolladores"><rect x="${X(k)-W/n/2}" y="${top}" width="${W/n}" height="${bot-top}" fill="transparent"/></g>`;});
   return s+`<text class="ax" x="0" y="${H-2}">2020</text><text class="ax" x="${W}" y="${H-2}" text-anchor="end">2026</text><text class="ax" x="${W}" y="${Y(1.84e6)-5}" text-anchor="end" opacity="${ease(p*1.5-.5)}">1,84</text>`;},
 p=>{const f=figs[1];return bars(f.querySelector('svg'),[['GitHub',""" + str(n_gh) + r""",'#1b4965','""" + str(n_gh) + r""" repositorios en GitHub','""" + str(n_gh) + r"""'],['Autor en Colombia',""" + str(n_co) + r""",'#5fa8d3','""" + str(n_co) + r""" con autor u organización en Colombia','""" + str(n_co) + r"""'],['Total',""" + str(n_total) + r""",'#ca6702','""" + str(n_total) + r""" registros en el inventario','""" + str(n_total) + r"""']],""" + str(n_total) + r"""*1.15,p,{top:16});},
 p=>{const f=figs[2],W=f.clientWidth;let s='',x=0,y=0;
   VARS.forEach(([t,c],k)=>{const w=Math.min(W,t.length*6.3+18);if(x+w>W){x=0;y+=24;}const q=ease(p*1.8-k*.09);s+=`<g data-t="${esc(t)}: ${VT[c].toLowerCase()}" opacity="${q}"><rect x="${x}" y="${y}" width="${w}" height="20" rx="10" fill="${VC[c]}" fill-opacity="${c===1?.9:.22}" stroke="${VC[c]}"/><text x="${x+w/2}" y="${y+14}" text-anchor="middle" style="font-size:11px;${c===1?'fill:#fff;font-weight:700':''}">${esc(t)}</text></g>`;x+=w+5;});
   return s;},
 p=>{const f=figs[3],h=D.hist,mx=Math.max(...h.map(x=>x[1]));const s=bars(f.querySelector('svg'),h.map(([b,v],k)=>[k%2?'':b.split('–')[0],v,'#ca6702',`Criticality Score ${b}: ${v} repositorios`,'']),mx*1.1,p,{top:16});
   const W=f.clientWidth,x=W*D.med/0.5;return s+ttl('Criticality Score (0 a 0,5)')+`<line x1="${x}" x2="${x}" y1="14" y2="${f.clientHeight-16}" stroke="#14213d" stroke-dasharray="3 3" opacity="${ease(p*1.5-.5)}"/>`;},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,rh=(H-8)/3;let s='';
   EXP.forEach(([t,e,d],k)=>{const q=ease(p*1.8-k*.25),y=k*(rh+4);s+=`<g data-t="${esc(d)}" opacity="${q}"><rect x="0" y="${y}" width="${W}" height="${rh}" rx="7" fill="${css('--panel')}" stroke="${ES[e][1]}"/><rect x="0" y="${y}" width="5" height="${rh}" rx="2" fill="${ES[e][1]}"/><text x="14" y="${y+rh/2+4}" style="font-size:12px;font-weight:700">${t}</text><text x="${W-8}" y="${y+rh/2+4}" text-anchor="end" style="font-size:10.5px;font-weight:700;fill:${ES[e][1]}">${ES[e][0]}</text></g>`;});
   return s;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,rh=(H-2)/LEC.length;let s='';
   LEC.forEach((t,k)=>{const q=ease(p*1.8-k*.14),y=k*rh;s+=`<g opacity="${q}" data-t="${t}"><circle cx="9" cy="${y+rh/2}" r="8" fill="#d8572a"/><text x="9" y="${y+rh/2+4}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:10.5px">${k+1}</text><text x="24" y="${y+rh/2+4}" style="font-size:11.5px">${t}</text></g>`;});
   return s;}];
"""

S['accion_html'] = """<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Qué se puede transferir</div>
  <div class="cols"><div><h5>Se transfiere</h5><ul><li>El procedimiento de inventario y ponderación: API de GitHub, OpenAlex, HIPs 2025 y Criticality Score.</li><li>El análisis de colaboración entre lugares, a escala subnacional.</li></ul></div>
  <div><h5>Condiciones</h5><ul><li>El código debe ser público.</li><li>Palabras clave en los idiomas del país.</li><li>Una lista de dominios institucionales propia.</li><li>Que la gente declare su ubicación.</li></ul></div>
  <div><h5>Límites</h5><ul><li>Un ecosistema en un momento particular: después de un terremoto y durante la expansión de la programación con IA.</li><li>Sus proporciones no se extrapolan sin repetir la medición.</li></ul> <a class="ir" href="#lecciones-y-transferibilidad">Ver lecciones →</a></div></div></div></div>"""

kn_rv.construir(C, S, sys.argv[2])
