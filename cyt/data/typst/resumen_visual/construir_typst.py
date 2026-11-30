"""Resumen visual del artículo «Typst» (MR-Web, cyt/escrituraypublicacionacademica/typst.qmd, KN-MTH).

Uso: python construir_typst.py <ruta a construir.py de CRC000> <salida.html>
Los textos resumen el artículo; si el artículo cambia, actualízalos aquí.
"""
import importlib.util, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]          # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

S = dict(tipo='MTH', titulo_articulo='Typst', datos='{}',
    h4='Typst da la calidad tipográfica de LaTeX con una sintaxis simple y compilación inmediata',
    pie='Pasos e ideas centrales del artículo. Ejemplos compilados con Typst 0.15.0; enlaces revisados el 29/11/2026.')

S['kp_js'] = "const KP=[[7,'pasos, del entorno a la automatización'],[3,'ejemplos compilados con Typst 0.15.0'],[34,'enlaces revisados, todos activos'],[3,'formas de usarlo: web, línea de comandos y editor']];"

S['main_html'] = """<div class="tl" data-i="m"><div class="lb">Los siete pasos</div><div class="tx">Pasa el cursor o toca un paso para ver qué entra y qué sale.</div>
    <div class="fg mainfg" id="crcd-flow"><svg></svg></div><div class="pn" id="crcd-paso"></div></div>
  <div class="tl" data-i="f"><div class="lb">Typst frente a LaTeX</div><div class="tx">Toca un aspecto.</div>
    <div class="sg" role="group" aria-label="Aspecto" id="crcd-asp"></div><div class="pn" id="crcd-cmp"></div></div>"""

S['css'] = """#crcd #crcd-flow{height:118px}
#crcd .cmp{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}
#crcd .cmp div{border-radius:8px;padding:8px 10px;font-size:12.8px;line-height:1.35}
#crcd .cmp .ty{background:#e6f3f9;border:1px solid #0279b0}
#crcd .cmp .la{background:var(--panel);border:1px solid var(--line)}
#crcd .cmp b{display:block;font-size:11.5px;margin-bottom:3px}
body.quarto-dark #crcd .cmp .ty{background:#123a52}"""

