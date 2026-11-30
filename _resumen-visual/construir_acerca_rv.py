"""Resumen visual de los resúmenes visuales (página «Acerca de», sección «Resúmenes visuales»).

Resume las reglas de references/resumen-visual.md del skill articulo-kn con el mismo constructor que usan los artículos.
Uso: python construir_acerca_rv.py <ruta a construir.py de CRC000> <salida.html>
"""
import importlib.util, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

S = dict(tipo='REV', titulo_articulo='Resúmenes visuales', datos='{}', insignia='Acerca de · Resumen visual',
    desplegable='Resumen visual de los resúmenes visuales',
    h4='Un resumen visual cuenta el artículo en cajas numeradas antes de leerlo, con cifras que salen del propio texto',
    pie='Reglas del skill articulo-kn (references/resumen-visual.md). Este tablero se hizo con el mismo constructor que los de los artículos.')

S['kp_js'] = "const KP=[[4,'cajas como mínimo'],[8,'cajas como máximo; 6 por defecto'],[4,'contadores en el encabezado'],[4,'etiquetas de estatus epistémico']];"

S['main_html'] = """<div class="tl" data-i="m"><div class="lb">Anatomía de un tablero</div><div class="tx">Toca una parte para ver para qué sirve.</div>
    <div class="fg mainfg" id="crcd-flow"><svg></svg></div><div class="pn" id="crcd-parte"></div></div>
  <div class="tl" data-i="f"><div class="lb">Según el tipo de artículo</div><div class="tx">Toca un tipo.</div>
    <div class="sg" role="group" aria-label="Tipo" id="crcd-tipo"></div><div class="pn" id="crcd-tipotx"></div></div>"""

S['css'] = "#crcd #crcd-flow{height:210px}"

