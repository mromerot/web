"""Resumen visual del artículo «PMGRD» (MR-Web, grd/reduccion/pmgrd.qmd, KN-MTH).

Uso: python construir_pmgrd.py <ruta a construir.py de CRC000> <salida.html>
Los textos y cifras resumen el artículo; si el artículo cambia, actualízalos aquí. No hay datos externos.
Sin fila de contadores (decisión del autor, 2026-11-30): la especificación no trae 'kp_js'.
"""
import importlib.util, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]          # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

S = dict(tipo='MTH', titulo_articulo='PMGRD', datos='{}',
    h4='Un PMGRD prioriza escenarios de riesgo y los convierte en acciones financiadas y adoptadas por decreto',
    pie='Pasos e ideas centrales del artículo, según la guía de la UNGRD (2021). Estado: en revisión · fuentes verificadas el 30/11/2026.')

SECC = ['Introducción|introducción', 'Fundamentos conceptuales|fundamentos-conceptuales', 'El método paso a paso|el-método-paso-a-paso',
        'Tutorial aplicado|tutorial-aplicado', 'Variantes y alternativas|variantes-y-alternativas', 'Limitaciones y errores frecuentes|limitaciones-y-errores-frecuentes',
        'Aplicaciones|aplicaciones', 'Recursos y ruta de aprendizaje|recursos-y-ruta-de-aprendizaje', 'Conclusiones|conclusiones', 'Referencias|referencias']
MAPA = ''.join(f'<li><a href="#{s.split("|")[1]}">{s.split("|")[0]}</a></li>' for s in SECC)

S['main_html'] = f"""<div class="tl" data-i="m"><div class="lb">Los 11 pasos de la guía</div><div class="tx">Pasa el cursor o toca un paso para ver qué entra y qué sale.</div>
    <div class="fg mainfg" id="crcd-flow"><svg role="img" aria-label="Los 11 pasos para formular un PMGRD en cuatro bloques"></svg></div><div class="pn" id="crcd-paso"></div></div>
  <div class="tl" data-i="f"><div class="lb">Mapa del artículo</div><div class="tx">Las 10 secciones; toca una para ir a ella.</div>
    <ol class="mapa">{MAPA}</ol></div>"""

S['css'] = """#crcd #crcd-flow{height:128px}
#rv .mapa{margin:6px 0 0;padding-left:22px;font-size:13px;line-height:1.55;columns:2;column-gap:18px}
#rv .mapa li{break-inside:avoid}
#rv .ac .cols>div[style]{min-width:0}
@media(max-width:620px){#rv .mapa{columns:1}#rv .ac .cols>div[style]{grid-column:auto!important}}"""

