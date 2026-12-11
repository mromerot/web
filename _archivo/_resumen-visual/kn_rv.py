"""Constructor común de los resúmenes visuales de los artículos KN de MR-Web (skill articulo-kn).

Reutiliza el CSS y el JavaScript del tablero de referencia de la serie CRC (construir.py de CRC000):
utilitarios, barras, animación al entrar en pantalla, reinicio al abrir el desplegable
y recorrido automático por las cajas (de 4 a 8; si son impares, la última ocupa todo el ancho). Agrega lo propio de los artículos KN: insignia del tipo,
etiqueta de estatus epistémico y enlace a la sección en cada caja, y una fila de acción.

Uso desde una especificación:
    import kn_rv; kn_rv.construir(C, SPEC, salida)
donde C es el módulo construir.py de CRC000 y SPEC un diccionario (ver spec_dofa.py).
"""
from pathlib import Path

ESTATUS = {'doc': ('Documentado', '#1f6f43'), 'rep': ('Reportado', '#0279b0'),
           'inf': ('Inferido', '#7a4a00'), 'pro': ('Propuesta propia', '#6b3fa0')}
TIPO = {'REV': '#0a2f5c', 'MTH': '#0279b0', 'CS': '#d8572a'}

CSS_KN = """
#rv .wr2{background:var(--panel);color:var(--muted);border-radius:8px;padding:6px 10px;font-size:12.5px}
#rv .es{display:inline-block;font-size:10.5px;font-weight:700;color:#fff;border-radius:4px;padding:1px 6px;margin-right:6px;vertical-align:1px}
#rv .ir{font-size:11.5px;white-space:nowrap}
#rv .row .bg{white-space:normal;overflow-wrap:anywhere;min-width:0}
#rv .pn{font-size:13px;line-height:1.4}
#rv .pn h5{font-size:14px;margin:4px 0;color:var(--navy);font-weight:800}
#rv .pn .io{display:grid;grid-template-columns:auto 1fr;gap:2px 8px;font-size:12.5px;margin-top:4px}
#rv .pn .io b{color:var(--muted);font-weight:700}
#rv .ac{grid-column:1/-1;border-color:#e4a11b}
#rv .ac .cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:6px}
#rv .ac h5{font-size:13.5px;margin:0 0 4px;color:var(--navy);font-weight:800}
#rv .ac ul{margin:0;padding-left:18px;font-size:12.8px}
#rv .ac li{margin:0 0 3px}
#rv .ac pre{background:#0f1b33;color:#e9eef8;border-radius:8px;padding:10px 12px;font-size:11.5px;line-height:1.35;overflow-x:auto;margin:6px 0 0;white-space:pre}
#rv .ac .btn{margin-top:6px}
#rv .mainfg{height:190px;margin:4px 0 0}
@media(max-width:620px){#rv .ac .cols{grid-template-columns:minmax(0,1fr)}}
/* Desplegable propio de Quarto */
details.rv-dd:has(#rv){border:1px solid #dde2ec;border-radius:10px;margin:0 0 1.6rem;background:#f4f6fa}
details.rv-dd:has(#rv)>summary{list-style:none;cursor:pointer;padding:10px 14px;font-weight:600;display:flex;align-items:center;justify-content:space-between;gap:8px}
details.rv-dd:has(#rv)>summary::-webkit-details-marker{display:none}
details.rv-dd:has(#rv)>summary .rv-dd-header-icon{transition:transform .2s}
details.rv-dd[open]:has(#rv)>summary .rv-dd-header-icon{transform:rotate(90deg)}
details.rv-dd:has(#rv)>#rv{margin:0;padding:0 12px 12px;background:#fff;border-radius:0 0 10px 10px}
body.quarto-dark details.rv-dd:has(#rv),body.quarto-dark details.rv-dd:has(#rv)>#rv{background:#0f1b33;border-color:#2a3d63}
"""