S['main_js'] = r"""
const PA=[['Encabezado','Insignia del tipo, un título que responde la pregunta central y 4 contadores que suben al aparecer.',0,0,1,.2],
 ['Panel principal','El mapa, el flujo o el gráfico que mejor resume el artículo: pasos de un método, mapa de un curso, resultados de un caso.',0,.22,.5,.28],
 ['Panel lateral','Un segundo ángulo: perspectivas, comparación, mandamientos o el mapa de las secciones.',.52,.22,.48,.28],
 ['Cajas 1…N','De 4 a 8 cajas numeradas. Cada una: idea o cifra grande, una frase, un gráfico pequeño, su estatus y un enlace a su sección.',0,.52,1,.28],
 ['Fila de acción','Lo que el lector puede hacer después: por dónde empezar, pruébalo, qué se puede transferir o cómo recorrer el curso.',0,.82,1,.1],
 ['Pie','Fuentes y fecha de verificación, y el botón para pausar el recorrido automático.',0,.94,1,.06]];
const flEl=$('crcd-flow');let sel=3;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight;let s='';
  PA.forEach(([t,d,x,y,w,h],k)=>{const on=k===sel,X=x*W,Y=y*H,ww=w*W-3,hh=h*H-3;
    s+=`<g data-k="${k}" style="cursor:pointer"><rect x="${X}" y="${Y}" width="${ww}" height="${hh}" rx="6" fill="${on?'#0279b0':css('--panel')}" stroke="${on?'#0279b0':css('--line')}"/>`;
    if(k===3)for(let i=0;i<6;i++){const cw=(ww-25)/6;s+=`<rect x="${X+5+i*(cw+3)}" y="${Y+hh*.38}" width="${cw}" height="${hh*.5}" rx="3" fill="${on?'#fff':css('--bg')}" opacity="${on?.35:1}"/><text x="${X+5+i*(cw+3)+cw/2}" y="${Y+hh*.38+hh*.25+4}" text-anchor="middle" style="font-size:10px;font-weight:800;fill:${on?'#fff':css('--muted')}">${i+1}</text>`;}
    s+=`<text x="${X+8}" y="${Y+(k===3?14:hh/2+4)}" style="font-size:${hh<18?10:11.5}px;font-weight:700;fill:${on?'#fff':css('--ink')}">${t}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setParte(k){sel=k;$('crcd-parte').innerHTML=`<h5>${PA[k][0]}</h5>${PA[k][1]}`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setParte(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setParte(+g.dataset.k);});
setParte(3);
const TI=[['Revisión','La respuesta de la síntesis crítica','Mapa de perspectivas o línea de tiempo del campo','Qué es, lo que se sabe, lo que está en disputa, comparación, vacíos y cómo usarlo','Por dónde empezar'],
 ['Metodología','Qué resuelve el método, en una frase','Diagrama de los pasos: qué entra y qué sale','Fundamentos, tutorial, alternativas, errores y aplicaciones','Pruébalo: plantilla o comandos para copiar'],
 ['Curso','La idea central del curso','Mapa del curso: módulos en bloques, con enlace a cada uno','Una caja por bloque o idea clave (de 6 a 8)','Cómo recorrer el curso'],
 ['Caso','El hallazgo principal, con su cifra','Mapa, línea de tiempo o gráfico de los resultados','Contexto, lo que se hizo, cómo se analizó, resultados, discusión y lecciones','Qué se puede transferir']];
$('crcd-tipo').innerHTML=TI.map((t,k)=>`<button data-t="${k}" aria-pressed="${k===0}">${t[0]}</button>`).join('');
function setTipo(k){R.querySelectorAll('#crcd-tipo button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.t===k));const t=TI[k];$('crcd-tipotx').innerHTML=`<div class="io"><b>Título</b><span>${t[1]}</span><b>Panel</b><span>${t[2]}</span><b>Cajas</b><span>${t[3]}</span><b>Acción</b><span>${t[4]}</span></div>`;}
R.querySelectorAll('#crcd-tipo button').forEach(b=>b.addEventListener('click',()=>setTipo(+b.dataset.t)));setTipo(0);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Cajas numeradas',b:'1, 2, 3…',t:'cada caja se rotula con su número y un nombre corto, nunca con la palabra «fase».',n:'El recorrido automático las resalta una por una.',s:'pro',a:'resúmenes-visuales'},
 {l:'2 · Cuántas cajas',b:'4 a 8',t:'6 por defecto, una por sección de Fundamentos a la sección de uso; si son impares, la última ocupa todo el ancho.',n:'Más de 8 ya no se lee como resumen.',s:'pro',a:'resúmenes-visuales'},
 {l:'3 · Solo cifras del artículo',b:'Trazable',t:'cada cifra aparece en el texto o se calcula de sus datos; un script lo comprueba.',n:'Si una cifra no se rastrea, el problema está en el artículo.',s:'pro',a:'resúmenes-visuales'},
 {l:'4 · Estatus de cada idea',b:'4 etiquetas',t:'Documentado, Reportado, Inferido y Propuesta propia, con un color cada una.',n:'Las mismas que usa el texto del artículo.',s:'pro',a:'cómo-leer-un-artículo'},
 {l:'5 · También es un índice',b:'Enlaces',t:'cada caja lleva a la sección de donde sale su idea.',n:'El tablero abre el artículo y sirve para volver a él.',s:'pro',a:'tres-tipos-de-artículo'},
 {l:'6 · Para cualquier pantalla',b:'390 px',t:'una columna en celular, sin animaciones si el lector pide menos movimiento, y cerrado al cargar la página.',n:'Se prueba en Chrome a 1280 y 390 px.',s:'pro',a:'resúmenes-visuales'}];
"""

