"""Resumen visual del artículo «Prospectiva de CTeI» (MR-Web, cyt/prospectiva-ctei.qmd).

Reutiliza el CSS, los utilitarios, la función de barras, el reinicio al abrir el desplegable y el
recorrido del tablero de referencia de la serie CRC (vía construir.py de CRC000). No lleva la fila
«Reprodúcelo»: la última fila es el vacío para América Latina y Colombia.
Uso: python construir_prospectiva.py <ruta a construir.py de CRC000> <salida.html>
"""
import importlib.util, sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
DATA = (Path(__file__).parent / 'd_prospectiva.json').read_text(encoding='utf-8')
TOUR = C.TAIL[C.TAIL.index('/* Al abrir el desplegable'):]

CSS_EXTRA = """
#crcd .wr2{background:var(--panel);color:var(--muted);border-radius:8px;padding:6px 10px;font-size:12.5px}
#crcd .cx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:12px;align-items:start}
#crcd .cx .fg{height:170px;margin:0}
#crcd .df{font-size:13px;line-height:1.4;margin:4px 0 2px}
#crcd .df b{color:var(--navy)}
#crcd .ids{display:flex;flex-direction:column;gap:5px;margin-top:6px}
#crcd .ids div{font-size:12.5px;line-height:1.3;border-left:3px solid var(--blue);padding:2px 0 2px 8px}
#crcd .cy{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px;align-items:start}
#crcd .cy .fg{height:auto;aspect-ratio:1/1;max-height:250px;margin:0}
#crcd .cy .nd2{cursor:pointer}
#crcd .stg{font-size:13px;line-height:1.38}
#crcd .stg h5{font-size:14px;margin:0 0 4px;color:var(--navy);font-weight:800}
#crcd .chips{display:flex;flex-wrap:wrap;gap:5px;margin-top:6px}
#crcd .chips span{font-size:11.5px;line-height:1.25;border:1px solid var(--line);border-radius:999px;padding:2px 8px;background:var(--panel)}
#crcd .vac{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:16px;align-items:start;border-color:#e4a11b;background:linear-gradient(0deg,var(--bg),var(--bg)) padding-box}
#crcd .vac .big{font-size:15px;font-weight:800;color:var(--navy);line-height:1.3;margin:4px 0 6px}
#crcd .vac ol{margin:4px 0 0;padding-left:20px;font-size:12.8px;columns:2;column-gap:18px}
#crcd .vac li{margin:0 0 4px;break-inside:avoid}
@media(max-width:620px){#crcd .cx,#crcd .cy,#crcd .vac{grid-template-columns:minmax(0,1fr)}#crcd .vac ol{columns:1}}
/* Desplegable propio (el sitio es Quarto, no MyST): misma estructura de clases que usa el CSS común */
details.myst-dropdown:has(#crcd){border:1px solid #dde2ec;border-radius:10px;margin:0 0 1.6rem;background:#f4f6fa}
details.myst-dropdown:has(#crcd)>summary{list-style:none;cursor:pointer;padding:10px 14px;font-weight:600;display:flex;align-items:center;justify-content:space-between;gap:8px}
details.myst-dropdown:has(#crcd)>summary::-webkit-details-marker{display:none}
details.myst-dropdown:has(#crcd)>summary .myst-dropdown-header-icon{transition:transform .2s}
details.myst-dropdown[open]:has(#crcd)>summary .myst-dropdown-header-icon{transform:rotate(90deg)}
details.myst-dropdown:has(#crcd)>#crcd{margin:0;padding:0 12px 12px;background:#fff;border-radius:0 0 10px 10px}
"""

