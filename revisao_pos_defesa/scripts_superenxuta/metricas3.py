"""Conta palavras por capítulo e por seção: texto corrido (Normal, Primeiropargrafo e Itemdelista fora de tabelas),
legendas e notas/fontes, separadamente. Uso: python metricas3.py <docx> [<docx> ...]"""
import re
import sys
import zipfile
from collections import OrderedDict
from lxml import etree
sys.path.insert(0, ".")
from docx_lib import q, texto, estilo

CORRIDO = {"Normal", "Primeiropargrafo", "Itemdelista"}


def contar(docx):
    corpo = etree.fromstring(zipfile.ZipFile(docx).read("word/document.xml")).find(q("w:body"))
    cap, sec = None, None
    por_cap = OrderedDict(); por_sec = OrderedDict()
    for el in corpo:
        if el.tag != q("w:p"):
            continue  # tabelas (equações e tabelas de dados) não entram
        s = estilo(el) or "Normal"
        t = texto(el)
        if s == "Ttulo1":
            m = re.match(r"Capítulo (\d)", t)
            cap = int(m.group(1)) if m else None
            sec = f"{cap}" if cap else None
            continue
        if s == "Ttulo2" and cap:
            sec = re.match(r"(\d+\.\d+)", t).group(1)
            continue
        if cap is None:
            continue
        n = len(t.split())
        if s in CORRIDO:
            k = "corrido"
        elif s == "Legenda":
            k = "legenda"
        elif s == "Fonteenota":
            k = "nota" if t.startswith("Nota") else "fonte"
        else:
            continue
        por_cap.setdefault(cap, {"corrido": 0, "legenda": 0, "nota": 0, "fonte": 0})[k] += n
        por_sec.setdefault(sec, {"corrido": 0, "legenda": 0, "nota": 0, "fonte": 0})[k] += n
    return por_cap, por_sec


if __name__ == "__main__":
    for d in sys.argv[1:]:
        pc, ps = contar(d)
        print(d)
        tot = {"corrido": 0, "legenda": 0, "nota": 0, "fonte": 0}
        for c, v in pc.items():
            print(f"  cap {c}: {v}")
            for k in tot: tot[k] += v[k]
        print("  total:", tot)
        for s, v in ps.items():
            print(f"    {s}: {v}")
