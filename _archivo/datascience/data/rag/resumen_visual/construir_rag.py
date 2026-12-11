"""Resumen visual del artículo «Base de datos RAG» (MR-Web, datascience/base-datos-rag.qmd, KN-MTH).

Uso: python construir_rag.py <ruta a construir.py de CRC000> <salida.html>
Las cifras de la evaluación se leen de ../tutorial/resultados_2026-11-30.txt; los demás textos
resumen el artículo: si el artículo cambia, actualízalos aquí.
"""
import importlib.util, json, re, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]          # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

# Resultados de la evaluación del tutorial (paso 7), leídos del archivo que genera rag_evaluar.py
txt = (AQUI.parent / 'tutorial' / 'resultados_2026-11-30.txt').read_text(encoding='utf-8')
res = {}
for bloque in re.split(r'^## ', txt, flags=re.M)[1:]:
    cab = bloque.splitlines()[0]
    m = re.search(r'acierto@5 = (\d+)/(\d+) \((\d+) %\)', bloque)
    res[cab.strip()] = int(m.group(3))
EV = [['Léxica, solo español', res['preguntas_es.csv · lexico']],
      ['Léxica, español + inglés', res['preguntas_bilingue.csv · lexico']],
      ['Vectorial, solo español', res['preguntas_es.csv · vectorial']],
      ['Híbrida, solo español', res['preguntas_es.csv · hibrido']]]
assert [v for _, v in EV] == [42, 100, 100, 83], EV

S = dict(tipo='MTH', titulo_articulo='Base de datos RAG', datos=json.dumps({'ev': EV}, ensure_ascii=False),
    h4='Indexa con archivo y página, mide con preguntas propias y decide el índice con datos',
    pie='Pasos, resultados del tutorial (30/11/2026) y evidencia del artículo. Paso 6b sin ejecutar.')

S['main_html'] = """<div class="tl" data-i="m"><div class="lb">Los siete pasos</div><div class="tx">Pasa el cursor o toca un paso para ver qué entra y qué sale.</div>
    <div class="fg mainfg" id="crcd-flow"><svg></svg></div><div class="pn" id="crcd-paso"></div></div>
  <div class="tl" data-i="f"><div class="lb">¿Qué índice usar?</div><div class="tx">Toca una variante.</div>
    <div class="sg" role="group" aria-label="Variante" id="crcd-asp"></div><div class="pn" id="crcd-cmp"></div></div>"""

S['css'] = """#crcd #crcd-flow{height:118px}
#crcd .cmp{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}
#crcd .cmp div{border-radius:8px;padding:8px 10px;font-size:12.8px;line-height:1.35}
#crcd .cmp .ty{background:#e6f3f9;border:1px solid #0279b0}
#crcd .cmp .la{background:var(--panel);border:1px solid var(--line)}
#crcd .cmp b{display:block;font-size:11.5px;margin-bottom:3px}
body.quarto-dark #crcd .cmp .ty{background:#123a52}"""

