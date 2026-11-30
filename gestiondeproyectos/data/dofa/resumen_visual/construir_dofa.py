"""Resumen visual del artículo «DOFA» (MR-Web, gestiondeproyectos/dofa.qmd, KN-MTH).

Uso: python construir_dofa.py <ruta a construir.py de CRC000> <salida.html>
Los textos resumen el artículo; si el artículo cambia, actualízalos aquí. No hay datos externos.
"""
import importlib.util, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]          # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

S = dict(tipo='MTH', titulo_articulo='DOFA', datos='{}',
    h4='La DOFA solo sirve si cada factor tiene evidencia y sus cuadrantes se cruzan',
    pie='Pasos e ideas centrales del artículo. Pasa el cursor por los gráficos o toca un paso.')

S['kp_js'] = "const KP=[[7,'pasos, del alcance al plan de acción'],[4,'cruces para formular estrategias: FO, DO, FA y DA'],[5,'factores por cuadrante, como máximo, tras priorizar'],[4,'horas de taller, como máximo']];"

S['main_html'] = """<div class="tl" data-i="m"><div class="lb">El método en siete pasos</div><div class="tx">Pasa el cursor o toca un paso para ver qué entra y qué sale.</div>
    <div class="fg mainfg" id="crcd-flow"><svg></svg></div><div class="pn" id="crcd-paso"></div></div>
  <div class="tl" data-i="f"><div class="lb">El cruce TOWS (Weihrich, 1982)</div><div class="tx">Toca un cruce: la pregunta que responde y su estrategia en el ejemplo del artículo.</div>
    <div class="fg mainfg" id="crcd-tows"><svg></svg></div><div class="pn" id="crcd-cruce"></div></div>"""

