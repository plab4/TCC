"""Lista cada ocorrência de 'et al.' no document.xml e diz se o run está em itálico."""
import sys, re
from lxml import etree
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
raiz = etree.parse(sys.argv[1]).getroot()
def ital(r):
    rpr = r.find(W + "rPr")
    if rpr is None:
        return False
    i = rpr.find(W + "i")
    return i is not None and i.get(W + "val", "true") not in ("0", "false")
cont = {"it": 0, "rom": 0, "misto": 0}
for p in raiz.iter(W + "p"):
    rs = [r for r in p.iter(W + "r") if r.find(W + "t") is not None]
    txt = ""
    mapa = []
    for r in rs:
        t = "".join(x.text or "" for x in r.findall(W + "t"))
        for ch in t:
            mapa.append(ital(r))
        txt += t
    for m in re.finditer(r"et al\.", txt):
        flags = set(mapa[m.start():m.end()])
        k = "it" if flags == {True} else "rom" if flags == {False} else "misto"
        cont[k] += 1
        if k != "rom":
            print(k, "|", txt[max(0, m.start() - 40):m.end() + 10])
print(cont)
