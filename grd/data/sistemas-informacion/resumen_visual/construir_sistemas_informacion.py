"""Resumen visual del artículo «Sistemas de información para la gestión del riesgo de desastres»
(MR-Web, grd/sistemas-informacion.qmd, KN-REV).

Uso: python construir_sistemas_informacion.py <ruta a construir.py de CRC000> <salida.html>
Los textos y cifras resumen el artículo; si el artículo cambia, actualízalos aquí. No hay datos externos.
"""
import importlib.util, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]          # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

S = dict(tipo='REV', titulo_articulo='Sistemas de información para la gestión del riesgo de desastres', datos='{}',
    h4='La ley ordenó un sistema integrado en 2012; el SNIGRD de 2026 empieza a cumplirlo',
    pie='Ideas centrales del artículo. Estado: en revisión · fuentes verificadas el 30/11/2026. Pasa el cursor por los gráficos o toca un hito.')

S['kp_js'] = "const KP=[[8,'funciones del sistema nacional (art. 45)'],[7,'sectores con acuerdos de interoperabilidad, según la UNGRD'],[14,'años entre la ley y el lanzamiento del SNIGRD'],[36,'registros revisados en OpenAlex']];"

SECC = ['Introducción|introducción', 'Fundamentos conceptuales|fundamentos-conceptuales', 'Estado del conocimiento|estado-del-conocimiento',
        'Perspectivas en contraste|perspectivas-en-contraste', 'Análisis comparativo|análisis-comparativo', 'Síntesis crítica|síntesis-crítica',
        'Implicaciones y uso|implicaciones-y-uso', 'Recursos y ruta de aprendizaje|recursos-y-ruta-de-aprendizaje', 'Conclusiones|conclusiones', 'Referencias|referencias']
MAPA = ''.join(f'<li><a href="#{s.split("|")[1]}">{s.split("|")[0]}</a></li>' for s in SECC)

S['main_html'] = f"""<div class="tl" data-i="m"><div class="lb">Del mandato a la plataforma</div><div class="tx">Toca un hito para ver qué cambió.</div>
    <div class="fg mainfg" id="crcd-flow"><svg role="img" aria-label="Línea de tiempo de 2012 a 2026"></svg></div><div class="pn" id="crcd-paso"></div></div>
  <div class="tl" data-i="f"><div class="lb">Mapa del artículo</div><div class="tx">Las 10 secciones; toca una para ir a ella.</div>
    <ol class="mapa">{MAPA}</ol></div>"""

S['css'] = """#crcd #crcd-flow{height:118px}
#rv .mapa{margin:6px 0 0;padding-left:22px;font-size:13px;line-height:1.55;columns:2;column-gap:18px}
#rv .mapa li{break-inside:avoid}
#rv .tl[data-i="4"]{border-style:dashed;border-color:#9e1f1a}
#rv .ac .chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:4px}
#rv .ac .chips span{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:2px 9px;font-size:12px}
@media(max-width:620px){#rv .mapa{columns:1}}"""

