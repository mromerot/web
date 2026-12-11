"""Línea de tiempo de los ejercicios de prospectiva en ciencia y tecnología de los desastres (cyt/prospectiva-ctei.qmd).

Lee cyt/data/prospectiva/ejercicios_grd.csv (la antigua tabla del artículo, con las mismas 7 columnas) y escribe
cyt/_prospectiva-linea-tiempo.html: una línea de tiempo filtrable por ámbito y, debajo, la tabla completa en un desplegable.
Uso: python construir_linea_tiempo.py [salida.html]
"""
import csv, html, re, sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CSV = AQUI.parent / 'ejercicios_grd.csv'
SALIDA = Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI.parents[2] / '_prospectiva-linea-tiempo.html'

def md(s):
    """Markdown en línea de la tabla (enlaces y cursivas) a HTML."""
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    return re.sub(r'(?<![\w*])\*([^*]+)\*(?![\w*])', r'<i>\1</i>', s)

def ambito(a):
    if a.startswith('Global'): return 'Global', '#0279b0'
    if a == 'Unión Europea': return 'Unión Europea', '#f39a4c'
    if a == 'Asia-Pacífico': return 'Regional', '#8a93a6'
    return 'Nacional', '#d8572a'

filas = list(csv.DictReader(CSV.open(encoding='utf-8')))
assert len(filas) == 37 and list(filas[0]) == ['n', 'anio', 'ambito', 'ejercicio', 'organizacion', 'tipo', 'horizonte'], list(filas[0])
cuenta = Counter(ambito(f['ambito'])[0] for f in filas)

items, anio_prev = [], None
for f in filas:
    grupo, color = ambito(f['ambito'])
    anio_eje = re.match(r'\d{4}', f['anio']).group() if re.match(r'\d{4}', f['anio']) else f['anio']
    marca = f'<div class="ano">{html.escape(anio_eje)}</div>' if anio_eje != anio_prev else ''
    anio_prev = anio_eje
    items.append(f'''{marca}<div class="it" data-g="{grupo}" style="--c:{color}">
  <div class="pt"></div>
  <div class="cd"><div class="cab"><span class="num">N.º {f["n"]}</span><span class="fe">{md(f["anio"])}</span><span class="am">{md(f["ambito"])}</span></div>
  <div class="ti">{md(f["ejercicio"])}</div>
  <div class="me"><span><b>Organización:</b> {md(f["organizacion"])}</span><span><b>Tipo:</b> {md(f["tipo"])}</span><span><b>Horizonte:</b> {md(f["horizonte"])}</span></div></div>
</div>''')

botones = ''.join(f'<button data-f="{g}" aria-pressed="false" style="--c:{c}">{g} <b>{cuenta[g]}</b></button>'
                  for g, c in [('Global', '#0279b0'), ('Unión Europea', '#f39a4c'), ('Nacional', '#d8572a'), ('Regional', '#8a93a6')])
tabla = '\n'.join(f'<tr><td>{f["n"]}</td><td>{md(f["anio"])}</td><td>{md(f["ambito"])}</td><td>{md(f["ejercicio"])}</td><td>{md(f["organizacion"])}</td><td>{md(f["tipo"])}</td><td>{md(f["horizonte"])}</td></tr>' for f in filas)

