"""Resumen visual del artículo «Aprender ciencia de datos» (MR-Web, datascience/cienciadedatos.qmd, KN-MTH).

Uso: python construir_cienciadedatos.py <ruta a construir.py de CRC000> <salida.html>
La tabla del tutorial se lee de ../tutorial/resultados/eventos_por_anio.csv y la proporción de enlaces rotos del
informe ../enlaces_2026-11-30.tsv; los demás textos resumen el artículo.
"""
import csv, importlib.util, json, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

filas = list(csv.DictReader(open(AQUI.parent / 'tutorial/resultados/eventos_por_anio.csv', encoding='utf-8')))
EV = [[f['evento'].capitalize(), [int(f[a]) for a in ('2019', '2020', '2021', '2022')]] for f in filas[:3]]
informe = list(csv.reader(open(AQUI.parent / 'enlaces_2026-11-30.tsv', encoding='utf-8'), delimiter='\t'))[1:]
n, rotos = len(informe), sum(1 for e, *_ in informe if e == '404')
assert (n, rotos, round(100 * rotos / n)) == (404, 44, 11), (n, rotos)

S = dict(tipo='MTH', titulo_articulo='Aprender ciencia de datos', datos=json.dumps({'ev': EV}, ensure_ascii=False),
    h4='Aprende el ciclo de un análisis con un lenguaje y hazlo reproducible desde el primer script',
    pie='Ruta, tutorial (30/11/2026) y revisión de enlaces del artículo.')

S['main_html'] = """<div class="tl" data-i="m"><div class="lb">Los siete pasos</div><div class="tx">Pasa el cursor o toca un paso para ver qué entra y qué sale.</div>
    <div class="fg mainfg" id="crcd-flow"><svg></svg></div><div class="pn" id="crcd-paso"></div></div>
  <div class="tl" data-i="f"><div class="lb">R o Python</div><div class="tx">Toca un criterio.</div>
    <div class="sg" role="group" aria-label="Criterio" id="crcd-asp"></div><div class="pn" id="crcd-cmp"></div></div>"""

S['css'] = """#crcd #crcd-flow{height:118px}
#crcd .cmp{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}
#crcd .cmp div{border-radius:8px;padding:8px 10px;font-size:12.8px;line-height:1.35}
#crcd .cmp .ty{background:#e6f3f9;border:1px solid #0279b0}
#crcd .cmp .la{background:var(--panel);border:1px solid var(--line)}
#crcd .cmp b{display:block;font-size:11.5px;margin-bottom:3px}
body.quarto-dark #crcd .cmp .ty{background:#123a52}"""

