"""Resumen visual del artículo «Plataformas» (MR-Web, datascience/plataformas.qmd, KN-REV).

Uso: python construir_plataformas.py <ruta a construir.py de CRC000> <salida.html>
Los textos y cifras resumen el artículo; si el artículo cambia, actualízalos aquí.
Las cifras del embudo (22 578 → 10 388 → 1 203 → 879) son de Samuel y Mietchen (2024), citadas en el artículo.
La posición de cada plataforma en el mapa es una clasificación del autor a partir de las tablas del artículo.
"""
import importlib.util, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]          # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

S = dict(tipo='REV', titulo_articulo='Plataformas', datos='{}',
    h4='Si hay código que ejecutar, publica con Quarto o MyST; si es documentación de software, con un framework web',
    pie='Estado: borrador · fuentes verificadas el 2026-12-06. Pasa el cursor por los puntos y los gráficos.')

S['main_html'] = """<div class="tl" data-i="m" style="grid-column:1/-1"><div class="lb">Mapa de las 16 plataformas</div><div class="tx">Horizontal: cuánto cómputo admiten. Vertical: si nacieron para la ciencia o para documentar software. Pasa el cursor por un punto.</div>
    <div class="fg mainfg" id="rv-mapa" style="height:290px"><svg role="img" aria-label="Mapa de plataformas según cómputo y origen"></svg></div><div class="pn" id="rv-pl"></div></div>
  <div class="tl" data-i="s" style="grid-column:1/-1"><div class="lb">Mapa del artículo</div><div class="tx">Toca una sección para ir a ella.</div>
    <ol class="pn" style="margin:6px 0 0;padding-left:20px;columns:5 150px;column-gap:18px;font-size:12.5px">
      <li><a href="#introducción">Introducción</a></li><li><a href="#fundamentos-conceptuales">Fundamentos</a></li>
      <li><a href="#estado-del-conocimiento">Estado del conocimiento</a></li><li><a href="#perspectivas-en-contraste">Perspectivas</a></li>
      <li><a href="#análisis-comparativo">Análisis comparativo</a></li><li><a href="#síntesis-crítica">Síntesis crítica</a></li>
      <li><a href="#implicaciones-y-uso">Implicaciones y uso</a></li><li><a href="#recursos-y-ruta-de-aprendizaje">Recursos y ruta</a></li>
      <li><a href="#conclusiones">Conclusiones</a></li><li><a href="#referencias">Referencias</a></li></ol></div>"""

