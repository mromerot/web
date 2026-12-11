"""Constructor común de las hojas de referencia rápida (cheat sheets) de los artículos KN de MR-Web (skill articulo-kn).

Una sola especificación produce:
  - el fragmento HTML puro (#cs), incluido al final del artículo dentro del callout #cheat-sheet;
  - opcionalmente, la versión imprimible en PDF (A4 apaisado), compilada con Typst.

Uso desde un generador del artículo:
    import kn_cs
    H = dict(titulo='Typst', intro_html='…', pie='…', bloques=BLOQUES, render=kn_cs.render_typst())
    kn_cs.escribir_html(H, salida_html)
    kn_cs.escribir_pdf(H, salida_typ, salida_pdf, raiz, cortes={4, 8}, pie_pdf='…')   # opcional

BLOQUES = [(título, color, [(tipo, texto, nota), ...]), ...]. Tipos:
  ej     código + resultado. El resultado lo produce `render(texto, k)` (HTML o SVG), nunca se escribe a mano.
  cod    solo código (cuando el resultado necesita archivos externos), con botón Copiar.
  sh     comandos de terminal, con botón Copiar.
  li     lista; una línea por elemento; admite *negrita* y `código`.
  check  lista de verificación con casillas (métodos y procedimientos); una línea por elemento.
  tabla  filas separadas por línea y celdas por « | »; la primera fila es el encabezado. Para normas, escalas o valores.
La nota (o None) va debajo del elemento.
Reglas de la página: sin librerías externas, todo acotado a #cs, sin <a> dentro de los SVG (rompen el script de
enlaces de Quarto), sin ligaduras en el código, modo oscuro (body.quarto-dark) y estilo de impresión.
"""
import html, re, shutil, subprocess, sys, tempfile
from pathlib import Path

TYPST = shutil.which('typst') or '/opt/homebrew/bin/typst'


def version_typst():
    return subprocess.run([TYPST, '--version'], capture_output=True, text=True).stdout.split()[1]


def svg_limpio(s, k, etiqueta):
    """Prepara un SVG para incrustarlo: id únicos, sin <a>, tamaño en px y texto alternativo."""
    s = re.sub(r'<\?xml[^>]*\?>', '', s)
    s = re.sub(r'\bid="([^"]+)"', rf'id="cs{k}-\1"', s)
    s = re.sub(r'href="#([^"]+)"', rf'href="#cs{k}-\1"', s)
    s = re.sub(r'<a\b[^>]*>', '<g>', s).replace('</a>', '</g>')
    m = re.search(r'width="([\d.]+)pt" height="([\d.]+)pt"', s)
    if m:
        w, h = m.groups()
        s = s.replace(m.group(0), f'width="{float(w)*1.25:.1f}" height="{float(h)*1.25:.1f}"', 1)
    return s.replace('<svg ', f'<svg role="img" aria-label="Resultado: {html.escape(etiqueta, quote=True)}" ', 1)


def render_typst(preambulo='#set page(width: auto, height: auto, margin: 2pt, fill: none)\n#set text(lang: "es", size: 10pt)\n'):
    """Devuelve un render que compila cada ejemplo con Typst a SVG. Si un ejemplo no compila, se detiene."""
    tmp = tempfile.mkdtemp()

    def render(src, k):
        f = Path(tmp) / f'e{k}.typ'
        f.write_text(preambulo + src, encoding='utf-8')
        r = subprocess.run([TYPST, 'compile', '-f', 'svg', str(f), str(f.with_suffix('.svg'))], capture_output=True, text=True)
        if r.returncode or r.stderr.strip():
            sys.exit(f'Typst no compiló el ejemplo {k}:\n{src}\n{r.stderr}')
        return svg_limpio(f.with_suffix('.svg').read_text(encoding='utf-8'), k, src)
    return render


def md_a_html(t):
    t = html.escape(t)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    return re.sub(r'\*([^*]+)\*', r'<b>\1</b>', t)


def _copiable(txt, clase=''):
    return f'<pre class="cd{clase}"><button class="cp" aria-label="Copiar">Copiar</button><code>{html.escape(txt)}</code></pre>'


