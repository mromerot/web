"""Resumen visual del curso «Escritura y publicación académica» (MR-Web, KN-MTH · curso).

El contenido del curso no se modifica: los módulos, los conteos y los mandamientos se leen del propio .qmd,
y el estado de los enlaces sale del informe cyt/data/escritura/enlaces_AAAA-MM-DD.tsv.
Uso: python construir_escritura.py <ruta a construir.py de CRC000> <salida.html>
"""
import importlib.util, json, re, sys, unicodedata
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]                                   # MR-Web
sys.path.insert(0, str(RAIZ / '_resumen-visual'))
import kn_rv

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

Q = (RAIZ / 'cyt/escrituraypublicacionacademica/escrituraypublicacionacademica.qmd').read_text(encoding='utf-8')
cuerpo = re.sub(r'```.*?```', '', Q, flags=re.S)
limpio = lambda h: re.sub(r'[*_]', '', h).strip()
modulos = [limpio(h) for h in re.findall(r'^# (.+)$', cuerpo, re.M)]

def ancla(t):  # identificador automático de Pandoc
    t = re.sub(r'[^\w\s.-]', '', t.lower())
    t = re.sub(r'\s+', '-', t.strip())
    return re.sub(r'^[^a-záéíóúñü]+', '', t)

n_mod = len(modulos)
n_url = len(set(re.findall(r'https?://[^ )>"]+', Q)))
n_vid = Q.count('{{< video')
inf = sorted((RAIZ / 'cyt/data/escritura').glob('enlaces_*.tsv'))[-1]
filas = [l.split('\t') for l in inf.read_text(encoding='utf-8').splitlines()[1:]]
cod = Counter(f[0] for f in filas)
n_ok, n_404, n_sin = sum(v for k, v in cod.items() if k.isdigit() and 200 <= int(k) < 400), cod.get('404', 0), cod.get('0', 0)
n_url = len(filas)   # mismo conteo que el informe de revisar_enlaces.py
fecha = re.search(r'enlaces_(\d{4})-(\d{2})-(\d{2})', inf.name).groups()
mand = re.search(r'Mandamientos de la escritura académica.*?\n(.*?)\n\s*:::', Q, re.S).group(1)
mand = list(dict.fromkeys(re.sub(r'^\s*-\s*', '', l).strip() for l in mand.splitlines() if l.strip().startswith('-')))

BLOQUES = [('Leer y escribir bien', '#0279b0', ['Lectura y videos de introducción al tema', 'La oración', 'El párrafo', 'El estilo científico']),
           ('Trabajar con la literatura', '#1f6f43', ['Herramientas', 'Dónde está la información científica', 'Bibliometría', 'Revisión y síntesis de eviencia', 'Traducción y Mooc´s']),
           ('Escribir el artículo', '#d8572a', ['Título', 'Resumen', 'Autoria', 'Introducción', 'Métodos', 'Resultados. Figuras y Tablas', 'Discusión, Conclusiones', 'Agradecimientos']),
           ('Publicar y comunicar', '#6b3fa0', ['Selección de revista para publicación', 'Envío del artículo', 'Revisión por pares', 'Post-publicación y divulgación', 'Ética en la publicación', 'El papel del editor y procesos editoriales', 'Nuevas formas de publicación de libros', 'Diapositivas, pósters y presentaciones', 'Otros temas en publicación académica', 'Otras lecturas y videos'])]
asignados = [m for _, _, ms in BLOQUES for m in ms]
assert sorted(asignados) == sorted(modulos), set(modulos) ^ set(asignados)
corto = {'Lectura y videos de introducción al tema': 'Introducción al curso', 'Revisión y síntesis de eviencia': 'Revisión y síntesis de evidencia',
         'Traducción y Mooc´s': 'Traducción y MOOC', 'Autoria': 'Autoría', 'Resultados. Figuras y Tablas': 'Resultados, figuras y tablas',
         'Discusión, Conclusiones': 'Discusión y conclusiones', 'Selección de revista para publicación': 'Selección de revista',
         'El papel del editor y procesos editoriales': 'El papel del editor', 'Nuevas formas de publicación de libros': 'Publicar libros',
         'Diapositivas, pósters y presentaciones': 'Diapositivas y pósters', 'Otros temas en publicación académica': 'Otros temas',
         'Post-publicación y divulgación': 'Después de publicar'}