S['main_js'] = r"""
const PS=[['Entorno','Elegir el entorno','Si se trabaja solo o en equipo, en línea o local','Aplicación web, CLI o editor con Tinymist','Entorno listo'],
 ['Documento','Crear el documento','El contenido','Escribir el archivo .typ en marcado','Primer PDF'],
 ['Estilo','Configurar el estilo','Requisitos de formato','Reglas set (página, texto, numeración)','Formato consistente'],
 ['Plantilla','Aplicar una plantilla','Plantilla de Typst Universe o propia','#import y #show: plantilla.with(...)','Documento con el formato de la plantilla'],
 ['Bibliografía','Agregar bibliografía','Archivo .bib o .yml','@clave en el texto y #bibliography(...) con un estilo CSL','Citas y lista de referencias'],
 ['Compilar','Compilar y revisar','Documento completo','typst compile o typst watch, vista previa en el editor','PDF final'],
 ['Automatizar','Automatizar (opcional)','Datos en CSV o JSON, Quarto o GitHub Actions','Bucles sobre los datos, format: typst en Quarto','Documentos por lote o integrados']];
const flEl=$('crcd-flow');let sel=0;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=PS.length,dx=(W-40)/(n-1),y=H*.42,X=k=>20+k*dx;
  let s=`<line x1="${X(0)}" x2="${X(n-1)}" y1="${y}" y2="${y}" class="ed"/><circle class="dt" r="4" fill="#d8572a"><animateMotion dur="7s" repeatCount="indefinite" path="M${X(0)} ${y}L${X(n-1)} ${y}"/></circle>`;
  PS.forEach((p,k)=>{const on=k===sel,c=k===6?'#8a93a6':'#0279b0';s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${X(k)}" cy="${y}" r="${on?16:13}" fill="${on?c:css('--bg')}" stroke="${c}" stroke-width="2" ${k===6?'stroke-dasharray="3 2"':''}/><text x="${X(k)}" y="${y+4.5}" text-anchor="middle" style="font-weight:800;font-size:13px;fill:${on?'#fff':c}">${k+1}</text><text x="${X(k)}" y="${y+34}" text-anchor="middle" style="font-size:${dx<52?9.5:10.5}px">${p[0]}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setPaso(k){sel=k;const p=PS[k];$('crcd-paso').innerHTML=`<h5>${k+1}. ${p[1]}</h5><div class="io"><b>Entra</b><span>${esc(p[2])}</span><b>Se hace</b><span>${esc(p[3])}</span><b>Sale</b><span>${esc(p[4])}</span></div>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPaso(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setPaso(+g.dataset.k);});
setPaso(0);
const AS=[['Arranque','Un archivo .typ vacío ya es un documento válido; no hay preámbulo obligatorio','Requiere clase de documento y paquetes'],
 ['Sintaxis','Ligera, parecida a Markdown: <code>= Título</code>, <code>*negrita*</code>, <code>_cursiva_</code>','Comandos y entornos: <code>\\section{}</code>, <code>\\textbf{}</code>'],
 ['Compilación','Milisegundos, con vista previa mientras se escribe','Segundos o más, con varias pasadas'],
 ['Errores','Mensajes claros, a menudo con sugerencias','Mensajes largos y difíciles de interpretar'],
 ['Programación','Lenguaje de scripting integrado y coherente','Macros de TeX'],
 ['Paquetes','Se descargan al usarlos y se guardan en caché','Distribuciones grandes (TeX Live, MiKTeX)'],
 ['Plantillas','Funciones: <code>#show: plantilla.with(...)</code>','Clases y archivos .sty']];
$('crcd-asp').innerHTML=AS.map((a,k)=>`<button data-a="${k}" aria-pressed="${k===1}">${a[0]}</button>`).join('');
function setAsp(k){R.querySelectorAll('#crcd-asp button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.a===k));$('crcd-cmp').innerHTML=`<div class="cmp"><div class="ty"><b>Typst</b>${AS[k][1]}</div><div class="la"><b>LaTeX</b>${AS[k][2]}</div></div>`;}
R.querySelectorAll('#crcd-asp button').forEach(b=>b.addEventListener('click',()=>setAsp(+b.dataset.a)));setAsp(1);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Qué es',b:'Apache-2.0',t:'compilador de código abierto escrito en Rust; genera PDF, imágenes y, en versión preliminar, sitios web.',n:'Una alternativa moderna a LaTeX.',s:'doc',a:'fundamentos-conceptuales'},
 {l:'2 · El lenguaje',b:'3 modos',t:'marcado, matemáticas y código en el mismo archivo; set y show controlan el formato.',n:'El código empieza con #.',s:'doc',a:'fundamentos-conceptuales'},
 {l:'3 · Tutorial',b:'0.15.0',t:'versión de Typst con la que se compilaron los tres ejemplos del artículo.',n:'Primer documento, plantilla con bibliografía e informe por lote.',s:'doc',a:'tutorial-aplicado'},
 {l:'4 · Alternativas',b:'4 opciones',t:'Typst, LaTeX, Word o Quarto con Typst: cada una conviene en un caso distinto.',n:'Quarto genera PDF con Typst con format: typst.',s:'doc',a:'variantes-y-alternativas'},
 {l:'5 · Errores frecuentes',b:'4 errores',t:'olvidar el #, copiar versiones viejas de paquetes, usar fuentes no instaladas y no confirmar la plantilla de la revista.',n:'Vienen de la experiencia de uso.',s:'pro',a:'limitaciones-y-errores-frecuentes'},
 {l:'6 · Cuándo usarlo',b:'Úselo',t:'en documentos nuevos que controla de principio a fin; mantenga LaTeX o Word si la revista lo exige.',n:'Recomendación del artículo.',s:'pro',a:'aplicaciones'}];
"""