def construir_html(H):
    render, partes, k = H.get('render'), [], 0
    for n, (tit, col, items) in enumerate(H['bloques'], 1):
        filas = []
        for tipo, txt, nota in items:
            if tipo == 'ej':
                if render is None:
                    sys.exit('Hay ejemplos «ej» pero la especificación no trae render: el resultado no se escribe a mano.')
                k += 1
                filas.append(f'<div class="ej">{_copiable(txt)}<div class="rs">{render(txt, k)}</div></div>')
            elif tipo in ('cod', 'sh'):
                filas.append(_copiable(txt, ' sh' if tipo == 'sh' else ''))
            elif tipo == 'li':
                filas.append('<ul>' + ''.join(f'<li>{md_a_html(x)}</li>' for x in txt.split('\n')) + '</ul>')
            elif tipo == 'check':
                filas.append('<ul class="ck">' + ''.join(f'<li><label><input type="checkbox"> <span>{md_a_html(x)}</span></label></li>' for x in txt.split('\n')) + '</ul>')
            elif tipo == 'tabla':
                fs = [[md_a_html(c.strip()) for c in l.split(' | ')] for l in txt.split('\n')]
                filas.append('<div class="tb"><table><thead><tr>' + ''.join(f'<th>{c}</th>' for c in fs[0]) + '</tr></thead><tbody>'
                             + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in fs[1:]) + '</tbody></table></div>')
            else:
                sys.exit(f'Tipo desconocido: {tipo}')
            if nota:
                filas.append(f'<p class="nt">{md_a_html(nota)}</p>')
        partes.append(f'<section class="bq" style="--c:{col}"><h5>{n} · {html.escape(tit)}</h5>{"".join(filas)}</section>')
    return f'''<div id="cs">
<style>
#cs{{--ink:#14213d;--muted:#5b6475;--panel:#f4f6fa;--line:#dde2ec;--bg:#fff;font-size:13px;color:var(--ink);margin:0 0 1rem}}
#cs .hd{{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 12px;margin:0 0 10px}}
#cs .hd b{{font-size:26px;color:#0a2f5c;font-family:Georgia,serif}}
#cs .hd span{{color:var(--muted)}}
#cs .gr{{columns:3 300px;column-gap:12px}}
#cs .bq{{break-inside:avoid;border:1px solid var(--line);border-radius:8px;margin:0 0 12px;overflow:hidden;background:var(--bg)}}
#cs h5{{margin:0;padding:5px 9px;background:var(--c);color:#fff;font-size:13.5px;font-weight:800}}
#cs .bq>*:not(h5){{margin:7px 8px}}
#cs .ej{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:8px;align-items:start}}
#cs pre.cd{{position:relative;margin:0;background:var(--panel);border-radius:5px;padding:6px 7px;font-size:11.5px;line-height:1.35;white-space:pre-wrap;overflow-wrap:anywhere}}
#cs pre.sh{{background:#0f1b33;color:#e9eef8}}
#cs pre.cd code{{background:none;color:inherit;padding:0;font-size:inherit;white-space:pre-wrap!important;overflow-wrap:anywhere;word-break:break-word;font-variant-ligatures:none;font-feature-settings:"liga" 0,"calt" 0}}
#cs .rs{{background:#fff;border:1px solid var(--line);border-radius:5px;padding:4px 6px;min-width:0;overflow-x:auto}}
#cs .rs svg{{max-width:100%;height:auto;display:block}}
#cs .cp{{position:absolute;top:3px;right:3px;font-size:10px;padding:1px 6px;border:1px solid var(--line);border-radius:4px;background:#fff;color:var(--muted);cursor:pointer;opacity:0;transition:opacity .15s}}
#cs pre.cd:hover .cp,#cs .cp:focus{{opacity:1}}
#cs .nt{{font-size:11.5px;color:var(--muted)}}
#cs ul{{padding-left:18px}} #cs li{{margin:0 0 3px}}
#cs ul.ck{{list-style:none;padding-left:2px}} #cs ul.ck input{{margin-right:4px;vertical-align:-1px}}
#cs .tb{{overflow-x:auto}} #cs table{{border-collapse:collapse;width:100%;font-size:12px;margin:0}}
#cs th,#cs td{{border-bottom:1px solid var(--line);padding:3px 5px;text-align:left;vertical-align:top}} #cs th{{background:var(--panel)}}
#cs .pie{{font-size:11.5px;color:var(--muted);margin-top:4px}}
@media(hover:none){{#cs .cp{{opacity:1}}}}
@media(max-width:620px){{#cs .gr{{columns:1}}}}
body.quarto-dark #cs{{--ink:#e9eef8;--muted:#a9b3c6;--panel:#16243f;--line:#2a3d63;--bg:#0f1b33}}
body.quarto-dark #cs .hd b{{color:#9cc7ef}}
@media print{{#cs .cp{{display:none}} #cs .gr{{columns:3}}}}
</style>
<div class="hd"><b>{html.escape(H['titulo'])}</b><span>{H.get('intro_html', '')}</span></div>
<div class="gr">{"".join(partes)}</div>
<p class="pie">{H.get('pie', '')}</p>
<script>
(()=>{{const R=document.getElementById('cs');if(!R||R.dataset.ok)return;R.dataset.ok=1;
R.querySelectorAll('.cp').forEach(b=>b.addEventListener('click',()=>{{const t=b.parentElement.querySelector('code').textContent;
(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{{b.textContent='Copiado';setTimeout(()=>b.textContent='Copiar',1500);}}).catch(()=>{{b.textContent='Selecciona';}});}}));}})();
</script>
</div>
'''


def escribir_html(H, salida):
    salida = Path(salida)
    salida.write_text(construir_html(H), encoding='utf-8')
    print(salida, round(salida.stat().st_size / 1024, 1), 'KB')


