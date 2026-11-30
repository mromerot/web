"""Resumen visual del artículo «Soluciones basadas en la naturaleza» (MR-Web, grd/reduccion/soluciones-basadas-naturaleza.qmd, KN-REV).

Uso: python construir_sbn.py <ruta a construir.py de CRC000> <salida.html>
Los textos y cifras resumen el artículo; si el artículo cambia, actualízalos aquí.
"""
import importlib.util, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]          # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

S = dict(tipo='REV', titulo_articulo='Soluciones basadas en la naturaleza', datos='{}',
    h4='Algunos ecosistemas reducen amenazas concretas; en Colombia falta aplicar la política, no crearla',
    pie='Síntesis del artículo. Fuentes verificadas el 30/11/2026.')

S['main_html'] = """<div class="tl" data-i="m"><div class="lb">De concepto a política</div><div class="tx">Pasa el cursor o toca un año.</div>
    <div class="fg mainfg" id="crcd-flow"><svg></svg></div><div class="pn" id="crcd-paso"></div></div>
  <div class="tl" data-i="f"><div class="lb">¿Qué medida para qué amenaza?</div><div class="tx">Toca una amenaza (guía del DNP, 2025).</div>
    <div class="sg" role="group" aria-label="Amenaza" id="crcd-asp"></div><div class="pn" id="crcd-cmp"></div></div>"""

S['css'] = """#crcd #crcd-flow{height:118px}
#crcd .cmp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:8px}
#crcd .cmp div{border-radius:8px;padding:8px 10px;font-size:12.5px;line-height:1.35;background:var(--panel);border:1px solid var(--line)}
#crcd .cmp b{display:block;font-size:11.5px;margin-bottom:3px}
@media(max-width:620px){#crcd .cmp{grid-template-columns:minmax(0,1fr)}}"""