S['main_js'] = r"""
const PS=[['Abr. 2012','Ley 1523','Los artículos 45 y 46 ordenan el sistema nacional, a cargo de la UNGRD, y los sistemas territoriales interoperables.','Documentado'],
 ['Jul. 2025','Ley 2474','Modifica el artículo 46: la información sobre animales debe incluirse en el sistema nacional.','Documentado'],
 ['22 may. 2026','Lanzamiento del SNIGRD','Portal único, público y abierto; la primera etapa solo tiene datos de la UNGRD.','Reportado por la UNGRD'],
 ['Jul. 2026','Interoperabilidad','Acuerdos con siete sectores: vivienda, transporte, educación, agricultura, salud, minas y ambiente.','Reportado por la UNGRD'],
 ['Ago. 2026','Circular 73','Las evaluaciones de edificaciones tras el sismo se incorporan al SNIGRD con georreferenciación y trazabilidad.','Reportado por la UNGRD']];
const flEl=$('crcd-flow');let sel=2;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=PS.length,y=H*.42,X=k=>k===0?20:20+(W-40)*(.28+(k-1)*.72/(n-2));
  let s=`<line x1="${X(0)}" x2="${X(n-1)}" y1="${y}" y2="${y}" class="ed"/><circle class="dt" r="4" fill="#d8572a"><animateMotion dur="7s" repeatCount="indefinite" path="M${X(0)} ${y}L${X(n-1)} ${y}"/></circle>`;
  s+=`<text x="${X(0)}" y="${y-18}" text-anchor="start" style="font-size:10.5px;fill:${css('--muted')}">«deuda de 14 años», según la UNGRD</text>`;
  PS.forEach((p,k)=>{const on=k===sel,c=k<2?'#1f6f43':'#0279b0';s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${X(k)}" cy="${y}" r="${on?14:11}" fill="${on?c:css('--bg')}" stroke="${c}" stroke-width="2"/><text x="${X(k)}" y="${y+30}" text-anchor="middle" style="font-size:${W<420?9:10.5}px;font-weight:700">${p[0]}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setPaso(k){sel=k;const p=PS[k];$('crcd-paso').innerHTML=`<h5>${p[0]} · ${p[1]}</h5>${p[2]} <i style="color:var(--muted)">(${p[3]})</i>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPaso(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setPaso(+g.dataset.k);});
setPaso(2);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Qué es',b:'6 elementos',t:'datos, personas, procesos, estándares, tecnología y gobernanza.',n:'Un sistema de información no es solo una plataforma web.',s:'pro',a:'fundamentos-conceptuales'},
 {l:'2 · Lo que exige la ley',b:'8 funciones',t:'del sistema nacional que opera la UNGRD (art. 45, Ley 1523 de 2012).',n:'Y sistemas territoriales interoperables (art. 46).',s:'doc',a:'estado-del-conocimiento'},
 {l:'3 · La plataforma',b:'22 may. 2026',t:'lanzamiento del SNIGRD: portal público, con datos de la UNGRD.',n:'Acuerdos con 7 sectores, según la entidad.',s:'rep',a:'estado-del-conocimiento'},
 {l:'4 · Lo que está en disputa',b:'4 tensiones',t:'portal o red, registro o inventario, abierto o protegido, plataforma o uso.',n:'DesInventar registra desastres pequeños por municipio.',s:'inf',a:'perspectivas-en-contraste'},
 {l:'5 · Mandato frente a avance',b:'Parcial',t:'avanza lo que depende de la UNGRD; falta lo que depende de otros.',n:'Evidencia parcial: solo comunicados de la UNGRD.',s:'inf',a:'análisis-comparativo'},
 {l:'6 · Cómo usarlo',b:'5 frentes',t:'para las entidades territoriales: inventariar, designar, estandarizar, conectar y usar.',n:'Más una guía de qué fuente consultar según la tarea.',s:'pro',a:'implicaciones-y-uso'}];
"""