def _typ_str(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n') + '"'


def _typ_md(t):
    """Escapa en el marcado de Typst lo que no es *negrita* ni `código`: @ (referencia), $ (matemáticas), < (etiqueta)
    y un número con punto al inicio (lista numerada)."""
    partes = re.split(r'(`[^`]+`)', t)
    for i in range(0, len(partes), 2):
        partes[i] = re.sub(r'([@$<#])', r'\\\1', partes[i])
    return re.sub(r'^(\d+)\.', r'\1\\.', ''.join(partes))


def construir_typ(H, cortes=(), pie_pdf='', ej_typst=True):
    """Fuente Typst de la versión imprimible. Con ej_typst=True los ejemplos «ej» se evalúan con eval();
    si no son Typst, se muestran solo como código."""
    cab = f'''// Generado con kn_cs.py; no editar a mano.
#let panel = rgb("#f4f6fa")
#let linea = rgb("#dde2ec")
#set document(title: {_typ_str(H['titulo'] + ': hoja de referencia rápida')}, author: "Mauricio Romero Torres")
#set page(paper: "a4", flipped: true, margin: (x: 1.1cm, top: 1.0cm, bottom: 1.0cm),
  footer: context [#set text(7pt, fill: luma(110)); {pie_pdf}])
#set text(lang: "es", size: 7.6pt)
#set par(leading: 0.5em, spacing: 0.6em)
#show raw: set text(size: 6.9pt)
#let bloque(titulo, color, cuerpo) = block(width: 100%, breakable: false, below: 0.55em)[
  #block(width: 100%, fill: color, inset: (x: 5pt, y: 3pt), radius: (top: 3pt), below: 0pt)[#text(fill: white, weight: "bold", size: 8.2pt, titulo)]
  #block(width: 100%, stroke: (paint: linea, thickness: 0.6pt), inset: 5pt, radius: (bottom: 3pt), above: 0pt, cuerpo)]
#let ej(src) = grid(columns: (1.15fr, 1fr), column-gutter: 6pt, row-gutter: 0pt,
  block(width: 100%, fill: panel, inset: 3pt, radius: 2pt, raw(src, lang: "typst")),
  block(width: 100%, inset: (x: 2pt, y: 3pt), eval(src, mode: "markup")))
#let cod(src) = block(width: 100%, fill: panel, inset: 3pt, radius: 2pt, raw(src))
#let sh(src) = block(width: 100%, fill: rgb("#0f1b33"), inset: 4pt, radius: 2pt, text(fill: rgb("#e9eef8"), raw(src, lang: "bash")))
#let nota(t) = text(size: 6.8pt, fill: luma(90), t)

#grid(columns: (auto, 1fr), column-gutter: 10pt, align: horizon,
  text(size: 20pt, weight: "bold", fill: rgb("#0a2f5c"), {_typ_str(H['titulo'])}),
  [#text(size: 11pt, weight: "bold", fill: rgb("#0a2f5c"))[Hoja de referencia rápida] \\
   #text(size: 7.8pt, {_typ_str(re.sub(r'<[^>]+>', '', html.unescape(H.get('intro_html', ''))))})])
#v(2pt)
'''
    cuerpo = []
    for n, (tit, col, items) in enumerate(H['bloques'], 1):
        if n in cortes: cuerpo.append('#colbreak()')
        f = []
        for tipo, txt, nt in items:
            if tipo == 'li':
                f.append('#list(' + ', '.join(f'[{_typ_md(x)}]' for x in txt.split('\n')) + ')')
            elif tipo == 'check':
                f.append('#list(marker: [☐], ' + ', '.join(f'[{_typ_md(x)}]' for x in txt.split('\n')) + ')')
            elif tipo == 'tabla':
                fs = [l.split(' | ') for l in txt.split('\n')]
                celdas = ', '.join(f'[*{_typ_md(c.strip())}*]' for c in fs[0]) + ', ' + ', '.join(f'[{_typ_md(c.strip())}]' for r in fs[1:] for c in r)
                f.append(f'#table(columns: {len(fs[0])}, stroke: 0.4pt + linea, inset: 3pt, {celdas})')
            elif tipo == 'ej' and not ej_typst:
                f.append(f'#cod({_typ_str(txt)})')
            else:
                f.append(f'#{tipo}({_typ_str(txt)})')
            if nt: f.append(f'#nota({_typ_str(nt)})')
        cuerpo.append(f'#bloque({_typ_str(f"{n} · {tit}")}, rgb("{col}"))[\n  ' + '\n  '.join(f) + '\n]')
    return cab + '#columns(3, gutter: 9pt)[\n' + '\n'.join(cuerpo) + '\n]\n'


def escribir_pdf(H, salida_typ, salida_pdf, raiz, **kw):
    salida_typ, salida_pdf = Path(salida_typ), Path(salida_pdf)
    salida_typ.write_text(construir_typ(H, **kw), encoding='utf-8')
    r = subprocess.run([TYPST, 'compile', '--root', str(raiz), str(salida_typ), str(salida_pdf)], capture_output=True, text=True)
    if r.returncode or r.stderr.strip():
        sys.exit(r.stderr)
    print(salida_pdf)