S['main_js'] = r"""
const QC={F:'#1baf7a',O:'#2a78d6',D:'#eda100',A:'#e34948'};
const PS=[['Alcance','Definir objetivo y alcance','La decisión que se quiere apoyar','Escribir la pregunta estratégica; fijar unidad de análisis, horizonte y límites','Pregunta y alcance por escrito'],
 ['Interno','Diagnóstico interno','Indicadores, auditorías, entrevistas con el equipo','Identificar capacidades y carencias','Fortalezas y debilidades con su evidencia'],
 ['Externo','Diagnóstico externo','PESTEL, cinco fuerzas de Porter, benchmarking','Identificar condiciones del entorno','Oportunidades y amenazas con su evidencia'],
 ['Contraste','Contraste colectivo','Listas de los pasos 2 y 3; personas que conocen la operación','Taller para completar, depurar y contrastar','Lista consolidada'],
 ['Priorizar','Priorizar y validar','Lista consolidada','Quitar duplicados, redactar cada factor de forma específica, ponderar','3 a 5 factores por cuadrante'],
 ['Cruce','Cruzar las dimensiones (TOWS)','Matriz priorizada','Combinar FO, DO, FA y DA','Estrategias'],
 ['Plan','Plan y seguimiento','Estrategias','Asignar objetivos, indicadores, responsables y fecha de revisión','Plan de acción']];
const flEl=$('crcd-flow');let sel=0;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=PS.length,dx=(W-40)/(n-1),y=H*.42,X=k=>20+k*dx;
  let s=`<line x1="${X(0)}" x2="${X(n-1)}" y1="${y}" y2="${y}" class="ed"/><circle class="dt" r="4" fill="#d8572a"><animateMotion dur="7s" repeatCount="indefinite" path="M${X(0)} ${y}L${X(n-1)} ${y}"/></circle>`;
  const br=(a,b,t,c)=>`<path d="M${X(a)-12} ${y-30}L${X(a)-12} ${y-36}L${X(b)+12} ${y-36}L${X(b)+12} ${y-30}" fill="none" stroke="${c}" stroke-width="1.5"/><text x="${(X(a)+X(b))/2}" y="${y-41}" text-anchor="middle" style="font-size:10.5px;font-weight:700;fill:${c}">${t}</text>`;
  s+=br(0,4,'Diagnóstico','#0279b0')+br(5,5,'Estrategia','#d8572a')+br(6,6,'Plan','#14213d');
  PS.forEach((p,k)=>{const on=k===sel;s+=`<g class="nd2" data-k="${k}" style="cursor:pointer"><circle cx="${X(k)}" cy="${y}" r="${on?16:13}" fill="${on?'#0279b0':css('--bg')}" stroke="#0279b0" stroke-width="2"/><text x="${X(k)}" y="${y+4.5}" text-anchor="middle" style="font-weight:800;font-size:13px;fill:${on?'#fff':'#0279b0'}">${k+1}</text><text x="${X(k)}" y="${y+34}" text-anchor="middle" style="font-size:${dx<48?9.5:10.5}px">${p[0]}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setPaso(k){sel=k;const p=PS[k];$('crcd-paso').innerHTML=`<h5>${k+1}. ${p[1]}</h5><div class="io"><b>Entra</b><span>${p[2]}</span><b>Se hace</b><span>${p[3]}</span><b>Sale</b><span>${p[4]}</span></div>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPaso(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setPaso(+g.dataset.k);});
setPaso(0);

const CR={FO:['Ofensiva','¿Cómo uso lo que tengo para crecer?','Postular un sistema construido sobre la red de pluviómetros existente, con la alcaldía como aliada.'],
 DO:['Reorientación','¿Cómo supero mis carencias con lo que ofrece el entorno?','Incorporar como socio a un grupo de ingeniería de sistemas que aporte la programación en tiempo real.'],
 FA:['Defensiva','¿Cómo uso lo que tengo para protegerme?','Destacar los tres años de datos y el trabajo comunitario previo, que otros proponentes no tienen.'],
 DA:['Supervivencia','¿Cómo evito que mis carencias y el entorno se combinen en mi contra?','Pedir a la oficina de proyectos de la universidad que gestione los trámites desde la primera semana.']};
const twEl=$('crcd-tows');let cz='FO';
function drawTows(p){const W=twEl.clientWidth;if(!W)return;const H=twEl.clientHeight,l=86,t=24,cw=(W-l)/2,ch=(H-t)/2,q=ease(p);
  let s=`<text x="${l+cw/2}" y="15" text-anchor="middle" style="font-weight:800;fill:${QC.O}">Oportunidades</text><text x="${l+cw*1.5}" y="15" text-anchor="middle" style="font-weight:800;fill:${QC.A}">Amenazas</text>`;
  s+=`<text x="${l-8}" y="${t+ch/2+4}" text-anchor="end" style="font-weight:800;fill:${QC.F}">Fortalezas</text><text x="${l-8}" y="${t+ch*1.5+4}" text-anchor="end" style="font-weight:800;fill:${QC.D}">Debilidades</text>`;
  [['FO',0,0],['FA',1,0],['DO',0,1],['DA',1,1]].forEach(([k,i,j],n)=>{const on=k===cz,x=l+i*cw,y=t+j*ch,o=ease(p*1.8-n*.2);
    s+=`<g data-c="${k}" style="cursor:pointer" opacity="${o}"><rect x="${x+3}" y="${y+3}" width="${cw-6}" height="${ch-6}" rx="8" fill="${on?'#0279b0':css('--panel')}" stroke="${on?'#0279b0':css('--line')}"/><text x="${x+cw/2}" y="${y+ch/2-2}" text-anchor="middle" style="font-weight:800;font-size:16px;fill:${on?'#fff':css('--navy')}">${k}</text><text x="${x+cw/2}" y="${y+ch/2+15}" text-anchor="middle" style="font-size:11px;fill:${on?'#fff':css('--muted')}">${CR[k][0]}</text></g>`;});
  twEl.querySelector('svg').innerHTML=s;}
const playTows=anim(twEl,drawTows,1100);
function setCruce(k){cz=k;const c=CR[k];$('crcd-cruce').innerHTML=`<h5>${k} · estrategia ${c[0].toLowerCase()}</h5>${c[1]}<div class="io" style="margin-top:6px"><b>Ejemplo</b><span>${c[2]} <i style="color:var(--muted)">(ejemplo ilustrativo)</i></span></div>`;drawTows(1);}
twEl.addEventListener('click',e=>{const g=e.target.closest('g[data-c]');if(g)setCruce(g.dataset.c);});
setCruce('FO');
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Origen',b:'SOFT',t:'el enfoque de Robert F. Stewart en el SRI, que luego se llamó SWOT.',n:'Cada gerente calificaba con evidencia entre 8 y 10 asuntos (Puyt et al., 2023).',s:'doc',a:'fundamentos-conceptuales'},
 {l:'2 · Alcance',b:'1 pregunta',t:'estratégica por escrito antes de clasificar: fija unidad, horizonte y límites.',n:'Un mismo factor puede ser fortaleza o debilidad según el objetivo.',s:'pro',a:'el-método-paso-a-paso'},
 {l:'3 · Evidencia',b:'80 %',t:'del personal con más de cinco años de experiencia, no «el equipo es bueno».',n:'Pide la evidencia de cada factor cuando se propone.',s:'pro',a:'tutorial-aplicado'},
 {l:'4 · Cruce',b:'4',t:'estrategias: ofensiva, de reorientación, defensiva y de supervivencia.',n:'El cruce convierte el diagnóstico en planificación (Weihrich, 1982).',s:'doc',a:'el-método-paso-a-paso'},
 {l:'5 · Variantes',b:'6',t:'variantes y alternativas, de la SOFT original a los escenarios.',n:'A\'WOT pondera los factores con comparaciones por pares (Kurttila et al., 2000).',s:'doc',a:'variantes-y-alternativas'},
 {l:'6 · Críticas',b:'1997',t:'Hill y Westbrook propusieron «retirarla del mercado»: listas genéricas que nadie usaba.',n:'Seis límites del método y cómo evitarlos.',s:'doc',a:'limitaciones-y-errores-frecuentes'}];
"""