S['dr_js'] = r"""
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,n=6,g=6,w=(W-g*(n-1))/n;return [...Array(n)].map((_,k)=>`<g opacity="${ease(p*1.8-k*.12)}" data-t="Caja ${k+1}"><rect x="${k*(w+g)}" y="${H/2-w/2}" width="${w}" height="${w}" rx="6" fill="#0279b0"/><text x="${k*(w+g)+w/2}" y="${H/2+6}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:16px">${k+1}</text></g>`).join('');},
 p=>{const f=figs[1];return bars(f.querySelector('svg'),[4,5,6,7,8].map(n=>[String(n),n,n===6?'#d8572a':'#62b6cb',n===6?'6 cajas: valor por defecto':`${n} cajas`,n===6?'6':'']),9,p,{top:14})+ttl('Número de cajas');},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,q=k=>ease(p*1.8-k*.3),w=W*.4;return `<g opacity="${q(0)}" data-t="La cifra en el texto del artículo"><rect x="0" y="${H/2-22}" width="${w}" height="44" rx="7" fill="${css('--panel')}" stroke="${css('--line')}"/><text x="${w/2}" y="${H/2+5}" text-anchor="middle" style="font-size:12px">Texto o datos</text></g><text x="${W/2}" y="${H/2+5}" text-anchor="middle" style="font-weight:800" opacity="${q(1)}">→</text><g opacity="${q(2)}" data-t="La misma cifra en el tablero"><rect x="${W-w}" y="${H/2-22}" width="${w}" height="44" rx="7" fill="#0279b0"/><text x="${W-w/2}" y="${H/2+5}" text-anchor="middle" style="font-size:12px;fill:#fff;font-weight:700">Tablero ✓</text></g>`;},
 p=>{const f=figs[3],W=f.clientWidth,E=Object.values(ES),w=(W-18)/2;return E.map(([t,c],k)=>`<g opacity="${ease(p*1.8-k*.15)}" data-t="${t}"><rect x="${(k%2)*(w+18)}" y="${Math.floor(k/2)*40+8}" width="${w}" height="30" rx="5" fill="${c}"/><text x="${(k%2)*(w+18)+w/2}" y="${Math.floor(k/2)*40+28}" text-anchor="middle" style="fill:#fff;font-weight:700;font-size:12px">${t}</text></g>`).join('');},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,n=4,rh=(H-6)/n;return ['Caja 1 → Fundamentos','Caja 2 → Método','Caja 3 → Resultados','Caja 4 → Aplicaciones'].map((t,k)=>`<g opacity="${ease(p*1.8-k*.15)}" data-t="${t}"><rect x="0" y="${k*rh}" width="${W}" height="${rh-4}" rx="4" fill="${css('--panel')}"/><text x="8" y="${k*rh+rh/2+2}" style="font-size:11.5px">${t}</text><text x="${W-8}" y="${k*rh+rh/2+2}" text-anchor="end" style="font-size:11.5px;fill:#0279b0">Ir →</text></g>`).join('');},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,q=k=>ease(p*1.8-k*.3),dw=W*.55,mw=W*.2;let s=`<g opacity="${q(0)}" data-t="Computador: dos columnas"><rect x="0" y="4" width="${dw}" height="${H-8}" rx="6" fill="none" stroke="${css('--muted')}"/>`;for(let i=0;i<6;i++)s+=`<rect x="${6+(i%2)*(dw/2-3)}" y="${10+Math.floor(i/2)*((H-20)/3)}" width="${dw/2-9}" height="${(H-20)/3-6}" rx="3" fill="#0279b0" opacity=".35"/>`;
   s+=`</g><g opacity="${q(1)}" data-t="Celular: una columna"><rect x="${W-mw}" y="4" width="${mw}" height="${H-8}" rx="8" fill="none" stroke="${css('--muted')}"/>`;for(let i=0;i<5;i++)s+=`<rect x="${W-mw+5}" y="${10+i*((H-20)/5)}" width="${mw-10}" height="${(H-20)/5-5}" rx="3" fill="#0279b0" opacity=".35"/>`;return s+'</g>';}];
"""

S['accion_html'] = """<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Ejemplos en el sitio</div>
  <div class="cols"><div><h5>Revisión</h5><ul><li><a href="../cyt/prospectiva-ctei.html">Prospectiva de CTeI</a></li></ul></div>
  <div><h5>Metodología y curso</h5><ul><li><a href="../gestiondeproyectos/dofa.html">DOFA</a></li><li><a href="../cyt/escrituraypublicacionacademica/typst.html">Typst</a></li><li><a href="../cyt/escrituraypublicacionacademica/escrituraypublicacionacademica.html">Escritura y publicación académica</a> (curso, 8 cajas)</li></ul></div>
  <div><h5>Caso</h5><ul><li><a href="../cyt/github-innovacion-grd.html">Código abierto y riesgo de desastres</a></li></ul></div></div></div></div>"""

kn_rv.construir(C, S, sys.argv[2])