S['main_js'] = r"""
const BL=[['Preparar',0,2,'#0279b0'],['Caracterizar',3,4,'#d8572a'],['Programar',5,6,'#6b3fa0'],['Adoptar y articular',7,10,'#1f6f43']];
const PS=[['Misión, visión y objetivos','Ley 1523 de 2012; Plan Nacional de Gestión del Riesgo','Redactar el propósito del plan como estrategia de desarrollo sostenible','Marco estratégico'],
 ['Autodiagnóstico de capacidades','Capacidades mínimas municipales de la UNGRD','Autoevaluación en línea o con formularios','Brechas que el plan debe cerrar'],
 ['Instancias previas y descripción del municipio','PMGRD vigente; DANE, DNP, SGC, IGAC, IDEAM, POMCA, POT','Revisar el plan vigente; acta del CMGRD; describir el municipio','Decisión de actualizar y descripción'],
 ['Identificar y priorizar escenarios','Descripción; registros de emergencias; EDAN','9 criterios para identificar; frecuencia y magnitud para priorizar','Escenarios priorizados por el CMGRD'],
 ['Caracterizar escenarios','Antecedentes, cartografía de amenaza, catastro, NBI','Antecedentes, amenaza, exposición y vulnerabilidad, daños potenciales, análisis a futuro, medidas','Caracterización y medidas por escenario'],
 ['Componente programático','Medidas del paso 5; Sendai, ODS, planes nacional, departamental y municipal','Temporalidad, programas, fichas de acción, costos y fuentes','Programas con responsable, costo y fuente'],
 ['Seguimiento y evaluación','Fichas con indicadores','Matriz de acciones; informes semestrales y anuales al CMGRD','Mecanismo de seguimiento'],
 ['Socializar','Primera versión del plan','Juntas de acción comunal, CMGRD y medios locales','Plan ajustado'],
 ['Adoptar','Plan aprobado por el CMGRD','Acta de aprobación y decreto del alcalde','Decreto de adopción'],
 ['Armonizar','Plan adoptado','Llevar las acciones al plan de desarrollo, al POT y a los planes sectoriales','Acciones en otros instrumentos'],
 ['Inscribirse en MCR2030','Plan adoptado','Evaluación de etapa, carta de compromiso y registro en el panel','Municipio inscrito']];
const flEl=$('crcd-flow');let sel=3;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=PS.length,dx=(W-30)/(n-1),y=H*.5,X=k=>15+k*dx,r=Math.min(13,dx*.42);
  let s=`<line x1="${X(0)}" x2="${X(n-1)}" y1="${y}" y2="${y}" class="ed"/><circle class="dt" r="4" fill="#d8572a"><animateMotion dur="9s" repeatCount="indefinite" path="M${X(0)} ${y}L${X(n-1)} ${y}"/></circle>`;
  BL.forEach(([t,a,b,c])=>{const x1=X(a)-r,x2=X(b)+r;s+=`<path d="M${x1} ${y-r-6}L${x1} ${y-r-12}L${x2} ${y-r-12}L${x2} ${y-r-6}" fill="none" stroke="${c}" stroke-width="1.5"/><text x="${(x1+x2)/2}" y="${y-r-17}" text-anchor="middle" style="font-size:${W<420?9:10.5}px;font-weight:700;fill:${c}">${t}</text>`;});
  PS.forEach((p,k)=>{const on=k===sel,c=BL.find(b=>k>=b[1]&&k<=b[2])[3];s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${X(k)}" cy="${y}" r="${on?r+3:r}" fill="${on?c:css('--bg')}" stroke="${c}" stroke-width="2"/><text x="${X(k)}" y="${y+4}" text-anchor="middle" style="font-weight:800;font-size:${r<11?10:12}px;fill:${on?'#fff':c}">${k+1}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setPaso(k){sel=k;const p=PS[k];$('crcd-paso').innerHTML=`<h5>${k+1}. ${p[0]}</h5><div class="io"><b>Entra</b><span>${esc(p[1])}</span><b>Se hace</b><span>${esc(p[2])}</span><b>Sale</b><span>${esc(p[3])}</span></div>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPaso(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setPaso(+g.dataset.k);});
setPaso(3);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Qué es',b:'3 procesos',t:'conocimiento, reducción y manejo, priorizados y programados por el municipio.',n:'Lo concerta el CMGRD y lo adopta el alcalde por decreto (art. 37).',s:'doc',a:'fundamentos-conceptuales'},
 {l:'2 · Escenarios',b:'9 criterios',t:'para identificar escenarios de riesgo; 2 para priorizarlos: frecuencia y magnitud.',n:'La priorización se hace en sesión del consejo.',s:'doc',a:'el-método-paso-a-paso'},
 {l:'3 · Programar',b:'12 años',t:'temporalidad recomendada: tres periodos de gobierno de 4 años.',n:'Cada acción lleva una ficha de 8 campos.',s:'doc',a:'el-método-paso-a-paso'},
 {l:'4 · Plantillas',b:'4 plantillas',t:'priorización, ficha de acción, cronograma de costos y matriz de seguimiento.',n:'La escala de 1 a 3 para priorizar es adaptación propia.',s:'pro',a:'tutorial-aplicado'},
 {l:'5 · Alternativas',b:'3 etapas',t:'de MCR2030: conocer, planificar e implementar mejor.',n:'Más la Scorecard y la guía Words into Action de UNDRR.',s:'doc',a:'variantes-y-alternativas'},
 {l:'6 · Lo que falla',b:'31 % → 51 %',t:'cumplimiento normativo de los PMGRD de Girardot de 2019 a 2023.',n:'Con 7 metas de reducción frente a 21 de conocimiento.',s:'doc',a:'limitaciones-y-errores-frecuentes'}];
"""