S['dr_js'] = r"""
const VAR=[['SOFT','Original y participativa: planeación de largo plazo de una organización completa'],['TOWS','Cruce de cuadrantes: siempre que la DOFA deba terminar en un plan'],['A\'WOT','DOFA + AHP: priorizar entre alternativas con actores que deben justificar'],['FODA con interrelaciones','Futures Toolkit: políticas públicas y prospectiva'],['PESTEL','Solo el entorno externo: insumo del paso 3, no reemplazo'],['Escenarios','Varios futuros: entorno muy incierto y horizonte largo']];
const LIM=['Listas que nadie usa','Es una foto, no una película','Clasificación ambigua','Sesgo de quien la construye','No pondera','No reemplaza el análisis'];
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,bw=Math.min(54,(W-30)/4),gx=(W-bw*4)/5,L1=[['S','Satisfactory: lo satisfactorio que hay que proteger'],['O','Opportunities: oportunidades que abrir'],['F','Faults: fallas que corregir'],['T','Threats: amenazas que frustrar']],L2=['S','W','O','T'],q=ease(p*1.6-.5);
   let s=ttl('Así se llamaba')+ttl('y así se llama',W,'end');
   L1.forEach((l,k)=>{const x=gx+k*(bw+gx);s+=`<g data-t="${l[1]}"><rect x="${x}" y="18" width="${bw}" height="36" rx="6" fill="#0279b0" opacity="${ease(p*2-k*.15)}"/><text x="${x+bw/2}" y="42" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:16px">${l[0]}</text></g>`;
     s+=`<g data-t="${['Strengths','Weaknesses','Opportunities','Threats'][k]}"><rect x="${x}" y="${H-40}" width="${bw}" height="36" rx="6" fill="${[QC.F,QC.D,QC.O,QC.A][k]}" opacity="${q}"/><text x="${x+bw/2}" y="${H-16}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:16px">${L2[k]}</text></g>`;});
   return s+`<text x="${W/2}" y="${H/2+8}" text-anchor="middle" class="ax" opacity="${q}">↓ se renombra</text>`;},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,R3=[['Decisión que se quiere apoyar',1],['Pregunta estratégica',.78],['Unidad · horizonte · límites',.56]],rh=(H-8)/3;let s='';
   R3.forEach(([t,w],k)=>{const q=ease(p*1.7-k*.25),ww=W*w*q;s+=`<rect x="${(W-ww)/2}" y="${k*(rh+4)}" width="${ww}" height="${rh-2}" rx="6" fill="#0279b0" fill-opacity="${.18+k*.25}"/>${q>.9?`<text x="${W/2}" y="${k*(rh+4)+rh/2+3}" text-anchor="middle" style="font-size:11.5px;font-weight:700">${t}</text>`:''}`;});
   return s;},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,q1=ease(p*1.8),q2=ease(p*1.8-.6),h=(H-12)/2;
   return `<g opacity="${q1}" data-t="Opinión: no se puede verificar"><rect x="0" y="0" width="${W}" height="${h}" rx="8" fill="#e34948" fill-opacity=".12" stroke="#e34948"/><text x="12" y="${h/2+5}" style="font-weight:800;font-size:16px;fill:#e34948">✗</text><text x="34" y="${h/2+4}" style="font-size:12px">«El equipo es bueno»</text></g>`+
     `<g opacity="${q2}" data-t="Factor específico y verificable"><rect x="0" y="${h+12}" width="${W}" height="${h}" rx="8" fill="#1baf7a" fill-opacity=".14" stroke="#1baf7a"/><text x="12" y="${h*1.5+17}" style="font-weight:800;font-size:16px;fill:#1baf7a">✓</text><foreignObject x="34" y="${h+16}" width="${W-40}" height="${h-6}"><div xmlns="http://www.w3.org/1999/xhtml" style="font-size:11.5px;line-height:1.25">«El 80 % del personal tiene más de cinco años de experiencia en el área»</div></foreignObject></g>`;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,c=Math.min((H-6)/2,(W-6)/4),x0=(W-c*2-6)/2,M=[['FO',QC.F,QC.O,'Ofensiva'],['FA',QC.F,QC.A,'Defensiva'],['DO',QC.D,QC.O,'Reorientación'],['DA',QC.D,QC.A,'Supervivencia']];let s='';
   M.forEach(([k,a,b,t],n)=>{const i=n%2,j=Math.floor(n/2),x=x0+i*(c+6),y=j*(c+6),q=ease(p*1.8-n*.22);s+=`<g data-t="${k}: estrategia ${t.toLowerCase()}" opacity="${q}"><rect x="${x}" y="${y}" width="${c}" height="${c}" rx="7" fill="${a}" fill-opacity=".85"/><path d="M${x+c} ${y}L${x+c} ${y+c}L${x} ${y+c}Z" fill="${b}" fill-opacity=".85"/><text x="${x+c/2}" y="${y+c/2+5}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:15px">${k}</text></g>`;});
   return s;},
 p=>{const f=figs[4],W=f.clientWidth;let s='',x=0,y=0;
   VAR.forEach(([t,d],k)=>{const w=Math.min(W,t.length*6.6+20);if(x+w>W){x=0;y+=27;}const q=ease(p*1.8-k*.12);s+=`<g data-t="${esc(d)}" opacity="${q}"><rect x="${x}" y="${y}" width="${w}" height="22" rx="11" fill="${k<2?'#0279b0':'#f39a4c'}" fill-opacity="${k<2?.9:.25}" stroke="${k<2?'#0279b0':'#f39a4c'}"/><text x="${x+w/2}" y="${y+15}" text-anchor="middle" style="font-size:11.5px;${k<2?'fill:#fff;font-weight:700':''}">${esc(t)}</text></g>`;x+=w+6;});
   return s+`<text x="0" y="${y+44}" class="ax" style="font-size:10.5px"><tspan style="fill:#0279b0">● parte del método</tspan>  <tspan style="fill:#f39a4c">● variante o alternativa</tspan></text>`;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,rh=(H-2)/LIM.length;let s='';
   LIM.forEach((t,k)=>{const q=ease(p*1.8-k*.13),y=k*rh;s+=`<g opacity="${q}" data-t="${t}"><rect x="0" y="${y+1}" width="${W*q}" height="${rh-3}" rx="4" fill="${k===0?'#d8572a':css('--panel')}"/><text x="8" y="${y+rh/2+4}" style="font-size:11.5px;${k===0?'fill:#fff;font-weight:700':''}">${k+1}. ${t}</text></g>`;});
   return s;}];
"""