S['dr_js'] = r"""
const box=(x,y,w,h,t,c,tt,o=1,fs=12)=>`<g data-t="${esc(tt||t)}" opacity="${o}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="7" fill="${c}"/><text x="${x+w/2}" y="${y+h/2+4.5}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:${fs}px">${t}</text></g>`;
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,w=(W-40)/3,q=k=>ease(p*1.8-k*.25);let s=box(0,H/2-20,w,40,'.typ','#14213d','Archivo de texto',q(0))+box(w+20,H/2-20,w,40,'Compilador','#0279b0','Compilador en Rust (Apache-2.0)',q(1));
   ['PDF','Imágenes','Web (preliminar)'].forEach((t,k)=>{s+=box(2*w+40,6+k*(H-12)/3,w,(H-12)/3-6,t,k===2?'#8a93a6':'#d8572a',t,q(2+k*.3),11);});
   return s+(p>.8?`<text x="${w+10}" y="${H/2+4}" text-anchor="middle" style="font-weight:800">→</text><text x="${2*w+30}" y="${H/2+4}" text-anchor="middle" style="font-weight:800">→</text>`:'');},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,M=[['Marcado','= Título  *negrita*','#0279b0'],['Matemáticas','$ sum_(k=1)^n k $','#6b3fa0'],['Código','#set text(lang: "es")','#d8572a']],rh=(H-8)/3;
   return M.map(([t,e,c],k)=>`<g opacity="${ease(p*1.8-k*.25)}" data-t="${t}: ${esc(e)}"><rect x="0" y="${k*(rh+4)}" width="${W}" height="${rh}" rx="7" fill="${css('--panel')}" stroke="${c}"/><rect x="0" y="${k*(rh+4)}" width="6" height="${rh}" rx="2" fill="${c}"/><text x="14" y="${k*(rh+4)+rh/2+4}" style="font-weight:800;font-size:12px;fill:${c}">${t}</text><text x="${W-8}" y="${k*(rh+4)+rh/2+4}" text-anchor="end" style="font-family:monospace;font-size:11px">${esc(e)}</text></g>`).join('');},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,E=[['primer.typ','Primer documento'],['plantilla.typ','Plantilla IEEE y bibliografía'],['lote.typ','Informe por lote desde CSV']],w=(W-16)/3;
   return E.map(([a,t],k)=>{const q=ease(p*1.8-k*.25),x=k*(w+8);return `<g opacity="${q}" data-t="${t}: compila con Typst 0.15.0"><rect x="${x}" y="8" width="${w}" height="${H-16}" rx="6" fill="${css('--bg')}" stroke="${css('--line')}"/>${[0,1,2,3,4].map(i=>`<rect x="${x+10}" y="${26+i*12}" width="${(w-20)*(i===0?.6:i%2?.9:.75)}" height="5" rx="2" fill="${i===0?'#14213d':css('--line')}"/>`).join('')}<text x="${x+w/2}" y="${H-24}" text-anchor="middle" style="font-size:10.5px;font-family:monospace">${a}</text><text x="${x+w-12}" y="24" text-anchor="end" style="font-size:14px;fill:#1f6f43;font-weight:800">✓</text></g>`;}).join('');},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,O=[['Typst','Documentos nuevos que se controlan de principio a fin','#0279b0'],['LaTeX','Cuando la revista o los coautores lo exigen','#14213d'],['Word','Coautoría y plantillas institucionales','#8a93a6'],['Quarto + Typst','Informes reproducibles con código y datos','#d8572a']],w=(W-8)/2,h=(H-8)/2;
   return O.map(([t,d,c],k)=>box((k%2)*(w+8),Math.floor(k/2)*(h+8),w,h,t,c,`${t}: ${d}`,ease(p*1.8-k*.18),13)).join('');},
 p=>{const f=figs[4],W=f.clientWidth,L=['Olvidar el # al pasar al código','Copiar versiones viejas de paquetes','Usar fuentes no instaladas','No confirmar la plantilla de la revista'];
   return L.map((t,k)=>`<g opacity="${ease(p*1.8-k*.14)}" data-t="${t}"><rect x="0" y="${k*27}" width="${W}" height="23" rx="4" fill="${css('--panel')}"/><text x="8" y="${k*27+16}" style="font-size:11.5px">${k+1}. ${t}</text></g>`).join('');},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,w=(W-10)/2,q=k=>ease(p*1.8-k*.3);
   return `<g opacity="${q(0)}" data-t="Tesis, informes, apuntes, currículos, presentaciones o informes por lote"><rect x="0" y="0" width="${w}" height="${H}" rx="8" fill="#1f6f43" fill-opacity=".14" stroke="#1f6f43"/><text x="${w/2}" y="22" text-anchor="middle" style="font-weight:800;fill:#1f6f43">Typst</text><foreignObject x="8" y="30" width="${w-16}" height="${H-34}"><div xmlns="http://www.w3.org/1999/xhtml" style="font-size:11.5px;line-height:1.3">Tesis, informes, apuntes, currículos, presentaciones, informes por lote</div></foreignObject></g>`+
     `<g opacity="${q(1)}" data-t="Cuando una revista, editorial o coautores exigen sus plantillas"><rect x="${w+10}" y="0" width="${w}" height="${H}" rx="8" fill="${css('--panel')}" stroke="${css('--line')}"/><text x="${w*1.5+10}" y="22" text-anchor="middle" style="font-weight:800">LaTeX o Word</text><foreignObject x="${w+18}" y="30" width="${w-16}" height="${H-34}"><div xmlns="http://www.w3.org/1999/xhtml" style="font-size:11.5px;line-height:1.3">Si la revista, la editorial o los coautores exigen sus plantillas</div></foreignObject></g>`;}];
"""

CMD = """# macOS
brew install typst

# compilar y recompilar al guardar
typst compile articulo.typ
typst watch articulo.typ"""

S['accion_html'] = f"""<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Pruébalo</div>
  <div class="cols"><div><h5>Sin instalar nada</h5><ul><li>Escribe en <a href="https://typst.app/">typst.app</a> con vista previa en vivo.</li><li>Sigue el <a href="https://typst.app/docs/tutorial/">tutorial oficial</a>.</li></ul></div>
  <div style="grid-column:span 2"><h5>En tu equipo</h5><pre id="crcd-tpl">{CMD}</pre><button class="ctl btn" id="crcd-copy">Copiar comandos</button> <a class="ir" href="#tutorial-aplicado">Ver los ejemplos →</a></div></div></div></div>"""
S['accion_js'] = r"""
const cb=$('crcd-copy');cb.addEventListener('click',()=>{const t=$('crcd-tpl').textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{cb.textContent='Copiados';setTimeout(()=>cb.textContent='Copiar comandos',1800);}).catch(()=>{cb.textContent='Selecciona y copia';});});
"""
S['css'] += "#rv .ac .cols>div[style]{min-width:0}@media(max-width:620px){#rv .ac .cols>div[style]{grid-column:auto!important}}"

kn_rv.construir(C, S, sys.argv[2])