S['main_js'] = r"""
/* [nombre, cómputo 0-1, ciencia(1)↔software(0), familia, nota] — clasificación del autor a partir de las tablas */
const PL=[['MyST / JB2',.92,.88,'c','Lee .ipynb, ejecuta kernels de Jupyter; JupyterHub, Binder y Python en el navegador; PDF, JATS, Word'],
 ['Quarto',.97,.76,'c','Jupyter, knitr (R) y Julia; freeze; Binder; HTML, PDF, Word, libros, manuscritos'],
 ['Jupyter Book 1',.8,.66,'c','Sobre Sphinx; el único con botón nativo de Colab; reemplazado por JB2'],
 ['Sphinx + MyST-NB',.72,.56,'c','Ejecuta con MyST-NB y guarda caché; HTML, LaTeX, ePub'],
 ['Curvenote',.84,1,'s','Servicio sobre MyST: artículos, sitios y revistas'],
 ['Quire',.12,.88,'c','Editorial (Getty): web, PDF, EPUB; sin código'],
 ['MkDocs',.42,.46,'c','Ejecuta cuadernos solo con mkdocs-jupyter; Material en fin de vida'],
 ['Read the Docs',.56,.34,'s','Aloja lo que construyen las demás; Community gratis con anuncios'],
 ['Docusaurus',.12,.15,'w','MDX, versiones, idiomas; no lee cuadernos'],
 ['Nextra',.17,.29,'w','Sobre Next.js; ecuaciones nativas; no lee cuadernos'],
 ['Next.js',.07,.01,'w','Framework con servidor o export estático; MDX con @next/mdx'],
 ['Starlight',.22,.22,'w','Sobre Astro, en beta; MDX y Markdoc'],
 ['VitePress',.26,.08,'w','Sobre Vue; Markdown con Vue'],
 ['Hugo',.03,.43,'w','Un solo programa en Go; Markdown'],
 ['Jekyll',.09,.36,'w','Nativo en GitHub Pages; Ruby'],
 ['GitBook / Mintlify',.34,.02,'s','Servicios alojados; PDF solo en planes de pago']];
const FC={c:'#0279b0',w:'#d8572a',s:'#6b3fa0'};
const mpEl=$('rv-mapa');let ms=0;
function drawFlow(){const W=mpEl.clientWidth;if(!W)return;const H=mpEl.clientHeight,l=70,r=8,t=24,b=26,X=v=>l+v*(W-l-r),Y=v=>t+(1-v)*(H-t-b);
  let s=`<rect x="${X(.5)}" y="${t}" width="${X(1)-X(.5)}" height="${Y(.5)-t}" fill="#0279b0" fill-opacity=".07" rx="6"/>`;
  s+=`<line x1="${l}" x2="${W-r}" y1="${H-b}" y2="${H-b}" stroke="${css('--line')}"/><text class="ax" x="${l}" y="${H-8}" style="font-size:10.5px">no ejecuta código</text><text class="ax" x="${W-r}" y="${H-8}" text-anchor="end" style="font-size:10.5px">ejecuta cuadernos →</text>`;
  s+=`<text class="ax" x="${X(1)-4}" y="${Y(.5)-6}" text-anchor="end" style="font-size:10.5px;fill:#0279b0;font-weight:700">ciencia reproducible</text><text class="ax" x="${l-8}" y="${t+8}" text-anchor="end" style="font-size:10.5px">↑ ciencia</text><text class="ax" x="${l-8}" y="${H-b-4}" text-anchor="end" style="font-size:10.5px">↓ software</text>`;
  PL.forEach((p,k)=>{const on=k===ms,x=X(p[1]),y=Y(p[2]);s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${x}" cy="${y}" r="${on?8:6}" fill="${FC[p[3]]}" fill-opacity="${on?1:.8}" stroke="#fff" stroke-width="1.5"/>${W>480||on?`<text x="${x+(p[1]>.7?-10:10)}" y="${y+4}" text-anchor="${p[1]>.7?'end':'start'}" style="font-size:10.5px;${on?'font-weight:800':''}">${esc(p[0])}</text>`:''}</g>`;});
  s+=`<g transform="translate(${l+2},${t-14})"><circle r="4" cx="4" cy="0" fill="${FC.c}"/><text x="12" y="4" style="font-size:10px">científica</text><circle r="4" cx="74" cy="0" fill="${FC.w}"/><text x="82" y="4" style="font-size:10px">web</text><circle r="4" cx="118" cy="0" fill="${FC.s}"/><text x="126" y="4" style="font-size:10px">alojada</text></g>`;
  mpEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(mpEl);
function setPl(k){ms=k;const p=PL[k];$('rv-pl').innerHTML=`<h5>${esc(p[0])}</h5>${esc(p[4])}`;drawFlow();}
mpEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==ms)setPl(+g.dataset.k);});
mpEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPl(+g.dataset.k);});
setPl(0);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Fundamentos',b:'Exploran',t:'pero no explican: uno de cada cuatro cuadernos en GitHub no tenía texto.',n:'Rule et al. (2018). Publicar con narración cierra esa brecha.',s:'doc',a:'fundamentos-conceptuales'},
 {l:'2 · Lo que se sabe',b:'879',t:'de 22 578 cuadernos en Python reprodujeron sus resultados.',n:'Samuel y Mietchen (2024), PubMed Central.',s:'doc',a:'estado-del-conocimiento'},
 {l:'3 · Lo que está en disputa',b:'2 familias',t:'la científica publica el análisis; la web publica un producto.',n:'Sin comparaciones independientes: solo casos de uso.',s:'inf',a:'perspectivas-en-contraste'},
 {l:'4 · Comparación',b:'16',t:'plataformas con 10 criterios, de la documentación oficial.',n:'Ninguna plataforma web lee cuadernos .ipynb.',s:'doc',a:'análisis-comparativo'},
 {l:'5 · El vacío',b:'Sin Colab',t:'nativo en las plataformas vigentes; solo Jupyter Book 1 lo tenía.',n:'El enlace manual a Colab funciona en todas.',s:'inf',a:'síntesis-crítica'},
 {l:'6 · Cómo elegir',b:'Quarto · MyST',t:'si hay código; Docusaurus si es documentación de software.',n:'Guía de decisión y tabla por tarea.',s:'pro',a:'implicaciones-y-uso'}];
"""