S['main_js'] = r"""
const PS=[['2013','The Role of Ecosystems in Disaster Risk Reduction','Libro editado por Renaud et al., base de la Eco-RRD'],
 ['2016','Definición de la UICN','Cohen-Shacham et al.: SbN como concepto paraguas'],
 ['2020','Estándar Global de la UICN','8 criterios para distinguir una SbN'],
 ['2021','UNDRR y CONPES 4058','Guía Words into Action; Colombia pide una guía de SbN'],
 ['2022','Resolución 5/5 de la UNEA','Primera definición multilateral, con salvaguardas'],
 ['2025','Guía del DNP (versión 2)','Criterios nacionales, medidas por amenaza y 9 pasos para formular proyectos']];
const flEl=$('crcd-flow');let sel=0;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=PS.length,dx=(W-40)/(n-1),y=H*.42,X=k=>20+k*dx;
  let s=`<line x1="${X(0)}" x2="${X(n-1)}" y1="${y}" y2="${y}" class="ed"/>`;
  PS.forEach((p,k)=>{const on=k===sel,c=k===5?'#1f6f43':'#0a2f5c';s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${X(k)}" cy="${y}" r="${on?13:10}" fill="${on?c:css('--bg')}" stroke="${c}" stroke-width="2"/><text x="${X(k)}" y="${y+(dx<70&&k%2?44:30)}" text-anchor="middle" style="font-size:${dx<70?9.5:11}px;font-weight:700">${p[0]}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setPaso(k){sel=k;const p=PS[k];$('crcd-paso').innerHTML=`<h5>${p[0]} · ${esc(p[1])}</h5><div>${esc(p[2])}</div>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPaso(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setPaso(+g.dataset.k);});
setPaso(5);
const AS=[['Inundaciones','Proteger humedales y vegetación de cuerpos de agua','Restaurar humedales, planicies de inundación y riberas','Drenaje urbano sostenible y biorretención'],
 ['Movimientos en masa','Conservar bosques y proteger el suelo','Reforestar y restaurar bosques; recuperar el suelo','Corredores ecológicos y verdes urbanos'],
 ['Costas','Conservar manglares','Recuperar y restaurar manglares','—'],
 ['Sequías','Conservar bosques y humedales','Agricultura de conservación','Agroforestería']];
$('crcd-asp').innerHTML=AS.map((a,k)=>`<button data-a="${k}" aria-pressed="${k===0}">${a[0]}</button>`).join('');
function setAsp(k){R.querySelectorAll('#crcd-asp button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.a===k));$('crcd-cmp').innerHTML=`<div class="cmp"><div><b>Preservar</b>${AS[k][1]}</div><div><b>Recuperar</b>${AS[k][2]}</div><div><b>Establecer</b>${AS[k][3]}</div></div>`;}
R.querySelectorAll('#crcd-asp button').forEach(b=>b.addEventListener('click',()=>setAsp(+b.dataset.a)));setAsp(0);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Qué son',b:'concepto paraguas',t:'conservar, restaurar o crear ecosistemas que resuelven un desafío social.',n:'UICN (2016); UNEA (2022).',s:'doc',a:'fundamentos-conceptuales'},
 {l:'2 · Lo que se sabe',b:'529 artículos',t:'vínculos robustos en laderas y costas; poca evidencia del sur global.',n:'Sudmeier-Rieux et al. (2021).',s:'doc',a:'estado-del-conocimiento'},
 {l:'3 · Más baratas, a veces',b:'2 a 5 veces',t:'marismas y manglares frente a un rompeolas, con olas de hasta medio metro.',n:'Narayan et al. (2016).',s:'doc',a:'costos-y-beneficios'},
 {l:'4 · En disputa',b:'4 posturas',t:'costo-efectivas, evidencia limitada, distracción peligrosa o híbridas.',n:'Seddon et al. (2020, 2021).',s:'doc',a:'perspectivas-en-contraste'},
 {l:'5 · Lo que falla en Colombia',b:'2 %',t:'de 675 proyectos de restauración, solo el 2 % mide su efectividad.',n:'Aguilar-Garavito et al. (2025); 11 retos del capítulo 12.',s:'doc',a:'síntesis-crítica'},
 {l:'6 · Cómo usarlas',b:'conservar primero',t:'preferir lo que existe; híbridas si el riesgo no admite esperar.',n:'Guía de decisión del artículo.',s:'pro',a:'implicaciones-y-uso'}];
"""

