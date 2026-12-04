"""Grava nas listas de figuras e tabelas e no sumário os números de página do PDF renderizado.

Uso: python paginar.py <pdf renderizado> ; lê e regrava saida/word/document.xml.
A página impressa coincide com a página física do PDF (conferido no cabeçalho das páginas).
"""
import re
import subprocess
import sys
from pathlib import Path

from lxml import etree

sys.path.insert(0, str(Path(__file__).parent))
from docx_lib import q, texto, estilo

BASE = Path(__file__).parent
pdf = sys.argv[1]
doc_path = BASE / "saida" / "word" / "document.xml"
n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
paginas = []
for i in range(1, n + 1):
    t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", pdf, "-"], capture_output=True, text=True).stdout
    paginas.append([re.sub(r"\s+", " ", ln).strip() for ln in t.splitlines()])
inicio = next(i for i, p in enumerate(paginas) if any(ln.startswith("Capítulo 1") for ln in p))


def pagina_de(teste):
    achadas = [i + 1 for i in range(inicio, n) if any(teste(ln) for ln in paginas[i])]
    return achadas[0] if achadas else None


arv = etree.parse(str(doc_path))
corpo = arv.getroot().find(q("w:body"))
marcador = {}
for p in corpo.iter(q("w:p")):
    for b in p.findall(q("w:bookmarkStart")):
        marcador[b.get(q("w:name"))] = p

relatorio, faltando = [], []
for p in list(corpo):
    s = estilo(p) or ""
    if p.tag != q("w:p") or not s.startswith(("ndicedeilustraes", "Sumrio")):
        continue
    for h in p.findall(q("w:hyperlink")):
        alvo = marcador.get(h.get(q("w:anchor")))
        if alvo is None:
            faltando.append(h.get(q("w:anchor"))); continue
        T = re.sub(r"\s+", " ", texto(alvo)).strip()
        st = estilo(alvo)
        if st == "Legenda":
            m = re.match(r"((?:Figura|Tabela) \d+ – )(.*)", T)
            chave = m.group(1) + m.group(2)[:22]
            pg = pagina_de(lambda ln, c=chave: c in ln)
        elif st == "Ttulo1":
            m = re.match(r"Capítulo (\d+)", T)
            if m:
                pg = pagina_de(lambda ln, c=f"Capítulo {m.group(1)}": ln.startswith(c))
            else:
                pg = pagina_de(lambda ln, c=T: ln.upper() == c.upper())
        else:
            m = re.match(r"(\d+\.\d+)\s*(.*)", T)
            num, tit = m.group(1), m.group(2)[:28]
            pg = pagina_de(lambda ln, a=num, b=tit: ln.startswith(a + " " + b) or ln.startswith(a + b))
        if pg is None:
            faltando.append(T); continue
        # resultado do PAGEREF: o w:t entre o separate e o end
        estado, alvo_t = None, None
        for el in h.iter(q("w:fldChar"), q("w:t")):
            if el.tag == q("w:fldChar"):
                estado = el.get(q("w:fldCharType"))
            elif estado == "separate":
                alvo_t = el
        antigo = alvo_t.text
        alvo_t.text = str(pg)
        relatorio.append((T[:70], antigo, pg))

arv.write(str(doc_path), xml_declaration=True, encoding="UTF-8", standalone=True)
mud = sum(1 for _, a, b in relatorio if a != str(b))
print(f"entradas: {len(relatorio)}, alteradas: {mud}, sem página: {faltando}")
for T, a, b in relatorio:
    if a != str(b):
        print(f"  {a:>3} -> {b:<3} {T}")