D = dict(bl=[[n, c, [[corto.get(m, m), ancla(m)] for m in ms]] for n, c, ms in BLOQUES], mand=mand)
print(f'{n_mod} módulos · {n_url} enlaces · {n_vid} videos · {len(mand)} mandamientos · enlaces {fecha}: {n_ok} responden, {n_404} con 404, {n_sin} sin respuesta')

S = dict(tipo='MTH', titulo_articulo='Escritura y publicación académica (curso)', datos=json.dumps(D, ensure_ascii=False, separators=(',', ':')),
    h4='Escribir bien se aprende oración por oración; publicar, paso a paso: del párrafo a la revisión por pares y la divulgación',
    pie=f'Mapa y claves del curso. Enlaces revisados el {fecha[2]}/{fecha[1]}/{fecha[0]}: {n_ok} de {n_url} responden; {n_404} dan error 404 y {n_sin} no responden.')
S['h4'] = S['h4']
S['kp_js'] = (f"const KP=[[{n_mod},'módulos del curso, del lector al autor que publica'],[{n_url},'enlaces a lecturas, guías y herramientas'],"
              f"[{n_vid},'videos'],[{len(D['bl'])},'bloques: leer y escribir, la literatura, el artículo y publicar']];")

S['main_html'] = """<div class="tl" data-i="m"><div class="lb">Mapa del curso</div><div class="tx">Toca un módulo para ir a él.</div>
    <div id="crcd-flow" class="mapa"></div></div>
  <div class="tl" data-i="f"><div class="lb">Mandamientos de la escritura académica</div><div class="tx">Algunos basados en Hugh Kearns.</div>
    <ol class="mand" id="crcd-mand"></ol></div>"""

S['css'] = """
#crcd .mapa{display:flex;flex-direction:column;gap:8px;margin-top:6px}
#crcd .mapa .bq b{display:block;font-size:12px;margin-bottom:3px}
#crcd .mapa .bq div{display:flex;flex-wrap:wrap;gap:4px}
#crcd .mapa a{font-size:11.5px;line-height:1.25;border:1px solid var(--line);border-left:3px solid var(--c);border-radius:6px;padding:2px 7px;text-decoration:none;color:var(--ink);background:var(--panel);opacity:0;transform:translateY(4px);transition:opacity .35s,transform .35s}
#crcd .mapa a.v{opacity:1;transform:none}
#crcd .mapa a:hover{background:var(--c);color:#fff}
#crcd .mand{margin:6px 0 0;padding-left:22px;font-size:12.8px;line-height:1.35}
#crcd .mand li{margin:0 0 4px;transition:color .3s}
#crcd .mand li.on{color:var(--blue);font-weight:700}
"""

S['main_js'] = r"""
const mapa=$('crcd-flow');
mapa.innerHTML=D.bl.map(([n,c,ms])=>`<div class="bq" style="--c:${c}"><b style="color:${c}">${esc(n)}</b><div>${ms.map(([t,a])=>`<a href="#${a}">${esc(t)}</a>`).join('')}</div></div>`).join('');
function drawFlow(){const as=[...mapa.querySelectorAll('a')];as.forEach(a=>a.classList.remove('v'));if(RM){as.forEach(a=>a.classList.add('v'));return;}as.forEach((a,k)=>setTimeout(()=>a.classList.add('v'),40*k));}
new IntersectionObserver(es=>{if(es[0].isIntersecting)drawFlow();},{threshold:.2}).observe(mapa);
const ml=$('crcd-mand');ml.innerHTML=D.mand.map(m=>`<li>${esc(m).replace(/\*([^*]+)\*/g,'<i>$1</i>')}</li>`).join('');
let mi=0;const lis=[...ml.children];if(!RM)setInterval(()=>{lis.forEach((l,k)=>l.classList.toggle('on',k===mi));mi=(mi+1)%lis.length;},2600);
"""

