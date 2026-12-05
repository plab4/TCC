"""Despejo compacto do corpo (capítulos 1 a 5): parágrafos com estilo e marcas de elementos protegidos, tabelas por linha."""
import re, sys, zipfile
sys.path.insert(0, ".")
from lxml import etree
from docx_lib import q, texto, estilo
sys.path.insert(0, "../enxuto")
from editar2 import marcar
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
src = sys.argv[1]
corpo = etree.fromstring(zipfile.ZipFile(src).read("word/document.xml")).find(q("w:body"))
CUR = {"Normal": "N", "Primeiropargrafo": "P", "Legenda": "L", "Fonteenota": "F", "Equao": "Q", "Ttulo1": "H1", "Ttulo2": "H2",
       "Figura": "G", "Textodetabela": "c"}
dentro, n, nt = False, 0, 0
for el in corpo:
    if el.tag == q("w:p"):
        t = texto(el); s = estilo(el) or "Normal"
        if s == "Ttulo1" and t.startswith("Capítulo 1"): dentro = True
        if s == "Ttulo1" and t.startswith("Referências"): dentro = False
        if not dentro: continue
        n += 1
        fl = "".join(k for k, tag in (("f", "w:fldSimple"), ("f", "w:fldChar"), ("b", "w:bookmarkStart"), ("d", "w:drawing"), ("n", "w:footnoteReference"), ("h", "w:hyperlink")) if el.find(".//" + q(tag)) is not None)
        if el.find(".//" + M + "oMath") is not None:
            fl += "m"
            mt = "".join(x.text or "" for x in el.iter(M + "t"))
            t = t + " ⟦" + mt[:160] + "⟧"
        if s in ("Normal", "Primeiropargrafo") and "m" not in fl and "f" not in fl:
            t = marcar(el)[0]
        print(f"[{n}] {CUR.get(s, s)}{'{'+fl+'}' if fl else ''} {t}")
    elif el.tag == q("w:tbl") and dentro:
        nt += 1
        rows = el.findall(q("w:tr"))
        print(f"[T{nt}] TABELA {len(rows)} linhas")
        for tr in rows:
            cels = [" ".join(texto(p) for p in tc.iter(q("w:p"))) for tc in tr.findall(q("w:tc"))]
            print("   | " + " | ".join(cels))