S['main_js'] = r"""
const PS=[['Preguntas','Objetivo y preguntas de prueba','Usos previstos de la base','Escribir de 10 a 30 preguntas con documento y página de la respuesta','preguntas.csv'],
 ['Inventario','Inventario del corpus','Carpetas de PDF y hoja de metadatos','Huella SHA-256, copias, DOI e ID de la hoja','Tabla documentos'],
 ['Extracción','Extracción y OCR','PDF','pdftotext página por página; OCR a los escaneados','Texto por página'],
 ['Fragmentos','Fragmentación con archivo y página','Texto por página','Limpiar y partir en 150 a 500 palabras con solape','Tabla fragmentos'],
 ['Índice','Índice','Fragmentos','FTS5 (BM25) y, si hace falta, embeddings','Índices'],
 ['Respuesta','Recuperación y respuesta con cita','Pregunta e índices','Recuperar k fragmentos y pedir respuesta solo con ellos','Respuesta con archivo y página'],
 ['Evaluación','Evaluación y mantenimiento','preguntas.csv e índices','Acierto@k y MRR; indexar solo lo nuevo','Informe de evaluación']];
const flEl=$('crcd-flow');let sel=0;
function drawFlow(){const W=flEl.clientWidth;if(!W)return;const H=flEl.clientHeight,n=PS.length,dx=(W-40)/(n-1),y=H*.42,X=k=>20+k*dx;
  let s=`<line x1="${X(0)}" x2="${X(n-1)}" y1="${y}" y2="${y}" class="ed"/><circle class="dt" r="4" fill="#d8572a"><animateMotion dur="7s" repeatCount="indefinite" path="M${X(0)} ${y}L${X(n-1)} ${y}"/></circle>`;
  PS.forEach((p,k)=>{const on=k===sel,c=(k===0||k===6)?'#6b3fa0':'#0279b0';s+=`<g data-k="${k}" style="cursor:pointer"><circle cx="${X(k)}" cy="${y}" r="${on?16:13}" fill="${on?c:css('--bg')}" stroke="${c}" stroke-width="2"/><text x="${X(k)}" y="${y+4.5}" text-anchor="middle" style="font-weight:800;font-size:13px;fill:${on?'#fff':c}">${k+1}</text><text x="${X(k)}" y="${y+(dx<70&&k%2?50:34)}" text-anchor="middle" style="font-size:${dx<70?9.5:10.5}px">${p[0]}</text></g>`;});
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
function setPaso(k){sel=k;const p=PS[k];$('crcd-paso').innerHTML=`<h5>${k+1}. ${p[1]}</h5><div class="io"><b>Entra</b><span>${esc(p[2])}</span><b>Se hace</b><span>${esc(p[3])}</span><b>Sale</b><span>${esc(p[4])}</span></div>`;drawFlow();}
flEl.addEventListener('click',e=>{const g=e.target.closest('g[data-k]');if(g)setPaso(+g.dataset.k);});
flEl.addEventListener('mousemove',e=>{const g=e.target.closest('g[data-k]');if(g&&+g.dataset.k!==sel)setPaso(+g.dataset.k);});
setPaso(0);
const AS=[['Léxica','Un solo idioma; nombres, siglas y cifras exactas; explicar por qué salió un resultado','No entiende sinónimos ni otros idiomas'],
 ['Vectorial','Preguntas en lenguaje natural; corpus en varios idiomas','Pierde precisión en términos exactos; depende del modelo elegido'],
 ['Híbrida','Cuando la medición muestra que cada búsqueda acierta en preguntas distintas','Si una búsqueda falla mucho, añade ruido'],
 ['Grafo','Preguntas sobre el corpus entero: temas y relaciones','Costo alto y errores de extracción que se propagan'],
 ['Sin base','Menos de ~500 páginas: ponerlas en el contexto o usar una herramienta lista','Costo por pregunta y peor uso del medio de un contexto largo']];
$('crcd-asp').innerHTML=AS.map((a,k)=>`<button data-a="${k}" aria-pressed="${k===0}">${a[0]}</button>`).join('');
function setAsp(k){R.querySelectorAll('#crcd-asp button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.a===k));$('crcd-cmp').innerHTML=`<div class="cmp"><div class="ty"><b>Cuándo conviene</b>${AS[k][1]}</div><div class="la"><b>Riesgo principal</b>${AS[k][2]}</div></div>`;}
R.querySelectorAll('#crcd-asp button').forEach(b=>b.addEventListener('click',()=>setAsp(+b.dataset.a)));setAsp(0);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · Cita trazable',b:'archivo + página',t:'sin origen, el fragmento sirve para conversar, no para verificar.',n:'La decisión de diseño más importante.',s:'pro',a:'fundamentos-conceptuales'},
 {l:'2 · Siete pasos',b:'7 pasos',t:'de las preguntas de prueba a la evaluación y el mantenimiento.',n:'Pasos 2 a 6 según Gao et al. (2023).',s:'pro',a:'el-método-paso-a-paso'},
 {l:'3 · El idioma decide',b:'42 % → 100 %',t:'con consultas bilingües o embeddings acertaron todas las preguntas.',n:'12 preguntas, tres PDF abiertos.',s:'doc',a:'tutorial-aplicado'},
 {l:'4 · Híbrida no siempre gana',b:'83 %',t:'si BM25 falla, la fusión añade ruido: hay que medir.',n:'Vectorial sola: 100 %.',s:'inf',a:'variantes-y-alternativas'},
 {l:'5 · RAG sigue alucinando',b:'17 % a 33 %',t:'herramientas RAG comerciales alucinaron; lee siempre el fragmento citado.',n:'Magesh et al. (2025).',s:'doc',a:'limitaciones-y-errores-frecuentes'},
 {l:'6 · RAG-GRD',b:'635 documentos',t:'18 733 fragmentos; acierto@5 entre 64 % y 85 %.',n:'Búsqueda léxica bilingüe, sin embeddings.',s:'rep',a:'aplicaciones'}];
"""

