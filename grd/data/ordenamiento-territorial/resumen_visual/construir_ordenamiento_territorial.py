"""Resumen visual del artículo «Ordenamiento territorial y gestión del riesgo de desastres»
(MR-Web, grd/reduccion/ordenamiento-territorial.qmd, KN-REV).
Sin fila de contadores (decisión del autor, 2026-11-30).

Uso: python construir_ordenamiento_territorial.py <ruta a construir.py de CRC000> <salida.html>
Los textos y cifras resumen el artículo; si el artículo cambia, actualízalos aquí. No hay datos externos.
"""
import importlib.util, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]          # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

S = dict(tipo='REV', titulo_articulo='Ordenamiento territorial y gestión del riesgo de desastres', datos='{}',
    h4='El riesgo ya es determinante de nivel 1; falta que los POT lo apliquen',
    pie='Ideas centrales del artículo. Estado: en revisión · fuentes verificadas el 30/11/2026. Pasa el cursor por los gráficos o toca un paso.')

# Sin fila de contadores (decisión del autor, 2026-11-30)

SECC = ['Introducción|introducción', 'Fundamentos conceptuales|fundamentos-conceptuales', 'Estado del conocimiento|estado-del-conocimiento',
        'Perspectivas en contraste|perspectivas-en-contraste', 'Análisis comparativo|análisis-comparativo', 'Síntesis crítica|síntesis-crítica',
        'Implicaciones y uso|implicaciones-y-uso', 'Recursos y ruta de aprendizaje|recursos-y-ruta-de-aprendizaje', 'Conclusiones|conclusiones', 'Referencias|referencias']
MAPA = ''.join(f'<li><a href="#{s.split("|")[1]}">{s.split("|")[0]}</a></li>' for s in SECC)

S['main_html'] = f"""<div class="tl" data-i="m"><div class="lb">Del estudio básico a la norma urbanística</div><div class="tx">Toca un paso para ver qué entra y qué sale.</div>
    <div class="fg mainfg" id="crcd-flow"><svg role="img" aria-label="Cinco pasos para incorporar el riesgo en el POT"></svg></div><div class="pn" id="crcd-paso"></div></div>
  <div class="tl" data-i="f"><div class="lb">Mapa del artículo</div><div class="tx">Las 10 secciones; toca una para ir a ella.</div>
    <ol class="mapa">{MAPA}</ol></div>"""

S['css'] = """#crcd #crcd-flow{height:118px}
#rv .mapa{margin:6px 0 0;padding-left:22px;font-size:13px;line-height:1.55;columns:2;column-gap:18px}
#rv .mapa li{break-inside:avoid}
#rv .ac .chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:4px}
#rv .ac .chips span{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:2px 9px;font-size:12px}
@media(max-width:620px){#rv .mapa{columns:1}}"""