S['tiles_js'] = r"""
const T=[
 {l:'1 · La oración',b:'S-V-P',t:'sujeto-verbo-predicado es la estructura más poderosa en redacción.',n:'Sin buenas oraciones no hay buenos párrafos.',s:'pro',a:'la-oración'},
 {l:'2 · El párrafo y el argumento',b:'Toulmin',t:'dato, garantía, respaldo y conclusión: argumentar es conectar evidencia con una conclusión.',n:'El párrafo es la unidad donde una idea se desarrolla por completo.',s:'doc',a:'el-párrafo'},
 {l:'3 · El estilo científico',b:'3 manuales',t:'APA, CSE y Chicago fijan citación, mayúsculas y puntuación antes de someter.',n:'Precisión y economía antes que ornamento.',s:'doc',a:'el-estilo-científico'},
 {l:'4 · El artículo, parte por parte',b:'8 partes',t:'del título a los agradecimientos: cada sección cumple una función distinta.',n:'Pasa el cursor por cada parte.',s:'pro',a:'título'},
 {l:'5 · Objetivos',b:'SMART',t:'específico, medible, alcanzable, relevante y limitado en el tiempo.',n:'Un buen objetivo tiene acción, objeto y detalle.',s:'doc',a:'introducción'},
 {l:'6 · Datos FAIR',b:'FAIR',t:'localizables, accesibles, interoperables y reutilizables, en un repositorio citable.',n:'Principios publicados en Scientific Data en 2016.',s:'doc',a:'datos-fair-y-disponibilidad-de-datos'},
 {l:'7 · Publicar',b:'4 pasos',t:'elegir revista, enviar con carta de presentación, pasar la revisión por pares y publicar.',n:'Cuidado con las revistas depredadoras.',s:'doc',a:'revisión-por-pares'},
 {l:'8 · Ética y divulgación',b:'COPE',t:'reconocer las faltas éticas y llevar el artículo a sus lectores después de publicar.',n:'Del p-hacking a los papermills; de las redes al artículo divulgativo.',s:'doc',a:'ética-en-la-publicación'}];
"""