BODY = r"""
const KP=[[25,'artículos de referencia (OpenAlex, 2011–2026)'],[6,'etapas de un ejercicio de prospectiva'],[37,'ejercicios de prospectiva en GRD, 2012–2026'],[25,'organizaciones que financian ciencia y hacen prospectiva']];
""" + C.KP_JS + r"""
/* ---- Fila 1, izquierda: qué es y qué no es (cono de futuros) ---- */
const CO={
 pro:['Prospectiva','<b>Proceso sistemático y participativo para explorar los futuros posibles</b> de la ciencia y la tecnología y su relación con la sociedad, para decidir hoy.',['<b>No es predicción.</b> Explora futuros posibles; no pronostica uno.','<b>Es un proceso, no solo un análisis.</b> Agrega debate, visiones y estrategia al escaneo.','<b>Sirve para decidir.</b> Orienta prioridades, políticas e inversiones: gobernanza anticipatoria.']],
 pron:['Pronóstico','Estima el valor más probable de una variable a futuro con modelos.',['<b>Relación:</b> es un insumo; la prospectiva trabaja con varios futuros, no con uno.']],
 vig:['Vigilancia tecnológica','Monitorea de forma continua publicaciones, patentes y actores de un campo.',['<b>Relación:</b> alimenta la etapa de análisis de tendencias.']],
 hs:['Horizon scanning','Busca de forma sistemática señales tempranas de cambio y temas emergentes.',['<b>Relación:</b> es el primer paso de casi todo ejercicio de prospectiva (Cuhls, 2020).']],
 te:['Tecnología emergente','Radicalmente nueva, de crecimiento rápido, coherente en el tiempo, de impacto potencial alto e incierta (Rotolo et al., 2015).',['<b>Relación:</b> es uno de los objetos principales que la prospectiva busca identificar.']],
 hr:['Hoja de ruta','Ordena en el tiempo los pasos tecnológicos, de mercado y de política para llegar a una meta.',['<b>Relación:</b> traduce escenarios en acciones (Hussain et al., 2017).']]};
let cmode='pro';const coEl=$('crcd-cono'),coTx=$('crcd-cotx');
function drawCono(p){const W=coEl.clientWidth,H=coEl.clientHeight;if(!W)return;const x0=22,y0=H/2,x1=W-10,q=ease(p),xe=x0+(x1-x0)*q,F=[-.42,-.2,0,.2,.42],hi=cmode==='pro',ac='#0279b0',mu=css('--line');
  let s=`<path d="M${x0} ${y0}L${x1} ${y0-H*.46}L${x1} ${y0+H*.46}Z" fill="#0279b0" opacity="${hi?.1:.05}"/>`;
  F.forEach((f,k)=>{const yk=y0+f*H*.9,c=(x0+xe)/2,on=hi||(cmode==='hr'&&k===1);s+=`<path d="M${x0} ${y0}Q${c} ${y0+f*H*.25},${xe} ${y0+(yk-y0)*q}" fill="none" stroke="${on?ac:mu}" stroke-width="${on?2:1.4}"/>`;
    if(q>.95)s+=`<circle cx="${x1}" cy="${yk}" r="${on?4.5:3.5}" fill="${on?ac:mu}"/>`;});
  if(cmode==='pron')s+=`<path d="M${x0} ${y0}L${xe} ${y0}" stroke="#d8572a" stroke-width="3"/><text x="${x1}" y="${y0-8}" text-anchor="end" style="font-weight:700;fill:#d8572a">un valor</text>`;
  if(cmode==='hr'&&q>.95)s+=`<text x="${x1-6}" y="${y0-H*.18-10}" text-anchor="end" style="font-weight:700;fill:${ac}">futuro deseado</text>`+[.25,.5,.75].map(t=>`<rect x="${x0+(x1-x0)*t-4}" y="${y0-H*.05*t*4-4}" width="8" height="8" fill="#d8572a" transform="rotate(45 ${x0+(x1-x0)*t} ${y0-H*.05*t*4})"/>`).join('');
  if(cmode==='hs')[[.12,-.1],[.18,.08],[.24,-.03],[.3,.13],[.15,.02]].forEach(([a,b],k)=>s+=`<circle cx="${x0+(x1-x0)*a}" cy="${y0+b*H}" r="${3+k%2}" fill="#f39a4c" opacity="${q}"/>`),s+=`<text x="${x0+(x1-x0)*.33}" y="${y0+H*.33}" style="font-weight:700;fill:#d8572a">señales débiles</text>`;
  if(cmode==='vig')s+=`<rect x="${x0-8}" y="${y0-H*.4}" width="${(x1-x0)*.16}" height="${H*.8}" rx="6" fill="#f39a4c" opacity=".28"/><text x="${x0-4}" y="${y0+H*.47}" style="font-weight:700;fill:#d8572a">monitoreo continuo del presente</text>`;
  if(cmode==='te'){const tx=x0+(x1-x0)*.42,ty=y0-H*.22*q;s+=`<circle cx="${tx}" cy="${ty}" r="7" fill="#d8572a"/><text x="${tx+10}" y="${ty+4}" style="font-weight:700;fill:#d8572a">objeto de búsqueda</text>`;}
  s+=`<circle cx="${x0}" cy="${y0}" r="5" fill="#14213d"/><text x="${x0-4}" y="${y0+18}" style="font-weight:700">hoy</text><text x="${x1}" y="12" text-anchor="end" class="ax">futuros posibles</text>`;
  coEl.querySelector('svg').innerHTML=s;}
const playCono=anim(coEl,drawCono,1300);
function setCo(k){cmode=k;const c=CO[k];coTx.innerHTML=`<div class="df">${c[1]}</div><div class="ids">${c[2].map(t=>`<div>${t}</div>`).join('')}</div>`;R.querySelectorAll('#crcd-cobt button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===k));playCono();}
$('crcd-cobt').innerHTML=Object.entries(CO).map(([k,c])=>`<button data-c="${k}" aria-pressed="${k==='pro'}">${c[0]}</button>`).join('');
R.querySelectorAll('#crcd-cobt button').forEach(b=>b.addEventListener('click',()=>setCo(b.dataset.c)));setCo('pro');

/* ---- Fila 1, derecha: ciclo de seis etapas ---- */
const ST=[['Objetivo y alcance','Horizonte de 10, 20 o 30 años, sector y actores. Una pregunta bien formulada es la primera condición de un ejercicio útil.'],
 ['Análisis de tendencias','Bibliometría, patentes, financiación y vigilancia tecnológica; la minería de textos amplía la base de evidencia.'],
 ['Emergentes y señales débiles','Horizon scanning, clústeres tecnológicos y minería de datos; los cinco atributos de Rotolo et al. (2015) dicen qué es «emergente».'],
 ['Consulta a expertos y actores','Delphi, paneles y talleres. Importa a quién se consulta y controlar sus sesgos; la tendencia es abrirla a la ciudadanía.'],
 ['Escenarios','Narrativas y modelos, mejor combinados. La IA generativa acelera borradores, pero no reemplaza la deliberación.'],
 ['Priorización y hoja de ruta','Prioridades, programas y hojas de ruta con puntos de inflexión; el seguimiento reabre el ciclo.']];
const flEl=$('crcd-flow');let sel=0;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,cx=W/2,cy=H/2,r=Math.min(W,H)/2-26,P=k=>[cx+r*Math.cos(-Math.PI/2+k*Math.PI/3),cy+r*Math.sin(-Math.PI/2+k*Math.PI/3)];
  let s=`<circle id="crcd-ring" cx="${cx}" cy="${cy}" r="${r}" fill="none" class="ed"/><path id="crcd-rp" d="M${cx} ${cy-r}A${r} ${r} 0 1 1 ${cx-.01} ${cy-r}" fill="none" stroke="none"/><circle class="dt" r="4" fill="#d8572a"><animateMotion dur="9s" repeatCount="indefinite"><mpath href="#crcd-rp"/></animateMotion></circle>`;
  s+=`<text x="${cx}" y="${cy-2}" text-anchor="middle" style="font-weight:800;font-size:22px;fill:${css('--navy')}">6</text><text x="${cx}" y="${cy+14}" text-anchor="middle" class="ax">etapas</text>`;
  ST.forEach((t,k)=>{const[x,y]=P(k),on=k===sel;s+=`<g class="nd2" data-k="${k}"><circle cx="${x}" cy="${y}" r="${on?17:14}" fill="${on?'#0279b0':css('--bg')}" stroke="#0279b0" stroke-width="2"/><text x="${x}" y="${y+4.5}" text-anchor="middle" style="font-weight:800;font-size:13px;fill:${on?'#fff':'#0279b0'}">${k+1}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setSt(k){sel=k;const m=D.met.filter(x=>x[2].includes(k+1));$('crcd-stg').innerHTML=`<h5>${k+1}. ${ST[k][0]}</h5>${ST[k][1]}<div class="chips">${m.map(x=>`<span title="${esc(x[3])}">${esc(x[0])}</span>`).join('')}</div>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setSt(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setSt(+g.dataset.k);});
setSt(0);

/* ---- Tarjetas ---- */
const T=[
 {l:'1 · Para qué sirve',b:'6',t:'usos: prioridades de investigación, políticas de CTeI, impactos, inversión, escenarios y capacidades.',n:'Corea la hace por ley cada cinco años para su Plan Básico de CTeI; Japón, desde 1971.'},
 {l:'2 · Métodos',b:'8',t:'métodos, de la bibliometría a las hojas de ruta, que combinan evidencia y juicio de expertos.',n:'<span style="color:#0279b0">●</span> evidencia <span style="color:#f39a4c">●</span> exploratorio <span style="color:#d8572a">●</span> participativo <span style="color:#9e1f1a">●</span> ambos <span style="color:#14213d">●</span> normativo'},
 {l:'3 · Productos',b:'8',t:'tipos de productos; el intangible —capacidades, redes y visión compartida— perdura tras el ejercicio.',n:'La encuesta Delphi de Japón de 2019 evaluó 702 temas.'},
 {l:'4 · Evidencia',b:'25',t:'artículos de referencia (2011–2026), elegidos entre unos 1.600 resultados de OpenAlex.',n:'Ordenados por citas en OpenAlex el 27 de noviembre de 2026.'},
 {l:'5 · Prospectiva en GRD',b:'37',t:'ejercicios y productos sobre riesgo de desastres: el riesgo de mañana se construye con las decisiones de hoy.',n:'Organismos globales, Unión Europea y gobiernos nacionales, 2012–2026.'},
 {l:'6 · Quién la hace',b:'25',t:'organizaciones que financian ciencia y orientan esa financiación con prospectiva.',n:'4 en América Latina: CNPq-CGEE, FAPESP, SECIHTI e IAI.'}];
const gr=R.querySelector('.gr');
gr.insertAdjacentHTML('beforeend',T.map((c,k)=>`<div class="tl" data-i="${k}"><div class="lb">${c.l}</div><div class="row"><div class="bg">${c.b}</div><div class="tx">${c.t}</div></div><div class="fg"><svg></svg></div><div class="nt">${c.n}</div></div>`).join(''));
const PGRD=['Informes de evaluación del riesgo futuro','Encuestas de percepción de riesgos globales','Escenarios de desastre o de riesgo futuro','Agendas y prioridades de investigación','Hojas de ruta de ciencia y tecnología','Taxonomías y listas de amenazas','Bibliotecas de impulsores y señales débiles','Vulnerabilidad sistémica y efectos en cascada','Competencias y capacidades futuras','Cajas de herramientas, guías y juegos serios'];
gr.insertAdjacentHTML('beforeend',`<div class="tl vac" data-i="v"><div><div class="lb">Vacío para América Latina y Colombia</div><div class="big">No se encontró un ejercicio nacional de prospectiva de CTeI dedicado a la GRD en Colombia ni en otro país de América Latina.</div>
<div class="tx">Casi todos los ejercicios son de organismos globales, Europa, Estados Unidos, el Reino Unido y Australia. Los antecedentes más cercanos son el Plan Nacional de Gestión del Riesgo de Desastres 2015-2030 y estudios regionales como el de exposición sísmica en Costa Rica. <b>El vacío es una oportunidad para una estrategia de CTeI en GRD.</b></div></div>
<div><div class="lb">Lo que puede producir un ejercicio de prospectiva en GRD</div><ol>${PGRD.map(t=>`<li>${t}</li>`).join('')}</ol></div></div>`);
const tiles=[...gr.querySelectorAll('.tl[data-i]')].filter(t=>/\d/.test(t.dataset.i)),figs=tiles.map(t=>t.querySelector('.fg'));
""" + C.BARS + r"""
const OBJ=['Prioridades de investigación','Políticas públicas de CTeI','Anticipar impactos','Orientar la inversión','Escenarios de futuro','Capacidades y redes'];
const OBJT=['La prospectiva llevó los ODS a las prioridades de investigación de la UE (Kastrinos y Weber, 2020).','Agendas o programas nacionales con horizonte de 15 años, como 2020-2035.','Riesgos y oportunidades de nuevas tecnologías; las expectativas también moldean el futuro (van Lente, 2012).','Lombardía orientó la compra pública hacia soluciones innovadoras (Vecchiato y Roveda, 2014).','Escenarios cualitativos y modelos cuantitativos para decidir a distintas escalas (Wiebe et al., 2018).','Enseña a «usar el futuro» y deja redes entre actores (Rhisiart et al., 2015).'];
const TC={'Cuantitativo, basado en evidencia':'#0279b0','Cuantitativo':'#0279b0','Exploratorio':'#f39a4c','Participativo, basado en expertos':'#d8572a','Participativo':'#d8572a','Exploratorio y participativo':'#9e1f1a','Normativo':'#14213d'};
const PRO=[['Prioridades',0],['Escenarios',0],['Agendas',0],['Hojas de ruta',0],['Horizon scanning',0],['Recomendaciones e instrumentos',0],['Seguimiento',0],['Capacidades, redes y visión compartida',1]];
const REG=[['Europa',['Unión Europea','Reino Unido','Alemania','Francia','Países Bajos','Noruega','Finlandia','Suecia','Turquía']],['Asia',['Japón','China','Corea del Sur','India','Singapur','Tailandia']],['Norteamérica',['Estados Unidos','Canadá']],['América Latina',['Brasil','Brasil (São Paulo)','México','Américas (19 países, entre ellos Colombia)']],['Oceanía',['Australia']],['África',['Sudáfrica']]];
const AMB=g=>g.startsWith('Global')?['Global','#0279b0']:(g==='Unión Europea'?['Unión Europea','#f39a4c']:(g==='Asia-Pacífico'?['Regional','#8a93a6']:['Nacional','#d8572a']));
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,cw=(W-8)/3,rh=(H-6)/2;let s='';
   OBJ.forEach((o,k)=>{const i=k%3,j=Math.floor(k/3),q=ease(p*1.8-k*.12),x=i*(cw+4),y=j*(rh+6);
     s+=`<g data-t="${esc(OBJT[k])}" opacity="${q}"><rect x="${x}" y="${y}" width="${cw}" height="${rh-2}" rx="8" fill="${css('--panel')}" stroke="${css('--line')}"/><circle cx="${x+14}" cy="${y+16}" r="10" fill="#0279b0"/><text x="${x+14}" y="${y+20}" text-anchor="middle" style="fill:#fff;font-weight:800">${k+1}</text><foreignObject x="${x+28}" y="${y+4}" width="${cw-32}" height="${rh-8}"><div xmlns="http://www.w3.org/1999/xhtml" style="font-size:11.5px;line-height:1.25">${o}</div></foreignObject></g>`;});
   return s;},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,lw=Math.min(150,W*.45),top=14,rh=(H-top)/D.met.length,cw=(W-lw)/6;
   let s=[1,2,3,4,5,6].map(e=>`<text class="ax" x="${lw+(e-.5)*cw}" y="10" text-anchor="middle" style="font-size:10px">${e}</text>`).join('')+`<text class="ax" x="${lw-4}" y="10" text-anchor="end" style="font-size:10px">etapa →</text>`;
   D.met.forEach((m,k)=>{const y=top+(k+.5)*rh,q=ease(p*1.8-k*.08);s+=`<g data-t="${esc(m[0])} (${esc(m[1].toLowerCase())}), etapas ${m[2].join(', ')}: ${esc(m[3])}"><rect x="0" y="${y-rh/2}" width="${W}" height="${rh}" fill="transparent"/><text x="0" y="${y+3.5}" style="font-size:${rh<12?9:10}px">${esc(m[0].replace('Bibliometría y análisis de patentes','Bibliometría y patentes').replace('Minería de textos e inteligencia artificial','Minería de textos e IA'))}</text>`;
     m[2].forEach(e=>s+=`<circle cx="${lw+(e-.5)*cw}" cy="${y}" r="${Math.min(5,rh*.38)*q}" fill="${TC[m[1]]||'#8a93a6'}"/>`);s+='</g>';});
   return s;},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight;let s=`<text x="0" y="10" style="font-size:10.5px;font-weight:700"><tspan style="fill:#0279b0">● tangibles</tspan>  <tspan style="fill:#d8572a">● intangibles</tspan></text>`,x=0,y=18;
   PRO.forEach(([t,i],k)=>{const w=Math.min(W,t.length*6.1+18);if(x+w>W){x=0;y+=24;}const q=ease(p*1.8-k*.1);s+=`<g data-t="${t}${i?': capacidades de anticipación, redes entre actores y una visión compartida del futuro':''}" opacity="${q}"><rect x="${x}" y="${y}" width="${w}" height="20" rx="10" fill="${i?'#d8572a':'#0279b0'}" fill-opacity="${i?.9:.14}" stroke="${i?'#d8572a':'#0279b0'}"/><text x="${x+w/2}" y="${y+14}" text-anchor="middle" style="font-size:11px;${i?'fill:#fff;font-weight:700':''}">${t}</text></g>`;x+=w+5;});
   return s;},
 p=>{const A=D.art;return bars(figs[3].querySelector('svg'),A.map((a,k)=>[k===0?'1':'',a[2],k<2?'#d8572a':'#0279b0',`${a[0]} · ${a[1]}: ${a[2].toLocaleString('de-DE')} citas`]),1600,p,{top:18})+ttl('Citas por artículo')+`<text x="${figs[3].clientWidth}" y="10" text-anchor="end" style="font-size:10.5px;fill:#d8572a;font-weight:700">Delphi 1.507 · emergente 1.400</text>`;},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,y0=2012,y1=2027,bot=H-14,top=14,X=y=>(y-y0+.5)/(y1-y0+1)*W,cnt={},r=Math.min(5.2,(bot-top)/12);
   let s=`<text x="0" y="10" style="font-size:10.5px;font-weight:700">${['Global','Unión Europea','Nacional','Regional'].map(a=>`<tspan style="fill:${AMB(a==='Global'?'Global':a==='Unión Europea'?a:a==='Regional'?'Asia-Pacífico':'X')[1]}">● ${a}</tspan>`).join('  ')}</text><line x1="0" x2="${W}" y1="${bot}" y2="${bot}" stroke="${css('--line')}"/>`;
   D.grd.forEach((g,k)=>{const yr=g[0]||2027,n=cnt[yr]=(cnt[yr]||0)+1,[a,c]=AMB(g[2]),q=ease(p*1.8-k/D.grd.length*.8);
     s+=`<g data-t="${esc(g[1])} · ${esc(g[3])} (${esc(g[4])}). ${esc(g[5])}; horizonte ${esc(g[6])}"><circle cx="${X(yr)}" cy="${bot-(n-.5)*r*2.1}" r="${r*q}" fill="${c}"/></g>`;});
   return s+[2012,2016,2020,2024].map(y=>`<text class="ax" x="${X(y)}" y="${H-2}" text-anchor="middle" style="font-size:10px">${y}</text>`).join('')+`<text class="ax" x="${W}" y="${H-2}" text-anchor="end" style="font-size:10px">anual</text>`;},
 p=>{const it=REG.map(([r,ps])=>{const n=D.org.filter(o=>ps.includes(o[1]));return[r.replace('Norteamérica','Norteam.').replace('América Latina','Am. Latina'),n.length,r==='América Latina'?'#d8572a':'#0279b0',`${r}: ${n.map(o=>o[0].split(' (')[0]).join('; ')}`,n.length+''];});
   return bars(figs[5].querySelector('svg'),it,10,p,{top:14});}];
""" + C.PLAY + TOUR