PLANTILLA = """Pregunta estratégica: ...
Unidad de análisis: ...   Horizonte: ...   Fecha: ...   Próxima revisión: ...

| Cuadrante   | Factor (específico y verificable) | Evidencia o fuente | Peso (1-3) |
|-------------|-----------------------------------|--------------------|------------|
| Fortaleza   |                                   |                    |            |
| Debilidad   |                                   |                    |            |
| Oportunidad |                                   |                    |            |
| Amenaza     |                                   |                    |            |

| Cruce | Estrategia | Factores que usa | Responsable | Indicador | Fecha |
|-------|------------|------------------|-------------|-----------|-------|
| FO    |            |                  |             |           |       |
| DO    |            |                  |             |           |       |
| FA    |            |                  |             |           |       |
| DA    |            |                  |             |           |       |"""

S['accion_html'] = f"""<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Pruébalo</div>
  <div class="cols"><div><h5>Qué se necesita</h5><ul><li>La pregunta estratégica y la información de los pasos 2 y 3.</li><li>Un grupo de 5 a 12 personas que conozcan la operación.</li><li>Entre dos y cuatro horas de taller y una hoja de cálculo o un tablero colaborativo.</li></ul></div>
  <div style="grid-column:span 2"><h5>Plantilla del tutorial</h5><pre id="crcd-tpl">{PLANTILLA}</pre><button class="ctl btn" id="crcd-copy">Copiar plantilla</button> <a class="ir" href="#tutorial-aplicado">Ver el ejemplo resuelto →</a></div></div></div></div>"""

S['accion_js'] = r"""
const cb=$('crcd-copy');cb.addEventListener('click',()=>{const t=$('crcd-tpl').textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{cb.textContent='Copiada';setTimeout(()=>cb.textContent='Copiar plantilla',1800);}).catch(()=>{cb.textContent='Selecciona y copia';});});
"""

S['css'] = "#crcd #crcd-flow{height:118px}#rv .ac .cols>div[style]{min-width:0}@media(max-width:620px){#rv .ac .cols>div[style]{grid-column:auto!important}}"

kn_rv.construir(C, S, sys.argv[2])