out = f'''<div id="plt">
<style>
#plt{{--ink:#14213d;--muted:#5b6478;--line:#dde2ec;--panel:#f4f6fa;--bg:#fff;color:var(--ink);font-size:14px;line-height:1.4;margin:1rem 0 1.4rem}}
body.quarto-dark #plt{{--ink:#e9eef8;--muted:#a6b0c6;--line:#2a3d63;--panel:#16264a;--bg:#0f1b33}}
#plt *{{box-sizing:border-box;min-width:0}}
#plt .fl{{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:12px}}
#plt .fl span{{font-size:12.5px;color:var(--muted);margin-right:4px}}
#plt .fl button{{font:inherit;font-size:12.5px;border:1px solid var(--line);border-left:4px solid var(--c);border-radius:6px;background:var(--panel);color:var(--ink);padding:3px 9px;cursor:pointer}}
#plt .fl button[aria-pressed=true]{{background:var(--c);color:#fff;border-color:var(--c)}}
#plt .fl button b{{font-weight:800;margin-left:2px}}
#plt .tl{{position:relative;padding-left:70px}}
#plt .tl::before{{content:"";position:absolute;left:52px;top:4px;bottom:4px;width:2px;background:var(--line)}}
#plt .ano{{position:relative;margin:14px 0 6px -70px;width:48px;text-align:right;font-weight:800;font-size:15px;color:var(--ink)}}
#plt .ano:first-child{{margin-top:0}}
#plt .it{{position:relative;margin:0 0 8px}}
#plt .it .pt{{position:absolute;left:-24px;top:12px;width:12px;height:12px;border-radius:50%;background:var(--c);border:2px solid var(--bg);box-shadow:0 0 0 1px var(--c)}}
#plt .cd{{border:1px solid var(--line);border-left:4px solid var(--c);border-radius:8px;padding:8px 11px;background:var(--bg)}}
#plt .cab{{display:flex;flex-wrap:wrap;gap:4px 10px;font-size:12px;color:var(--muted)}}
#plt .num{{font-weight:800;color:var(--c)}}
#plt .am{{border-radius:4px;padding:0 6px;background:var(--panel)}}
#plt .ti{{font-weight:700;margin:3px 0 4px}}
#plt .me{{display:flex;flex-wrap:wrap;gap:2px 14px;font-size:12.5px}}
#plt .me b{{color:var(--muted);font-weight:700}}
#plt .it.off{{display:none}}
#plt details{{margin-top:12px}}
#plt summary{{cursor:pointer;font-weight:600;color:var(--muted)}}
#plt .tw{{overflow-x:auto}}
#plt table{{width:100%;border-collapse:collapse;font-size:12.5px;margin-top:8px}}
#plt th,#plt td{{border-bottom:1px solid var(--line);padding:5px 6px;text-align:left;vertical-align:top}}
@media(max-width:620px){{#plt .tl{{padding-left:26px}}#plt .tl::before{{left:8px}}#plt .ano{{margin-left:-26px;width:auto;text-align:left;padding-left:22px}}#plt .it .pt{{left:-24px}}}}
@media(prefers-reduced-motion:no-preference){{#plt .it{{transition:opacity .25s}}}}
</style>
<div class="fl" role="group" aria-label="Filtrar por ámbito"><span>Filtrar por ámbito:</span>{botones}<button data-f="" aria-pressed="true" style="--c:#14213d">Todos <b>{len(filas)}</b></button></div>
<div class="tl">
{chr(10).join(items)}
</div>
<details><summary>Ver como tabla (los mismos {len(filas)} ejercicios)</summary><div class="tw"><table>
<thead><tr><th>#</th><th>Año</th><th>País o ámbito</th><th>Ejercicio o producto</th><th>Organización</th><th>Tipo de prospectiva</th><th>Horizonte</th></tr></thead>
<tbody>
{tabla}
</tbody></table></div></details>
<script>
(()=>{{const R=document.getElementById('plt');if(!R||R.dataset.ok)return;R.dataset.ok=1;
const bs=[...R.querySelectorAll('.fl button')],its=[...R.querySelectorAll('.it')],anos=[...R.querySelectorAll('.ano')];
function filtra(g){{bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===g));its.forEach(i=>i.classList.toggle('off',!!g&&i.dataset.g!==g));
  anos.forEach(a=>{{let n=a.nextElementSibling,v=false;while(n&&!n.classList.contains('ano')){{if(!n.classList.contains('off'))v=true;n=n.nextElementSibling;}}a.style.display=v?'':'none';}});}}
bs.forEach(b=>b.addEventListener('click',()=>filtra(b.dataset.f)));}})();
</script>
</div>
'''
SALIDA.write_text(out, encoding='utf-8')
print(SALIDA, len(filas), 'ejercicios', dict(cuenta), round(len(out.encode()) / 1024, 1), 'KB')
