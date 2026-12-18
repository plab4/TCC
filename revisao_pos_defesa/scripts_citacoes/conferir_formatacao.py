"""Confere, caractere a caractere, que a formatação dos runs só mudou nos 'et al.' (ganho de w:i e w:iCs).

Uso: python3 -I conferir_formatacao.py <document.xml antigo> <document.xml novo>
Nos parágrafos sem troca de texto, compara posição a posição. Nos parágrafos com troca de texto,
alinha os dois textos (difflib) e exige que os caracteres novos herdem a formatação do run em que
entraram. Também compara a contagem de elementos que não são texto (marcas, campos, desenhos)."""
import difflib
import re
import sys
from collections import Counter

from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def limpa(rpr):
    if rpr is None:
        return ""
    return re.sub(r' xmlns:\w+="[^"]+"', "", etree.tostring(rpr, encoding="unicode"))


def sem_italico(s):
    return s.replace("<w:i/>", "").replace("<w:iCs/>", "").replace("<w:rPr></w:rPr>", "").replace("<w:rPr/>", "")


def carac(raiz):
    out = []
    for p in raiz.find(W + "body").iter(W + "p"):
        cs = []
        for r in p.iter(W + "r"):
            s = limpa(r.find(W + "rPr"))
            for t in r.findall(W + "t"):
                for ch in (t.text or ""):
                    cs.append((ch, s))
        out.append(cs)
    return out


def em_et_al(txt, j):
    return any(txt[x:x + 6] == "et al." and x <= j < x + 6 for x in range(max(0, j - 5), j + 1))


ra_, rb_ = etree.parse(sys.argv[1]).getroot(), etree.parse(sys.argv[2]).getroot()
a, b = carac(ra_), carac(rb_)
assert len(a) == len(b)
prob = ganhou = 0
for i, (pa, pb) in enumerate(zip(a, b)):
    ta = "".join(c for c, _ in pa)
    tb = "".join(c for c, _ in pb)
    pares = []
    if ta == tb:
        pares = [(k, k) for k in range(len(ta))]
        novos = []
    else:
        sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
        novos = []
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                pares += [(i1 + k, j1 + k) for k in range(i2 - i1)]
            else:
                novos += list(range(j1, j2))
    for ka, kb in pares:
        fa, fb = pa[ka][1], pb[kb][1]
        if fa == fb:
            continue
        if em_et_al(tb, kb) and sem_italico(fb) == sem_italico(fa) and "<w:i/>" in fb and "<w:i/>" not in fa:
            if tb[kb:kb + 6] == "et al.":
                ganhou += 1
            continue
        prob += 1
        if prob < 10:
            print("formatação inesperada:", i, repr(tb[max(0, kb - 20):kb + 20]), fa, "->", fb)
    for kb in novos:
        fb = pb[kb][1]
        vizinho = pb[kb - 1][1] if kb > 0 else (pb[kb + 1][1] if kb + 1 < len(pb) else "")
        if em_et_al(tb, kb):
            ok = "<w:i/>" in fb
        else:
            ok = fb == vizinho or (kb + 1 < len(pb) and fb == pb[kb + 1][1])
        if not ok:
            prob += 1
            if prob < 10:
                print("caractere novo com formatação inesperada:", i, repr(tb[max(0, kb - 20):kb + 20]), fb)
conta = lambda raiz: Counter(etree.QName(e).localname for e in raiz.iter() if isinstance(e.tag, str)
                             and etree.QName(e).localname not in ("r", "t", "rPr", "i", "iCs"))
ca, cb = conta(ra_), conta(rb_)
difs = {k: (ca[k], cb[k]) for k in set(ca) | set(cb) if ca[k] != cb[k]}
print("diferenças de formatação fora do previsto:", prob,
      "| et al. que ganharam itálico:", ganhou,
      "| outros elementos com contagem diferente:", difs or "nenhum")
