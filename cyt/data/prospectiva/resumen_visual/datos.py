"""Extrae las tablas de cyt/prospectiva-ctei.qmd a un JSON compacto para el resumen visual."""
import json,re,sys
from pathlib import Path
Q=Path(sys.argv[1]).read_text(encoding='utf-8')
def tabla(encabezado):
    i=Q.index(encabezado);filas=[]
    for ln in Q[i:].splitlines()[2:]:
        if not ln.startswith('|'):break
        filas.append([c.strip() for c in ln.strip().strip('|').split('|')])
    return filas
plano=lambda s:re.sub(r'\*+','',re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s)).strip()
met=[[plano(r[0]),plano(r[1]),[int(x) for x in re.findall(r'\d',r[2])],plano(r[3])] for r in tabla('| Método | Tipo | Etapas |')]
art=[]
for r in tabla('| # | Referencia | Tema | Citas |'):
    ref=plano(r[1]);aut=ref.split('(')[0].strip().rstrip(',');anio=re.search(r'\((\d{4})\)',ref).group(1)
    corto=aut.split(',')[0]+(' et al.' if aut.count(',')>1 else (' y '+aut.split(' y ')[-1].split(',')[0] if ' y ' in aut else ''))
    art.append([f'{corto} ({anio})',plano(r[2]),int(r[3].replace('.',''))])
grd=[]
import csv as _csv
for r in [list(f.values()) for f in _csv.DictReader(open(Path(__file__).resolve().parent.parent/'ejercicios_grd.csv',encoding='utf-8'))]:
    m=re.match(r'(\d{4})',r[1]);grd.append([int(m.group(1)) if m else None,r[1],plano(r[2]),plano(r[3]),plano(r[4]),plano(r[5]),r[6]])
org=[[plano(r[1]),plano(r[2])] for r in tabla('| # | Organización | País o ámbito |')]
D=dict(met=met,art=art,grd=grd,org=org)
print(len(met),'métodos;',len(art),'artículos;',len(grd),'ejercicios GRD;',len(org),'organizaciones')
print('citas',art[0],art[-1]);print('sin año:',[g[1:4] for g in grd if g[0] is None])
print('ámbitos:',sorted(set(g[2] for g in grd)));print('países org:',[o[1] for o in org])
Path('d_prospectiva.json').write_text(json.dumps(D,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
print('KB',round(len(json.dumps(D,ensure_ascii=False))/1024,1))