S['dr_js'] = r"""
const chip=(x,y,w,h,t,c,tt,o=1,fs=11.5,f='#fff')=>`<g data-t="${esc(tt||t)}" opacity="${o}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="${c}"/><text x="${x+w/2}" y="${y+h/2+4}" text-anchor="middle" style="fill:${f};font-weight:700;font-size:${fs}px">${t}</text></g>`;
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,E=['Datos','Personas','Procesos','Estándares','Tecnología','Gobernanza'],w=(W-16)/3,h=(H-8)/2;
   return E.map((t,k)=>chip((k%3)*(w+8),Math.floor(k/3)*(h+8),w,h,t,k===0?'#0a2f5c':'#0279b0','Elemento del sistema: '+t,ease(p*1.8-k*.12),12)).join('');},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,F=['Acceso','Estándares','Conocimiento','Seguimiento','Divulgación','Estadísticas','Articulación','Información geográfica'],w=(W-24)/4,h=(H-8)/2;
   return F.map((t,k)=>chip((k%4)*(w+8),Math.floor(k/4)*(h+8),w,h,String(k+1),'#1f6f43',`${k+1}. ${t}`,ease(p*1.8-k*.08),16)).join('');},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,SE=['Vivienda','Transporte','Educación','Agricultura','Salud','Minas','Ambiente'],cx=W/2,cy=H/2,r=Math.min(W/2-40,H/2-14);
   let s=`<circle cx="${cx}" cy="${cy}" r="22" fill="#0279b0"/><text x="${cx}" y="${cy+4}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:10.5px">SNIGRD</text>`;
   SE.forEach((t,k)=>{const a=-Math.PI/2+k*2*Math.PI/7,x=cx+r*Math.cos(a)*1.5,y=cy+r*Math.sin(a),q=ease(p*1.8-k*.1);s+=`<g data-t="Acuerdo de interoperabilidad: ${t} (reportado)" opacity="${q}"><line x1="${cx}" y1="${cy}" x2="${x}" y2="${y}" stroke="${css('--line')}"/><circle cx="${x}" cy="${y}" r="5" fill="#0279b0"/><text x="${x}" y="${y+(Math.sin(a)>0?16:-8)}" text-anchor="middle" style="font-size:10px">${t}</text></g>`;});
   return s;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,TS=[['Portal único','Red de sistemas'],['Registro oficial','Inventario desde abajo'],['Datos abiertos','Datos protegidos'],['Plataforma','Sistema en uso']],rh=(H-6)/4;
   return TS.map(([a,b],k)=>{const y=k*rh,q=ease(p*1.8-k*.15);return `<g opacity="${q}" data-t="Tensión ${k+1}: ${a} o ${b}"><rect x="0" y="${y+2}" width="${W}" height="${rh-5}" rx="5" fill="${css('--panel')}"/><text x="8" y="${y+rh/2+4}" style="font-size:11.5px;font-weight:700;fill:#0a2f5c">${a}</text><text x="${W/2}" y="${y+rh/2+4}" text-anchor="middle" style="font-size:12px;fill:${css('--muted')}">↔</text><text x="${W-8}" y="${y+rh/2+4}" text-anchor="end" style="font-size:11.5px;font-weight:700;fill:#d8572a">${b}</text></g>`;}).join('');},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,M=[['Acceso',2],['Estadísticas',2],['Transparencia',2],['Seguimiento',1],['Articulación',1],['Estándares',0]],CL=['#9e1f1a','#f39a4c','#1f6f43'],LB=['por informar','parcial','con avance'],rh=(H-16)/6,lw=Math.min(110,W*.38);
   let s=M.map(([t,v],k)=>{const y=k*rh,q=ease(p*1.8-k*.12),w=(W-lw)*(v+1)/3*q;return `<g data-t="${t}: ${LB[v]} (lectura del autor)"><text x="0" y="${y+rh/2+4}" style="font-size:11px">${t}</text><rect x="${lw}" y="${y+3}" width="${w}" height="${rh-6}" rx="3" fill="${CL[v]}"/></g>`;}).join('');
   return s+`<text x="${lw}" y="${H-2}" class="ax" style="font-size:10px"><tspan style="fill:#1f6f43">● avance</tspan>  <tspan style="fill:#f39a4c">● parcial</tspan>  <tspan style="fill:#9e1f1a">● por informar</tspan></text>`;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,P=['Inventariar','Designar','Estandarizar','Conectar','Usar'],w=(W-32)/5;
   return P.map((t,k)=>{const x=k*(w+8),q=ease(p*1.8-k*.15),h=(H-24)*(.45+k*.13);return `<g opacity="${q}" data-t="${k+1}. ${t}"><rect x="${x}" y="${H-18-h}" width="${w}" height="${h}" rx="5" fill="#6b3fa0" fill-opacity="${.35+k*.15}"/><text x="${x+w/2}" y="${H-18-h+16}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:13px">${k+1}</text><text x="${x+w/2}" y="${H-4}" text-anchor="middle" style="font-size:${w<60?8.5:10}px">${t}</text></g>`;}).join('');}];
"""

S['accion_html'] = """<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Por dónde empezar</div>
  <div class="cols"><div><h5>Empieza aquí</h5><ul><li><a href="https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?i=47141">Ley 1523 de 2012</a>, arts. 45 y 46.</li><li><a href="https://sni.gestiondelriesgo.gov.co/">Portal del SNIGRD</a>.</li><li><a href="https://doi.org/10.1111/j.1467-7717.2009.01143.x">Marulanda, Cardona y Barbat (2010)</a>, sobre DesInventar.</li></ul></div>
  <div><h5>Ruta de aprendizaje</h5><div class="chips"><span>1 Empieza aquí</span><span>2 Fundamentos</span><span>3 Estado del arte</span><span>4 Contraste</span><span>5 Aplica</span></div><p style="font-size:12.5px;margin:6px 0 0"><a class="ir" href="#recursos-y-ruta-de-aprendizaje">Ver la ruta completa →</a></p></div>
  <div><h5>Ver también</h5><ul><li><a href="reduccion/ordenamiento-territorial.html">Ordenamiento territorial</a></li><li><a href="sat.html">Sistemas de alerta temprana</a></li><li><a href="sidro.html">SIDRo</a></li></ul></div></div></div></div>"""

kn_rv.construir(C, S, sys.argv[2])