def main(out):
    body = C.UTIL_JS + BODY
    html = f"""<details class="myst-dropdown"><summary><span class="myst-dropdown-header-title">Resumen visual interactivo del artículo</span><span class="myst-dropdown-header-icon" aria-hidden="true">›</span></summary>
<div id="crcd">
{C.CSS.replace('Dashboard CRC001: fragmento autocontenido para incrustar en el cuaderno MyST.', 'Resumen visual de «Prospectiva de CTeI» (MR-Web).')}{CSS_EXTRA}</style>
<div class="tip" role="status"></div>
<div class="hd">
  <span class="bd">Prospectiva de CTeI · Resumen visual</span>
  <h4>La prospectiva no predice el futuro: explora futuros posibles para decidir hoy en qué investigar</h4>
  <div class="kp"></div>
</div>
<div class="gr">
  <svg class="ov" aria-hidden="true"></svg>
  <div class="tl" data-i="m"><div class="lb">Qué es y qué no es</div><div class="sg" role="group" aria-label="Concepto" id="crcd-cobt"></div>
    <div class="cx"><div class="fg" id="crcd-cono"><svg></svg></div><div id="crcd-cotx"></div></div></div>
  <div class="tl" data-i="f"><div class="lb">Cómo se hace: un ciclo de seis etapas</div><div class="tx">Pasa el cursor o toca una etapa para ver sus métodos.</div>
    <div class="cy"><div class="fg" id="crcd-flow"><svg></svg></div><div class="stg" id="crcd-stg"></div></div></div>
</div>
<div class="ft"><span class="wr2">Ideas centrales del artículo. Pasa el cursor por los gráficos para ver los detalles.</span>
  <span><button class="ctl" id="crcd-tour" aria-pressed="true">Pausar recorrido</button></span></div>
<script>
(()=>{{
const R=[...document.querySelectorAll('[id=crcd]')].find(d=>!d.dataset.ok);if(!R)return;R.dataset.ok=1;const $=id=>R.querySelector('#'+id);
const D={DATA};
{C.HEAD}{body}
</script>
</div>
</details>
"""
    # Estructura KN (skill articulo-kn): nombres propios de Quarto, sin restos de MyST ni la palabra «fase»
    html = (html.replace('crcd', 'rv').replace('myst-dropdown', 'rv-dd').replace('html.dark', 'body.quarto-dark')
                .replace('conector entre fases y resaltado secuencial, como en los videos', 'conector entre cajas y resaltado secuencial'))
    Path(out).write_text(html, encoding='utf-8'); print(out, round(len(html.encode()) / 1024, 1), 'KB')

if __name__ == '__main__':
    main(sys.argv[2])