S['dr_js'] = r"""
const box=(x,y,w,h,t,c,tt,o=1,fs=12)=>`<g data-t="${esc(tt||t)}" opacity="${o}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="7" fill="${c}"/><text x="${x+w/2}" y="${y+h/2+4.5}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:${fs}px">${t}</text></g>`;
const hb=(f,p,L,cols)=>{const W=f.clientWidth,H=f.clientHeight,n=L.length,rh=(H-4)/n,lw=Math.min(150,W*.45);
  return L.map(([t,v],k)=>{const q=ease(p*1.6-k*.15),y=k*rh;return `<g data-t="${esc(t)}: ${v} %"><text x="0" y="${y+rh/2+4}" style="font-size:11px">${t}</text><rect x="${lw}" y="${y+3}" width="${W-lw-36}" height="${rh-8}" rx="3" fill="${css('--panel')}"/><rect x="${lw}" y="${y+3}" width="${(W-lw-36)*v/100*q}" height="${rh-8}" rx="3" fill="${cols[k]}"/><text x="${W-2}" y="${y+rh/2+4}" text-anchor="end" style="font-weight:800;font-size:11.5px">${Math.round(v*q)} %</text></g>`;}).join('');};
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,w=(W-30)/3,q=k=>ease(p*1.8-k*.3);
   return box(0,H/2-24,w,48,'Fragmento','#0279b0','Texto de 150 a 500 palabras',q(0))+box(w+15,8,w,(H-24)/2,'archivo','#14213d','sendai_es.pdf',q(1),11)+box(w+15,H/2+4,w,(H-24)/2,'página','#14213d','p. 12',q(1.3),11)+box(2*w+30,H/2-24,w,48,'Cita','#1f6f43','Se abre el PDF en la página exacta',q(2))+(p>.8?`<text x="${w+7}" y="${H/2+4}" text-anchor="middle" style="font-weight:800">→</text><text x="${2*w+22}" y="${H/2+4}" text-anchor="middle" style="font-weight:800">→</text>`:'');},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,w=(W-6*4)/7;
   return PS.map((s,k)=>{const c=(k===0||k===6)?'#6b3fa0':'#0279b0',x=k*(w+4);return `<g opacity="${ease(p*2-k*.15)}" data-t="${k+1}. ${esc(s[1])}"><rect x="${x}" y="${H/2-22}" width="${w}" height="44" rx="6" fill="${c}"/><text x="${x+w/2}" y="${H/2+5}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:14px">${k+1}</text></g>`;}).join('');},
 p=>hb(figs[2],p,D.ev.slice(0,3),['#9e1f1a','#1f6f43','#1f6f43']),
 p=>hb(figs[3],p,[D.ev[2],D.ev[3]],['#1f6f43','#f39a4c']),
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,lo=17,hi=33,x=v=>8+(W-16)*v/50,q=ease(p);
   let s=`<rect x="8" y="${H/2-10}" width="${W-16}" height="20" rx="4" fill="${css('--panel')}"/><rect x="${x(lo)}" y="${H/2-10}" width="${(x(hi)-x(lo))*q}" height="20" rx="4" fill="#d8572a" data-t="Alucinaron entre el 17 % y el 33 % de las veces"/>`;
   [0,10,20,30,40,50].forEach(v=>s+=`<text x="${x(v)}" y="${H/2+30}" text-anchor="middle" style="font-size:10px">${v} %</text>`);
   return s+`<text x="${(x(lo)+x(hi))/2}" y="${H/2-16}" text-anchor="middle" style="font-size:11px;font-weight:800">17 % a 33 % de las veces</text>`;},
 p=>hb(figs[5],p,[['Tanda 1',85],['Tanda 2',69],['Tanda 3',64],['Tanda 5',80]],['#8a93a6','#0279b0','#0279b0','#0279b0'])];
"""

CMD = """python rag_indexar.py corpus rag.db
python rag_buscar.py rag.db "metas mundiales mortalidad"
python rag_vectorial.py rag.db
python rag_evaluar.py rag.db preguntas_es.csv --modo hibrido"""

S['accion_html'] = f"""<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Pruébalo</div>
  <div class="cols"><div><h5>Lo que necesitas</h5><ul><li>Python 3.10+ y SQLite con FTS5.</li><li><code>pdftotext</code> de poppler.</li><li>Opcional: <code>pip install fastembed numpy</code>.</li></ul></div>
  <div style="grid-column:span 2"><h5>En tu equipo</h5><pre id="crcd-tpl">{CMD}</pre><button class="ctl btn" id="crcd-copy">Copiar comandos</button> <a class="ir" href="#tutorial-aplicado">Ver el tutorial →</a></div></div></div></div>"""
S['accion_js'] = r"""
const cb=$('crcd-copy');cb.addEventListener('click',()=>{const t=$('crcd-tpl').textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{cb.textContent='Copiados';setTimeout(()=>cb.textContent='Copiar comandos',1800);}).catch(()=>{cb.textContent='Selecciona y copia';});});
"""
S['css'] += "#rv .ac .cols>div[style]{min-width:0}@media(max-width:620px){#rv .ac .cols>div[style]{grid-column:auto!important}}"

kn_rv.construir(C, S, sys.argv[2])