TILES_JS = r"""
const gr=R.querySelector('.gr');
gr.insertAdjacentHTML('beforeend',T.map((c,k)=>`<div class="tl" data-i="${k}"><div class="lb">${c.l}</div><div class="row"><div class="bg">${c.b}</div><div class="tx">${c.t}</div></div><div class="fg"><svg></svg></div><div class="nt"><span class="es" style="background:${ES[c.s][1]}">${ES[c.s][0]}</span>${c.n} <a class="ir" href="#${c.a}">Ir a la sección →</a></div></div>`).join(''));
"""


def construir(C, S, salida):
    tour = C.TAIL[C.TAIL.index('/* Al abrir el desplegable'):]
    # Número de cajas dinámico (4 a 8): el recorrido de referencia supone 6 cajas
    for a, b in [('for(let k=0;k<5;k++)', 'for(let k=0;k<NT-1;k++)'), ('act=(act+1)%7', 'act=(act+1)%(NT+1)'),
                 ('act===6||k===act', 'act===NT||k===act'), ('if(act<6)playT[act]()', 'if(act<NT)playT[act]()'),
                 ('act===6?2200:3000', 'act===NT?2200:3000')]:
        assert a in tour, a
        tour = tour.replace(a, b)
    tour = "const NT=tiles.length;if(NT%2)tiles[NT-1].style.gridColumn='1/-1';\n" + tour
    es_js = 'const ES=' + str({k: list(v) for k, v in ESTATUS.items()}).replace("'", '"') + ';'
    # Sin fila de contadores por defecto (decisión del autor, 2026-11-30); solo si la especificación trae 'kp_js'
    kp = S.get('kp_js', '')
    body = (C.UTIL_JS + '\n' + es_js + '\n' + (kp + C.KP_JS if kp else '') + S['main_js'] + '\n' + S['tiles_js'] + TILES_JS
            + "const tiles=[...gr.querySelectorAll('.tl[data-i]')].filter(t=>/\\d/.test(t.dataset.i)),figs=tiles.map(t=>t.querySelector('.fg'));\n"
            + C.BARS + S['dr_js'] + C.PLAY + S.get('accion_js', '') + tour)
    css = C.CSS.replace('Dashboard CRC001: fragmento autocontenido para incrustar en el cuaderno MyST.',
                        f"Resumen visual de «{S['titulo_articulo']}» (MR-Web).")
    html = f"""<details class="rv-dd"><summary><span class="rv-dd-header-title">{S.get('desplegable', 'Resumen visual interactivo del artículo')}</span><span class="rv-dd-header-icon" aria-hidden="true">›</span></summary>
<div id="crcd">
{css}{CSS_KN}{S.get('css', '')}</style>
<div class="tip" role="status"></div>
<div class="hd">
  <span class="bd" style="background:{TIPO.get(S['tipo'], '#0a2f5c')}">{S.get('insignia', 'KN-' + S['tipo'] + ' · Resumen visual')}</span>
  <h4>{S['h4']}</h4>
{'  <div class="kp"></div>' + chr(10) if kp else ''}</div>
<div class="gr">
  <svg class="ov" aria-hidden="true"></svg>
  {S['main_html']}
</div>
{S['accion_html']}
<div class="ft"><span class="wr2">{S['pie']}</span>
  <span><button class="ctl" id="crcd-tour" aria-pressed="true">Pausar recorrido</button></span></div>
<script>
(()=>{{
const R=[...document.querySelectorAll('[id=crcd]')].find(d=>!d.dataset.ok);if(!R)return;R.dataset.ok=1;const $=id=>R.querySelector('#'+id);
const D={S['datos']};
{C.HEAD}{body}
</script>
</div>
</details>
"""
    # Nomenclatura de Quarto y regla de las cajas numeradas (sin la palabra «fase»)
    html = (html.replace('crcd', 'rv').replace('myst-dropdown', 'rv-dd').replace('html.dark', 'body.quarto-dark')
                .replace('Al abrir el desplegable de MyST que lo contiene', 'Al abrir el desplegable que lo contiene')
                .replace('conector entre fases y resaltado secuencial, como en los videos', 'conector entre cajas y resaltado secuencial'))
    Path(salida).write_text(html, encoding='utf-8')
    print(salida, round(len(html.encode()) / 1024, 1), 'KB')