S['main_js'] = r"""
const PS=[['Básicos','Estudios básicos','Suelo urbano, de expansión y rural; información del POMCA','Estudiar inundación, avenidas torrenciales y movimientos en masa a las escalas mínimas','Zonificación de amenaza (requisito para revisar el POT)'],
 ['Zonificación','Zonificación','Estudios básicos','Delimitar áreas de amenaza, con condición de amenaza y con condición de riesgo','Planos del componente general'],
 ['Decisiones','Decisiones del POT','Zonificación','Clasificar el suelo, definir el suelo de protección, normas y condicionamientos','Norma urbanística'],
 ['Detallados','Estudios detallados','Áreas priorizadas en el programa de ejecución','Categorizar el riesgo en alto, medio o bajo; evaluar si es mitigable','Riesgo alto mitigable o no mitigable'],
 ['Ejecución','Ejecución y seguimiento','Programa de ejecución y plan de desarrollo','Mitigación, reasentamiento, precisión cartográfica y seguimiento','Riesgo reducido y nuevas ocupaciones evitadas']];
const flEl=$('crcd-flow');let sel=0;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=PS.length,dx=(W-60)/(n-1),y=H*.42,X=k=>30+k*dx;
  let s=`<line x1="${X(0)}" x2="${X(n-1)}" y1="${y}" y2="${y}" class="ed"/><circle class="dt" r="4" fill="#d8572a"><animateMotion dur="6s" repeatCount="indefinite" path="M${X(0)} ${y}L${X(n-1)} ${y}"/></circle>`;
  PS.forEach((p,k)=>{const on=k===sel;s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${X(k)}" cy="${y}" r="${on?16:13}" fill="${on?'#0a2f5c':css('--bg')}" stroke="#0a2f5c" stroke-width="2"/><text x="${X(k)}" y="${y+4.5}" text-anchor="middle" style="font-weight:800;font-size:13px;fill:${on?'#fff':'#0a2f5c'}">${k+1}</text><text x="${X(k)}" y="${y+34}" text-anchor="middle" style="font-size:${dx<70?9:10.5}px">${p[0]}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setPaso(k){sel=k;const p=PS[k];$('crcd-paso').innerHTML=`<h5>${k+1}. ${p[1]}</h5><div class="io"><b>Entra</b><span>${esc(p[2])}</span><b>Se hace</b><span>${esc(p[3])}</span><b>Sale</b><span>${esc(p[4])}</span></div>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPaso(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setPaso(+g.dataset.k);});
setPaso(0);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Dos sentidos',b:'2 leyes',t:'político-administrativo (Ley 1454 de 2011) y físico-espacial (Ley 388 de 1997).',n:'El riesgo pesa sobre todo en el segundo, el del POT.',s:'doc',a:'fundamentos-conceptuales'},
 {l:'2 · Condicionante',b:'Nivel 1',t:'de prevalencia: el riesgo y el cambio climático encabezan las determinantes.',n:'Art. 39 de la Ley 1523 y art. 32 de la Ley 2294 de 2023.',s:'doc',a:'estado-del-conocimiento'},
 {l:'3 · Decreto 1807',b:'1:5.000',t:'escala mínima de los estudios básicos en suelo urbano y de expansión.',n:'Detallados a 1:2.000; rural básico a 1:25.000.',s:'doc',a:'estado-del-conocimiento'},
 {l:'4 · Lo que está en disputa',b:'4 posturas',t:'zonificar, evaluar el riesgo, descentralizar con apoyo y proteger derechos.',n:'No se discute la zonificación, sino si basta.',s:'inf',a:'perspectivas-en-contraste'},
 {l:'5 · Instrumentos',b:'5 planes',t:'POT, POMCA, PMGRD, PIGCCT y plan de desarrollo, con horizontes distintos.',n:'El POT decide el suelo; el plan de desarrollo, los recursos.',s:'doc',a:'análisis-comparativo'},
 {l:'6 · Cómo usarlo',b:'20 acciones',t:'de integración de la UNGRD: diagnóstico, formulación e implementación del POT.',n:'Resumidas en 7 orientaciones para revisar el POT.',s:'doc',a:'implicaciones-y-uso'}];
"""