S['dr_js'] = r"""
const chip=(x,y,w,h,t,c,tt,o=1,fs=12)=>`<g data-t="${esc(tt||t)}" opacity="${o}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="${c}"/><text x="${x+w/2}" y="${y+h/2+4}" text-anchor="middle" style="fill:#fff;font-weight:700;font-size:${fs}px">${t}</text></g>`;
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,P=[['Conocimiento','Identificar, analizar, monitorear y comunicar','#0279b0'],['Reducción','Intervención correctiva, prospectiva y protección financiera','#1f6f43'],['Manejo','Preparación, respuesta y recuperación','#d8572a']],w=(W-16)/3;
   return P.map(([t,d,c],k)=>chip(k*(w+8),8,w,H-16,t,c,`${t}: ${d}`,ease(p*1.8-k*.2),W<380?10.5:12.5)).join('');},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,E=[['Inundación',3,2],['Movimientos en masa',2,2],['Tsunami',1,3],['Incendio forestal',2,1]],m=26,iw=W-m-8,ih=H-26;
   let s=`<line x1="${m}" y1="${ih}" x2="${W}" y2="${ih}" stroke="${css('--line')}"/><line x1="${m}" y1="0" x2="${m}" y2="${ih}" stroke="${css('--line')}"/><text x="${W}" y="${H-4}" text-anchor="end" class="ax" style="font-size:10px">frecuencia →</text><text x="2" y="10" class="ax" style="font-size:10px">magnitud</text>`;
   E.forEach(([t,fq,mg],k)=>{const x=m+fq/3.4*iw,y=ih-mg/3.4*ih,q=ease(p*1.8-k*.15);s+=`<g opacity="${q}" data-t="${t}: frecuencia ${fq}, magnitud ${mg} (ejemplo ilustrativo)"><circle cx="${x}" cy="${y}" r="${6+(fq+mg)}" fill="#d8572a" fill-opacity=".75"/><text x="${x}" y="${k===0?y-14:y+4}" dx="${k===1?-12:(k>1?12:0)}" text-anchor="${k===1?'end':(k>1?'start':'middle')}" style="font-size:10.5px">${t}</text></g>`;});
   return s;},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,w=(W-16)/3,L=[['Corto','1.er periodo · 4 años'],['Mediano','2.º periodo · hasta 8 años'],['Largo','3.er periodo · hasta 12 años']];
   return L.map(([t,d],k)=>{const q=ease(p*1.8-k*.25),h=(H-22)*(k+1)/3*q;return `<g data-t="${t} plazo: ${d}"><rect x="${k*(w+8)}" y="${H-18-h}" width="${w}" height="${h}" rx="5" fill="#6b3fa0" fill-opacity="${.45+k*.25}"/><text x="${k*(w+8)+w/2}" y="${H-4}" text-anchor="middle" style="font-size:10.5px">${t}</text></g>`;}).join('');},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,T4=['Priorización','Ficha de acción','Costos','Seguimiento'],w=(W-8)/2,h=(H-8)/2;
   return T4.map((t,k)=>chip((k%2)*(w+8),Math.floor(k/2)*(h+8),w,h,`${k+1}. ${t}`,'#6b3fa0',`Plantilla ${k+1}: ${t}`,ease(p*1.8-k*.15))).join('');},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,E=[['A','Conocer mejor'],['B','Planificar mejor'],['C','Implementar mejor']],w=(W-24)/3;
   return E.map(([l,t],k)=>{const q=ease(p*1.8-k*.25),x=k*(w+12);return `<g opacity="${q}" data-t="Etapa ${l}: ${t}"><path d="M${x} 10L${x+w-8} 10L${x+w+4} ${H/2}L${x+w-8} ${H-10}L${x} ${H-10}L${x+10} ${H/2}Z" fill="#0279b0" fill-opacity="${.5+k*.2}"/><text x="${x+w/2}" y="${H/2-4}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:15px">${l}</text><text x="${x+w/2}" y="${H/2+13}" text-anchor="middle" style="fill:#fff;font-size:${w<100?9:10.5}px">${t}</text></g>`;}).join('');},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,B=[['Conocimiento',21,'#0279b0'],['Manejo',18,'#d8572a'],['Reducción',7,'#1f6f43']],lw=92,rh=(H-6)/3;
   return B.map(([t,v,c],k)=>{const q=ease(p*1.8-k*.15),w=(W-lw-30)*v/21*q;return `<g data-t="${t}: ${v} metas en los planes de desarrollo de Girardot"><text x="0" y="${k*rh+rh/2+4}" style="font-size:11px">${t}</text><rect x="${lw}" y="${k*rh+4}" width="${w}" height="${rh-8}" rx="3" fill="${c}"/><text x="${lw+w+5}" y="${k*rh+rh/2+4}" style="font-size:11px;font-weight:700">${q>.9?v:''}</text></g>`;}).join('');}];
"""

PLANTILLA = """Escenario (por fenómeno) | Frecuencia (1-3) | Magnitud (1-3) | Total | Prioridad
-------------------------|------------------|----------------|-------|----------
                         |                  |                |       |

Ficha de acción
Título:
1. Objetivo:
2. Problema o justificación:
3. Descripción  3.1 Escenario:  3.2 Proceso:
4. Población objetivo:  Lugar:  Plazo:
5. Ejecutor:  Coordinación:
6. Productos y resultados:
7. Indicadores (gestión y producto):
8. Costo estimado (millones de pesos, año):"""

S['accion_html'] = f"""<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Pruébalo</div>
  <div class="cols"><div><h5>Qué se necesita</h5><ul><li>El acta del CMGRD que decide formular o actualizar.</li><li>El PMGRD vigente, el registro de emergencias y la cartografía del POT y del POMCA.</li><li>Una sesión del consejo para priorizar escenarios.</li></ul></div>
  <div style="grid-column:span 2"><h5>Plantillas de priorización y ficha de acción</h5><pre id="crcd-tpl">{PLANTILLA}</pre><button class="ctl btn" id="crcd-copy">Copiar plantillas</button> <a class="ir" href="#tutorial-aplicado">Ver el tutorial →</a></div></div></div></div>"""
S['accion_js'] = r"""
const cb=$('crcd-copy');cb.addEventListener('click',()=>{const t=$('crcd-tpl').textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{cb.textContent='Copiadas';setTimeout(()=>cb.textContent='Copiar plantillas',1800);}).catch(()=>{cb.textContent='Selecciona y copia';});});
"""

kn_rv.construir(C, S, sys.argv[2])