S['dr_js'] = r"""
const box=(x,y,w,h,t,c,tt,o=1,fs=12)=>`<g data-t="${esc(tt||t)}" opacity="${o}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="7" fill="${c}"/><text x="${x+w/2}" y="${y+h/2+4.5}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:${fs}px">${t}</text></g>`;
const hb=(f,p,L,cols)=>{const W=f.clientWidth,H=f.clientHeight,n=L.length,rh=(H-4)/n,lw=Math.min(150,W*.45);
  return L.map(([t,v,lab],k)=>{const q=ease(p*1.6-k*.15),y=k*rh;return `<g data-t="${esc(t)}"><text x="0" y="${y+rh/2+4}" style="font-size:11px">${t}</text><rect x="${lw}" y="${y+3}" width="${W-lw-40}" height="${rh-8}" rx="3" fill="${css('--panel')}"/><rect x="${lw}" y="${y+3}" width="${(W-lw-40)*v*q}" height="${rh-8}" rx="3" fill="${cols[k]}"/><text x="${W-2}" y="${y+rh/2+4}" text-anchor="end" style="font-weight:800;font-size:11px">${lab}</text></g>`;}).join('');};
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,w=(W-20)/3,q=k=>ease(p*1.8-k*.3);
   return box(0,H/2-22,w,44,'Preservar','#1f6f43','1.º: un ecosistema existente ya presta sus servicios',q(0),11.5)+box(w+10,H/2-22,w,44,'Recuperar','#0279b0','2.º: restaurar ecosistemas degradados',q(1),11.5)+box(2*w+20,H/2-22,w,44,'Establecer','#8a93a6','3.º: crear ecosistemas nuevos',q(2),11.5);},
 p=>hb(figs[1],p,[['Ciudades del norte global',.9,'más'],['Costas',.35,'poca'],['Zonas secas',.2,'poca'],['Cuencas del sur global',.2,'poca']],['#0a2f5c','#f39a4c','#f39a4c','#f39a4c']),
 p=>hb(figs[2],p,[['Rompeolas sumergido',1,'1'],['Marisma o manglar',.2,'2 a 5 veces menos']],['#8a93a6','#1f6f43']),
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,O=[['Costo-efectivas','#1f6f43'],['Evidencia limitada','#0279b0'],['Distracción peligrosa','#9e1f1a'],['Verde, gris e híbrido','#6b3fa0']],w=(W-8)/2,h=(H-8)/2;
   return O.map(([t,c],k)=>box((k%2)*(w+8),Math.floor(k/2)*(h+8),w,h,t,c,t,ease(p*1.8-k*.18),12)).join('');},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,cols=Math.max(15,Math.floor(W/14)),rows=Math.ceil(100/cols),s=Math.min(12,(W-cols*2)/cols),q=ease(p);let o='';
   for(let i=0;i<100;i++){const x=(i%cols)*(s+2),y=Math.floor(i/cols)*(s+2),c=i<2?'#9e1f1a':(i<24?'#f39a4c':css('--panel'));o+=`<rect x="${x}" y="${y}" width="${s}" height="${s}" rx="2" fill="${c}" opacity="${i<100*q?1:.15}"/>`;}
   return o+`<g data-t="Cada cuadro es 1 % de 675 proyectos"><text x="0" y="${rows*(s+2)+14}" style="font-size:10.5px"><tspan style="fill:#9e1f1a;font-weight:800">■</tspan> mide efectividad 2 %  <tspan style="fill:#f39a4c;font-weight:800">■</tspan> algún monitoreo 24 %</text></g>`;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,St=[['¿Hay un ecosistema sano que protege?','Conservarlo'],['¿Degradado y riesgo moderado?','Restaurar y monitorear'],['¿Gente expuesta a amenaza alta?','Híbrida']],rh=(H-8)/3;
   return St.map(([a,b],k)=>`<g opacity="${ease(p*1.8-k*.25)}" data-t="${esc(a)} → ${esc(b)}"><rect x="${k*14}" y="${k*(rh+4)}" width="${W-k*14}" height="${rh}" rx="6" fill="${css('--panel')}" stroke="${['#1f6f43','#0279b0','#6b3fa0'][k]}"/><text x="${k*14+8}" y="${k*(rh+4)+rh/2+4}" style="font-size:11px">${esc(a)}</text><text x="${W-6}" y="${k*(rh+4)+rh/2+4}" text-anchor="end" style="font-size:11px;font-weight:800">${esc(b)}</text></g>`).join('');}];
"""

S['accion_html'] = """<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Por dónde empezar</div>
  <div class="cols"><div><h5>1 · Colombia</h5><ul><li><a href="https://colaboracion.dnp.gov.co/CDT/PublishingImages/La_Entidad/Directivos/Direccciones/ambiente-y-desarrollo-sostenible/SbN/Guia_SbN.pdf">Guía SbN del DNP (2025)</a></li><li><a href="https://scr-ungrd.github.io/investigaciones-grd-2023/capitulo12-retos-eco-drr-y-sbn.html">Capítulo 12: los 11 retos</a></li></ul></div>
  <div><h5>2 · Evidencia</h5><ul><li><a href="https://doi.org/10.1038/s41893-021-00732-4">Sudmeier-Rieux et al. (2021)</a></li><li><a href="https://doi.org/10.1111/gcb.15310">Chausson et al. (2020)</a></li></ul></div>
  <div><h5>3 · Herramientas</h5><ul><li><a href="https://sima-dss.net/sbn/sbn/portfolio/">Portafolio SolNatura</a></li><li><a href="#recursos-y-ruta-de-aprendizaje">Ruta de aprendizaje →</a></li></ul></div></div></div></div>"""

kn_rv.construir(C, S, sys.argv[2])
