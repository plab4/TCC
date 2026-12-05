"""Lista parágrafos corridos (Normal, Primeiropargrafo, Itemdelista) de um capítulo que o módulo não edita."""
import re, sys
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
from docx_lib import q, texto, estilo
import editar3_base as eb
mod = __import__(sys.argv[1]); caps = {int(c) for c in sys.argv[2].split(',')}
raiz = etree.parse("saida/word/document.xml").getroot(); corpo = raiz.find(q("w:body"))
eb.E_.clear(); mod.registrar(); prefixos = [e["prefixo"] for e in eb.E_]
cap = None; sec = ''
for el in corpo:
    if el.tag != q("w:p"):
        continue
    st = estilo(el) or ''
    t = texto(el)
    if st == "Ttulo1":
        m = re.match(r"Capítulo (\d+)", t); cap = int(m.group(1)) if m else None; continue
    if st == "Ttulo2":
        sec = t[:4]; continue
    if cap in caps and st in ('', 'Primeiropargrafo', 'Itemdelista') and t.strip():
        tocado = any(t.startswith(p) for p in prefixos)
        if not tocado:
            print(f"[{sec}|{len(t.split())}] {t}")