S['dr_js'] = r"""
const PARTES=[['Título','Lo primero, y a veces lo único, que se lee'],['Resumen','Pregunta, método, hallazgo e implicación'],['Autoría','Quién hizo qué (CRediT)'],['Introducción','Problema, justificación y objetivo'],['Métodos','Que otra persona pueda repetir el estudio'],['Resultados','Figuras y tablas que comunican'],['Discusión','Interpretar, comparar y reconocer límites'],['Agradecimientos','Financiación y apoyos']];
const box=(x,y,w,h,t,c,tt,o=1)=>`<g data-t="${esc(tt||t)}" opacity="${o}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="7" fill="${c}"/><text x="${x+w/2}" y="${y+h/2+4.5}" text-anchor="middle" style="fill:#fff;font-weight:800;font-size:${h>40?16:12}px">${t}</text></g>`;
const letras=(f,L,c,p)=>{const W=f.clientWidth,H=f.clientHeight,n=L.length,g=6,w=Math.min(58,(W-g*(n-1))/n),x0=(W-(w*n+g*(n-1)))/2;return L.map(([l,t],k)=>box(x0+k*(w+g),(H-w)/2,w,w,l,c,t,ease(p*1.8-k*.15))).join('');};
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,w=(W-24)/3;return [['Sujeto','#0279b0'],['Verbo','#d8572a'],['Predicado','#1f6f43']].map(([t,c],k)=>box(k*(w+12),H/2-24,w,48,t,c,t,ease(p*1.8-k*.25))).join('')+(p>.9?`<text x="${w+6}" y="${H/2+4}" text-anchor="middle" style="font-weight:800">→</text><text x="${2*w+18}" y="${H/2+4}" text-anchor="middle" style="font-weight:800">→</text>`:'');},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,w=W*.3,q=k=>ease(p*1.8-k*.2);return box(0,H/2-18,w,36,'Dato','#0279b0','Dato: la evidencia',q(0))+box(W-w,H/2-18,w,36,'Conclusión','#d8572a','Conclusión: lo que se afirma',q(1))+box(W/2-w/2,2,w,30,'Garantía','#6b3fa0','Garantía: por qué el dato apoya la conclusión',q(2))+box(W/2-w/2,H-32,w,30,'Respaldo','#1f6f43','Respaldo: lo que sostiene la garantía',q(3))+`<line x1="${w}" x2="${W-w}" y1="${H/2}" y2="${H/2}" stroke="${css('--muted')}" stroke-width="2" marker-end="" opacity="${q(1)}"/>`;},
 p=>{const f=figs[2],W=f.clientWidth;let s='',x=0,y=4;[['APA','Ciencias sociales'],['CSE','Ciencias biológicas'],['Chicago','Manual general de estilo'],['RAE','Gramática, ortografía y lenguaje inclusivo'],['SGC','Manual de estilo del Servicio Geológico Colombiano']].forEach(([t,d],k)=>{const w=t.length*9+26;if(x+w>W){x=0;y+=34;}s+=box(x,y,w,28,t,k<3?'#0279b0':'#8a93a6',`${t}: ${d}`,ease(p*1.8-k*.12));x+=w+6;});return s;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,n=PARTES.length,rw=(W-8)/2,rh=(H-6)/4;return PARTES.map(([t,d],k)=>{const i=Math.floor(k/4),j=k%4;return box(i*(rw+8),j*(rh+2),rw,rh-2,`${k+1}. ${t}`,i?'#d8572a':'#e07a4f',`${t}: ${d}`,ease(p*1.8-k*.1));}).join('');},
 p=>letras(figs[4],[['S','Específico'],['M','Medible'],['A','Alcanzable'],['R','Relevante o realista'],['T','Limitado en el tiempo']],'#0279b0',p),
 p=>letras(figs[5],[['F','Localizables (findable)'],['A','Accesibles'],['I','Interoperables'],['R','Reutilizables']],'#1f6f43',p),
 p=>{const f=figs[6],W=f.clientWidth,H=f.clientHeight,P=['Revista','Envío','Revisión','Publicación'],w=(W-30)/4;return P.map((t,k)=>box(k*(w+10),H/2-20,w,40,t,k===2?'#d8572a':'#6b3fa0',t,ease(p*1.8-k*.2))).join('');},
 p=>{const f=figs[7],W=f.clientWidth;const L=['Fabricación o falsificación de datos','Publicación duplicada','Papermills','Manipulación de la revisión por pares','Plagio de ideas o de texto'];return L.map((t,k)=>`<g opacity="${ease(p*1.8-k*.12)}" data-t="${t}"><rect x="0" y="${k*23}" width="${W}" height="20" rx="4" fill="${css('--panel')}"/><text x="8" y="${k*23+14}" style="font-size:11.5px">${t}</text></g>`).join('');}];
"""

S['accion_html'] = """<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a"><div class="lb">Cómo recorrer el curso</div>
  <div class="cols"><div><h5>Si empiezas</h5><ul><li><a href="#lectura-y-videos-de-introducción-al-tema">Introducción al curso</a></li><li><a href="#la-oración">La oración</a> y <a href="#el-párrafo">el párrafo</a></li><li><a href="#el-estilo-científico">El estilo científico</a></li></ul></div>
  <div><h5>Si vas a escribir un artículo</h5><ul><li>Del <a href="#título">título</a> a los <a href="#agradecimientos">agradecimientos</a></li><li><a href="#dónde-está-la-información-científica">Dónde está la información</a></li><li><a href="#herramientas">Herramientas</a></li></ul></div>
  <div><h5>Si vas a publicar</h5><ul><li><a href="#selección-de-revista-para-publicación">Selección de revista</a> y <a href="#envío-del-artículo">envío</a></li><li><a href="#revisión-por-pares">Revisión por pares</a></li><li><a href="#post-publicación-y-divulgación">Después de publicar</a></li></ul></div></div></div></div>"""

kn_rv.construir(C, S, sys.argv[2])
