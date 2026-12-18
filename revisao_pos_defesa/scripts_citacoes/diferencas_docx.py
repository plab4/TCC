"""Compara dois document.xml parágrafo a parágrafo: texto e itálico por caractere; lista cada diferença."""
import sys, difflib
from lxml import etree
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def paras(xml):
    corpo = etree.parse(xml).getroot().find(W + "body")
    saida = []
    for p in corpo.iter(W + "p"):
        txt, ital = "", ""
        for r in p.iter(W + "r"):
            rpr = r.find(W + "rPr")
            it = rpr is not None and rpr.find(W + "i") is not None
            for t in r.findall(W + "t"):
                s = t.text or ""
                txt += s
                ital += ("I" if it else "-") * len(s)
        saida.append((txt, ital, etree.tostring(p.find(W + "pPr")) if p.find(W + "pPr") is not None else b""))
    return saida
a, b = paras(sys.argv[1]), paras(sys.argv[2])
assert len(a) == len(b), (len(a), len(b))
nt = ni = npp = 0
for i, ((ta, ia, pa), (tb, ib, pb)) in enumerate(zip(a, b)):
    if pa != pb:
        npp += 1
        print(f"[{i}] pPr mudou")
    if ta != tb:
        nt += 1
        sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != "equal":
                print(f"[{i}] TEXTO {op}: {ta[max(0,i1-25):i2+25]!r} -> {tb[max(0,j1-25):j2+25]!r}")
    elif ia != ib:
        ni += 1
        mud = [k for k in range(len(ia)) if ia[k] != ib[k]]
        trechos = []
        k0 = mud[0]; prev = mud[0]
        for k in mud[1:] + [None]:
            if k is None or k != prev + 1:
                trechos.append(tb[k0:prev + 1] + ("(+I)" if ib[k0] == "I" else "(-I)"))
                if k is not None:
                    k0 = k
            if k is not None:
                prev = k
        print(f"[{i}] ITÁLICO: {trechos}")
print(f"parágrafos com texto alterado: {nt}; só itálico alterado: {ni}; pPr alterado: {npp}")