S['dr_js'] = r"""
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,c=Math.min(46,(W-30)/4),g=8,x0=(W-c*4-g*3)/2,y0=(H-c)/2-6;let s='';
   for(let k=0;k<4;k++){const q=ease(p*1.8-k*.18),x=x0+k*(c+g),sin=k===3;
     s+=`<g data-t="${sin?'Sin texto: solo código o gráficos':'Con texto explicativo'}" opacity="${q}"><rect x="${x}" y="${y0}" width="${c}" height="${c}" rx="7" fill="${sin?'#d8572a':'#0279b0'}" fill-opacity="${sin?.9:.25}" stroke="${sin?'#d8572a':'#0279b0'}"/><text x="${x+c/2}" y="${y0+c/2+5}" text-anchor="middle" style="font-weight:800;font-size:14px;${sin?'fill:#fff':''}">${sin?'{ }':'Aa'}</text></g>`;}
   return s+`<text class="ax" x="${W/2}" y="${y0+c+20}" text-anchor="middle" style="font-size:10.5px">cuadernos en GitHub (Rule et al., 2018)</text>`;},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,F=[['Python',22578],['Dependencias instalables',10388],['Sin errores',1203],['Mismos resultados',879]],rh=(H-4)/4;let s='';
   F.forEach(([t,v],k)=>{const q=ease(p*1.7-k*.2),w=Math.max(4,W*.62*(v/22578))*q;s+=`<g data-t="${t}: ${fmt(v)} cuadernos"><rect x="0" y="${k*rh+2}" width="${w}" height="${rh-6}" rx="4" fill="${k===3?'#1f6f43':'#0279b0'}" fill-opacity="${k===3?1:.3+k*.15}"/><text x="${w+6}" y="${k*rh+rh/2+3}" style="font-size:11px">${q>.9?fmt(v)+' · '+t:''}</text></g>`;});
   return s;},
 p=>{const f=figs[2],W=f.clientWidth,H=f.clientHeight,A=['MyST','Quarto','Jupyter Book','Sphinx'],B=['Next.js','Nextra','Docusaurus','Starlight','VitePress'],cw=(W-12)/2;let s=ttl('Científicas',0,'start','#0279b0')+ttl('Web',cw+12,'start','#d8572a');
   A.forEach((t,k)=>{const q=ease(p*1.8-k*.12);s+=`<g opacity="${q}" data-t="Ejecuta código y lee cuadernos"><rect x="0" y="${18+k*24}" width="${cw}" height="20" rx="10" fill="#0279b0" fill-opacity=".85"/><text x="${cw/2}" y="${32+k*24}" text-anchor="middle" style="font-size:11px;fill:#fff;font-weight:700">${t}</text></g>`;});
   B.forEach((t,k)=>{const q=ease(p*1.8-k*.12-.2);s+=`<g opacity="${q}" data-t="MDX, búsqueda, idiomas; no ejecuta código"><rect x="${cw+12}" y="${18+k*19}" width="${cw}" height="16" rx="8" fill="#d8572a" fill-opacity=".2" stroke="#d8572a"/><text x="${cw+12+cw/2}" y="${30+k*19}" text-anchor="middle" style="font-size:10.5px">${t}</text></g>`;});
   return s;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,Rw=[['MyST',1,1,1],['Quarto',1,1,1],['MkDocs',.5,.5,0],['Docusaurus',0,0,0],['Nextra',0,0,0]],Cn=['Ejecuta','.ipynb','Binder/Hub'],l=74,cw=(W-l)/3,rh=(H-18)/Rw.length;let s='';
   Cn.forEach((c,j)=>s+=`<text class="ax" x="${l+cw*j+cw/2}" y="10" text-anchor="middle" style="font-size:10.5px">${c}</text>`);
   Rw.forEach((r,i)=>{s+=`<text x="${l-6}" y="${18+i*rh+rh/2+4}" text-anchor="end" style="font-size:11px">${r[0]}</text>`;
     [1,2,3].forEach((j,n)=>{const v=r[j],q=ease(p*1.8-i*.1-n*.06),R=Math.min(rh,cw)*.32*q;s+=`<g data-t="${r[0]} · ${Cn[n]}: ${v===1?'sí':v?'con complemento':'no'}"><circle cx="${l+cw*n+cw/2}" cy="${18+i*rh+rh/2}" r="${R}" fill="${v===1?'#1f6f43':v?'#f39a4c':css('--line')}"/></g>`;});});
   return s;},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,Rw=[['Jupyter Book 1','Colab, Binder, JupyterHub',1],['MyST / JB2','JupyterHub, Binder, navegador',0],['Quarto','Binder',0],['Frameworks web','ninguno',0]],rh=(H-4)/4;let s='';
   Rw.forEach(([t,d,c],k)=>{const q=ease(p*1.8-k*.18),y=k*rh;s+=`<g opacity="${q}" data-t="${t}: ${d}"><rect x="0" y="${y+2}" width="${W}" height="${rh-6}" rx="6" fill="${c?'#1f6f43':css('--panel')}" fill-opacity="${c?.9:1}"/><text x="10" y="${y+rh/2+3}" style="font-size:11.5px;font-weight:700;${c?'fill:#fff':''}">${t}</text><text x="${W-10}" y="${y+rh/2+3}" text-anchor="end" style="font-size:11px;${c?'fill:#fff':''}">${c?'Colab ✓':'Colab ✗'}</text></g>`;});
   return s;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,D=[['Cuadernos de Python','MyST'],['Análisis en R','Quarto'],['Artículo para revista','MyST o Quarto'],['Software','Docusaurus']],rh=(H-4)/4;let s='';
   D.forEach(([a,b],k)=>{const q=ease(p*1.8-k*.18),y=k*rh;s+=`<g opacity="${q}" data-t="${a} → ${b}"><text x="0" y="${y+rh/2+3}" style="font-size:11.5px">${a}</text><text x="${W*.58}" y="${y+rh/2+3}" class="ax">→</text><rect x="${W*.64}" y="${y+3}" width="${W*.36}" height="${rh-8}" rx="${(rh-8)/2}" fill="#6b3fa0" fill-opacity=".85"/><text x="${W*.82}" y="${y+rh/2+3}" text-anchor="middle" style="font-size:11px;fill:#fff;font-weight:700">${b}</text></g>`;});
   return s;}];
"""