S['dr_js'] = r"""
const chip=(x,y,w,h,t,c,tt,o=1,fs=11.5)=>`<g data-t="${esc(tt||t)}" opacity="${o}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="${c}"/><foreignObject x="${x+4}" y="${y+4}" width="${w-8}" height="${h-8}"><div xmlns="http://www.w3.org/1999/xhtml" style="color:#fff;font-weight:700;font-size:${fs}px;line-height:1.25;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">${t}</div></foreignObject></g>`;
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,w=(W-10)/2;
   return chip(0,0,w,H,'Político-administrativo<br><span style="font-weight:400">Ley 1454 de 2011 · competencias</span>','#8a93a6','Distribución de competencias y descentralización',ease(p*1.8))+chip(w+10,0,w,H,'Físico-espacial<br><span style="font-weight:400">Ley 388 de 1997 · uso del suelo</span>','#0a2f5c','Aquí incide más la gestión del riesgo',ease(p*1.8-.3));},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,L=['Ambiente, agua, riesgo, cambio climático','Producción de alimentos','Patrimonio cultural','Infraestructuras básicas','Hechos metropolitanos','Proyectos turísticos'],rh=(H-2)/6;
   return L.map((t,k)=>{const q=ease(p*1.8-k*.12),w=W*(1-k*.1)*q;return `<g data-t="Nivel ${k+1}: ${t}"><rect x="0" y="${k*rh+1}" width="${w}" height="${rh-3}" rx="3" fill="${k===0?'#0a2f5c':css('--panel')}"/><text x="6" y="${k*rh+rh/2+4}" style="font-size:10.5px;${k===0?'fill:#fff;font-weight:700':''}">${k+1}. ${t}</text></g>`;}).join('');},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,E=[['Urbano','1:5.000','1:2.000'],['Expansión','1:5.000','1:2.000'],['Rural','1:25.000','—'],['Suburbano','—','1:5.000']],rh=(H-18)/4,c1=W*.34,c2=W*.67;
   let s=`<text x="${c1}" y="11" class="ax" style="font-weight:700">Básico</text><text x="${c2}" y="11" class="ax" style="font-weight:700">Detallado</text>`;
   E.forEach(([t,a,b],k)=>{const y=18+k*rh,q=ease(p*1.8-k*.15);s+=`<g opacity="${q}" data-t="${t}: básico ${a}, detallado ${b}"><rect x="0" y="${y}" width="${W}" height="${rh-3}" rx="4" fill="${k%2?css('--bg'):css('--panel')}"/><text x="6" y="${y+rh/2+3}" style="font-size:11px">${t}</text><text x="${c1}" y="${y+rh/2+3}" style="font-size:11.5px;font-weight:700;fill:#0a2f5c">${a}</text><text x="${c2}" y="${y+rh/2+3}" style="font-size:11.5px;font-weight:700;fill:#d8572a">${b}</text></g>`;});
   return s;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,P=[['Zonificar y restringir','Decreto 1807 de 2014','#0a2f5c'],['Evaluar el riesgo','Bernal et al. (2017)','#0279b0'],['Descentralizar con apoyo','Calderón y Frey (2017); Hardoy et al. (2011)','#7a4a00'],['Proteger derechos','Vásquez Santamaría et al. (2017)','#d8572a']],w=(W-8)/2,h=(H-8)/2;
   return P.map(([t,a,c],k)=>chip((k%2)*(w+8),Math.floor(k/2)*(h+8),w,h,t,c,`${t}: ${a}`,ease(p*1.8-k*.15),12)).join('');},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,I=[['POT',3,'Contenido estructural: tres períodos de gobierno'],['Plan de desarrollo',1,'Un período de gobierno'],['POMCA',0,'Horizonte no precisado en las fuentes revisadas'],['PMGRD',0,'Horizonte no precisado en las fuentes revisadas'],['PIGCCT',0,'Horizonte no precisado en las fuentes revisadas']],rh=(H-14)/5,lw=Math.min(118,W*.4),u=(W-lw)/3;
   let s=I.map(([t,v,tt],k)=>{const y=k*rh,q=ease(p*1.8-k*.12);return `<g data-t="${t}: ${tt}"><text x="0" y="${y+rh/2+4}" style="font-size:11px">${t}</text>${v?`<rect x="${lw}" y="${y+3}" width="${u*v*q}" height="${rh-6}" rx="3" fill="#0a2f5c"/>`:`<rect x="${lw}" y="${y+3}" width="${u*q}" height="${rh-6}" rx="3" fill="none" stroke="#8a93a6" stroke-dasharray="3 2"/>`}</g>`;}).join('');
   return s+`<text x="0" y="${H-1}" class="ax" style="font-size:10px">Barras: períodos de gobierno · punteado: sin dato</text>`;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,E=[['Diagnóstico','Acciones 1 a 4: escenarios del PMGRD, estudios de amenaza, elementos expuestos, áreas con condición de riesgo',4,'#0279b0'],['Formulación','Acciones 5 a 10: estudios de detalle, desarrollo seguro, modelo de ordenamiento, suelo, usos y regulación',6,'#0a2f5c'],['Implementación','Acciones 11 a 20: estudios de detalle, suelo de protección, mitigación, reasentamiento y control urbano',10,'#d8572a']],rh=(H-8)/3,lw=96;
   return E.map(([t,d,n,c],k)=>{const q=ease(p*1.8-k*.2),w=(W-lw-24)*n/10*q;return `<g data-t="${t}: ${d}"><text x="0" y="${k*rh+rh/2+4}" style="font-size:11px">${t}</text><rect x="${lw}" y="${k*rh+5}" width="${w}" height="${rh-10}" rx="3" fill="${c}"/><text x="${lw+w+5}" y="${k*rh+rh/2+4}" style="font-size:11px;font-weight:700">${q>.9?n:''}</text></g>`;}).join('');}];
"""

S['accion_html'] = """<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Por dónde empezar</div>
  <div class="cols"><div><h5>Empieza aquí</h5><ul><li><a href="https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?i=47141">Ley 1523 de 2012</a>, arts. 39 a 41.</li><li><a href="https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?i=59488">Decreto 1807 de 2014</a>.</li><li><a href="https://minvivienda.gov.co/viceministerio-de-vivienda-espacio-urbano-y-territorial-plan-ordenamiento-territorial-gestion-del-riesgo-pot">Guía de Minvivienda</a> sobre el riesgo en el POT.</li></ul></div>
  <div><h5>Ruta de aprendizaje</h5><div class="chips"><span>1 Empieza aquí</span><span>2 Fundamentos</span><span>3 Estado del arte</span><span>4 Contraste</span><span>5 Aplica</span></div><p style="font-size:12.5px;margin:6px 0 0"><a class="ir" href="#recursos-y-ruta-de-aprendizaje">Ver la ruta completa →</a></p></div>
  <div><h5>Ver también</h5><ul><li><a href="../sistemas-informacion.html">Sistemas de información</a></li><li><a href="reducciondelriesgo.html">Reducción del riesgo</a></li><li><a href="../sidro.html">SIDRo</a></li></ul></div></div></div></div>"""

kn_rv.construir(C, S, sys.argv[2])
