"""Lista as linhas do PDF cujas palavras não aparecem em sequência no texto do DOCX (sentido inverso da comparação)."""
import re, sys
from lxml import etree
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
xml, pdftxt = sys.argv[1], sys.argv[2]
raiz = etree.parse(xml).getroot()
tok = lambda s: re.findall(r"[A-Za-zÀ-ÿ]+|\d+", s)
paras = []
for p in raiz.iter(W + "p"):
    paras.append("".join(t.text or "" for t in p.iter(W + "t", M + "t")))
D = " " + " ".join(tok(" \n ".join(paras))) + " "
pags = open(pdftxt, encoding="utf-8").read().split("\f")
n = 0
for ip, pg in enumerate(pags, 1):
    for l in pg.split("\n"):
        s = l.strip()
        tk = tok(re.sub(r"-$", "", s))
        if len(tk) < 4:
            continue
        # remove a 1a e a última palavra (podem estar hifenizadas)
        miolo = tk[1:-1]
        if len(miolo) < 3:
            continue
        if " " + " ".join(miolo) + " " not in D:
            n += 1
            print(f"p.{ip}: {s[:140]}")
print("linhas sem correspondência:", n)
