"""Dump do texto corrido (com marcação) de saida/word/document.xml, por seção, com contagem de palavras."""
import re, sys
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
from docx_lib import q, texto, estilo
import editar3_base as eb
CORRIDO = {None, "Primeiropargrafo", "Itemdelista"}
raiz = etree.parse(sys.argv[1] if len(sys.argv) > 1 else "saida/word/document.xml").getroot()
corpo = raiz.find(q("w:body"))
cap, sec, n = None, None, 0
for el in corpo:
    if el.tag != q("w:p"):
        continue
    s = estilo(el)
    t = texto(el)
    if s == "Ttulo1":
        m = re.match(r"Capítulo (\d+)", t)
        cap = int(m.group(1)) if m else None
        sec = str(cap) if cap else t
        print(f"\n######## {t}")
        continue
    if s == "Ttulo2":
        sec = t.split()[0]
        print(f"\n==== {t}")
        continue
    if cap is None or cap > 5:
        continue
    if s in CORRIDO:
        n += 1
        m, _ = eb.marcar(el)
        print(f"[{sec}|{len(t.split())}] {m}")
    elif s in ("Fonteenota",) and t.startswith("Nota"):
        m, _ = eb.marcar(el)
        print(f"  (nota|{len(t.split())}) {m}")