S['main_js'] = r"""
const PS=[['Entorno','Tener dónde programar','Un computador o una cuenta en línea','Instalar R y RStudio, o Python y VS Code; o usar Colab','Un entorno que ejecuta código'],
 ['Lenguaje','Escribir código básico','El entorno','Variables, funciones, condicionales y bucles','Scripts pequeños que funcionan'],
 ['Datos','Llevar datos reales a forma ordenada','Un CSV o una API','Importar, limpiar, filtrar, agrupar, unir','Una tabla ordenada'],
 ['Gráficas','Ver los datos','La tabla ordenada','ggplot2 o matplotlib según la pregunta','Figuras que muestran patrones y errores'],
 ['Modelos','Responder preguntas con datos','Datos y una pregunta','Descriptiva, pruebas, regresión, modelos mixtos','Resultados con su incertidumbre'],
 ['Git','Hacerlo repetible','Todo lo anterior','Carpetas, datos crudos intactos, Quarto, Git y GitHub','Un repositorio que otro puede ejecutar'],
 ['Especializar','Profundizar en lo que tu trabajo pide','Un proyecto real','Espacial, series de tiempo, bayesiana, cienciometría','Un análisis completo de tu tema']];
const flEl=$('crcd-flow');let sel=0;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=PS.length,dx=(W-40)/(n-1),y=H*.42,X=k=>20+k*dx;
  let s=`<line x1="${X(0)}" x2="${X(n-1)}" y1="${y}" y2="${y}" class="ed"/><circle class="dt" r="4" fill="#d8572a"><animateMotion dur="7s" repeatCount="indefinite" path="M${X(0)} ${y}L${X(n-1)} ${y}"/></circle>`;
  PS.forEach((p,k)=>{const on=k===sel,c=k===5?'#6b3fa0':'#0279b0';s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${X(k)}" cy="${y}" r="${on?16:13}" fill="${on?c:css('--bg')}" stroke="${c}" stroke-width="2"/><text x="${X(k)}" y="${y+4.5}" text-anchor="middle" style="font-weight:800;font-size:13px;fill:${on?'#fff':c}">${k+1}</text><text x="${X(k)}" y="${y+(dx<70&&k%2?50:34)}" text-anchor="${k===0?'start':k===n-1?'end':'middle'}" style="font-size:${dx<70?9.5:10.5}px">${p[0]}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setPaso(k){sel=k;const p=PS[k];$('crcd-paso').innerHTML=`<h5>${k+1}. ${p[1]}</h5><div class="io"><b>Entra</b><span>${esc(p[2])}</span><b>Se hace</b><span>${esc(p[3])}</span><b>Sale</b><span>${esc(p[4])}</span></div>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPaso(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setPaso(+g.dataset.k);});
setPaso(0);
const AS=[['Origen','Estadística','Lenguaje general'],['Ciclo completo','tidyverse (dplyr, tidyr, ggplot2)','pandas, matplotlib, seaborn'],
 ['Modelos','Muy amplio: CRAN, mixtos, bayesianos','Amplio: statsmodels, scikit-learn'],['Aprendizaje automático','tidymodels','Muy amplio: scikit-learn, PyTorch'],
 ['Espacial','sf, terra','geopandas, rasterio, xarray'],['Entorno','RStudio (Posit)','VS Code, Jupyter, Colab']];
$('crcd-asp').innerHTML=AS.map((a,k)=>`<button data-a="${k}" aria-pressed="${k===1}">${a[0]}</button>`).join('');
function setAsp(k){R.querySelectorAll('#crcd-asp button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.a===k));$('crcd-cmp').innerHTML=`<div class="cmp"><div class="ty"><b>R</b>${AS[k][1]}</div><div class="la"><b>Python</b>${AS[k][2]}</div></div>`;}
R.querySelectorAll('#crcd-asp button').forEach(b=>b.addEventListener('click',()=>setAsp(+b.dataset.a)));setAsp(1);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · El ciclo',b:'6 etapas',t:'importar, ordenar, transformar, visualizar, modelar y comunicar.',n:'Wickham et al. (2023).',s:'doc',a:'fundamentos-conceptuales'},
 {l:'2 · La ruta',b:'7 pasos',t:'del entorno de trabajo a la especialización; Git desde el primer script.',n:'Propuesta del artículo.',s:'pro',a:'el-método-paso-a-paso'},
 {l:'3 · Primer proyecto',b:'25 857 emergencias',t:'datos abiertos de la UNGRD 2019-2022, en Python y en R, con el mismo resultado.',n:'datos.gov.co, wwkg-r6te.',s:'doc',a:'tutorial-aplicado'},
 {l:'4 · R o Python',b:'uno basta',t:'elige uno, domina el ciclo y después aprende el otro.',n:'El tutorial se escribe casi igual en los dos.',s:'pro',a:'variantes-y-alternativas'},
 {l:'5 · Los recursos caducan',b:'11 %',t:'de 404 enlaces de la biblioteca, 44 ya no existían en su dirección.',n:'Revisión del 30/11/2026.',s:'doc',a:'limitaciones-y-errores-frecuentes'},
 {l:'6 · Aplicaciones',b:'10 artículos',t:'del sitio muestran los pasos de la ruta en gestión del riesgo, clima y CTeI.',n:'RAG, ARCO, GitHub, Quarto, minicurso de R…',s:'doc',a:'aplicaciones'}];
"""