S['accion_html'] = """<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Por dónde empezar</div>
  <div class="cols"><div><h5>Empieza aquí</h5><ul><li><a href="https://doi.org/10.1371/journal.pcbi.1007007">Rule et al. (2019): diez reglas para compartir cuadernos</a></li><li><a href="https://quarto.org/docs/guide/">Quarto Guide</a></li><li><a href="https://mystmd.org/guide">MyST Markdown Guide</a></li></ul></div>
  <div><h5>Ruta de aprendizaje</h5><ul><li>1 · Por qué publicar código no basta</li><li>2 · Publica una página de prueba</li><li>3 · Publicación continua y manuscritos</li><li>4 · Ejecución, Binder y Colab</li><li>5 · Consulta las tablas</li></ul></div>
  <div><h5>Abrir un cuaderno en Colab</h5><pre>colab.research.google.com/github/
  &lt;usuario&gt;/&lt;repositorio&gt;/blob/
  &lt;rama&gt;/&lt;ruta&gt;.ipynb</pre><a class="ir" href="#recursos-y-ruta-de-aprendizaje">Ver todos los recursos →</a></div></div></div></div>"""

S['css'] = "#rv .pn ol a{text-decoration:none}#rv .ac .cols a{overflow-wrap:anywhere}"

kn_rv.construir(C, S, sys.argv[2])