S['dr_js'] = r"""
const box=(x,y,w,h,t,c,tt,o=1,fs=12)=>`<g data-t="${esc(tt||t)}" opacity="${o}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="7" fill="${c}"/><text x="${x+w/2}" y="${y+h/2+4.5}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:${fs}px">${t}</text></g>`;
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,E=['Importar','Ordenar','Transformar','Visualizar','Modelar','Comunicar'],w=(W-10)/3,h=(H-8)/2;
   return E.map((t,k)=>box((k%3)*(w+5),Math.floor(k/3)*(h+8),w,h,`${k+1} ${t}`,k<4?'#0279b0':'#0a2f5c',t,ease(p*2-k*.15),11)).join('');},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,w=(W-6*4)/7;
   return PS.map((s,k)=>{const c=k===5?'#6b3fa0':'#0279b0',x=k*(w+4);return `<g opacity="${ease(p*2-k*.15)}" data-t="${k+1}. ${esc(s[1])}"><rect x="${x}" y="${H/2-22}" width="${w}" height="44" rx="6" fill="${c}"/><text x="${x+w/2}" y="${H/2+5}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:14px">${k+1}</text></g>`;}).join('');},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,mx=4200,X=i=>30+i*(W-40)/3,Y=v=>H-16-(H-58)*v/mx,cols=['#d8572a','#9e1f1a','#0279b0'],q=ease(p);let s='';
   ['2019','2020','2021','2022'].forEach((a,i)=>s+=`<text x="${X(i)}" y="${H-2}" text-anchor="middle" style="font-size:10px">${a}</text>`);
   D.ev.forEach(([t,v],k)=>{const pts=v.map((y,i)=>`${X(i)},${Y(y*q)}`).join(' ');s+=`<g data-t="${esc(t)}: ${v.join(', ')}"><polyline points="${pts}" fill="none" stroke="${cols[k]}" stroke-width="2.5"/>${v.map((y,i)=>`<circle cx="${X(i)}" cy="${Y(y*q)}" r="3" fill="${cols[k]}"/>`).join('')}<rect x="30" y="${2+k*13}" width="9" height="9" rx="2" fill="${cols[k]}"/><text x="43" y="${10+k*13}" style="font-size:9.5px;fill:${cols[k]};font-weight:700">${t}</text></g>`;});
   return s;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,w=(W-10)/2,q=k=>ease(p*1.8-k*.3);
   return box(0,4,w,H/2-8,'R','#0279b0','Estadística y gráficas',q(0),16)+box(w+10,4,w,H/2-8,'Python','#0a2f5c','Aprendizaje automático e integración',q(1),16)+`<text x="${W/2}" y="${H*.78}" text-anchor="middle" style="font-size:11.5px;font-weight:700" opacity="${q(2)}">Domina el ciclo con uno; el otro llega rápido</text>`;},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,v=44/404,q=ease(p);
   return `<rect x="0" y="${H/2-12}" width="${W}" height="24" rx="5" fill="${css('--panel')}"/><rect x="0" y="${H/2-12}" width="${W*v*q}" height="24" rx="5" fill="#9e1f1a" data-t="44 de 404 enlaces dieron error 404"/><text x="${W*v+6}" y="${H/2+5}" style="font-size:11.5px;font-weight:800">44 de 404 enlaces · 11 %</text><text x="0" y="${H/2+34}" style="font-size:10.5px">Además, 21 no respondieron; tras dos revisiones, 17 siguen por actualizar</text>`;},
 p=>{const f=figs[5],W=f.clientWidth,A=['RAG','ARCO','Bases de datos','Gráficas','D3','GitHub','Quarto','MyST','HTML','Minicurso R'],cw=(W-8)/2,rh=20;
   return A.map((t,k)=>`<g opacity="${ease(p*2-k*.08)}" data-t="${t}"><rect x="${(k%2)*(cw+8)}" y="${Math.floor(k/2)*(rh+3)}" width="${cw}" height="${rh}" rx="4" fill="${css('--panel')}"/><text x="${(k%2)*(cw+8)+8}" y="${Math.floor(k/2)*(rh+3)+14}" style="font-size:11px">${t}</text></g>`).join('');}];
"""

CMD = """python python/analisis.py
# o en R:
Rscript R/analisis.R
git init && git add . && git commit -m "Primer análisis reproducible\""""

S['accion_html'] = f"""<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Pruébalo</div>
  <div class="cols"><div><h5>Lo que necesitas</h5><ul><li>Python con pandas y matplotlib, o R con el tidyverse.</li><li>Git.</li><li>Sin instalar: Google Colab o Posit Cloud.</li></ul></div>
  <div style="grid-column:span 2"><h5>El primer proyecto</h5><pre id="crcd-tpl">{CMD}</pre><button class="ctl btn" id="crcd-copy">Copiar comandos</button> <a class="ir" href="#tutorial-aplicado">Ver el tutorial →</a></div></div></div></div>"""
S['accion_js'] = r"""
const cb=$('crcd-copy');cb.addEventListener('click',()=>{const t=$('crcd-tpl').textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{cb.textContent='Copiados';setTimeout(()=>cb.textContent='Copiar comandos',1800);}).catch(()=>{cb.textContent='Selecciona y copia';});});
"""
S['css'] += "#rv .ac .cols>div[style]{min-width:0}@media(max-width:620px){#rv .ac .cols>div[style]{grid-column:auto!important}}"

kn_rv.construir(C, S, sys.argv[2])
