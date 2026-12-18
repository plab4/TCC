"""Confere, caractere a caractere, que a formatação dos runs só mudou nos 'et al.' (ganho de w:i e w:iCs)
e que os parágrafos sem troca de texto têm XML idêntico, a menos desses runs."""
import sys, re
from lxml import etree
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def carac(xml):
    corpo = etree.parse(xml).getroot().find(W + "body")
    out = []
    for p in corpo.iter(W + "p"):
        cs = []
        for r in p.iter(W + "r"):
            rpr = r.find(W + "rPr")
            s = etree.tostring(rpr).decode() if rpr is not None else ""
            s = re.sub(r' xmlns:\w+="[^"]+"', "", s)
            for t in r.findall(W + "t"):
                for ch in (t.text or ""):
                    cs.append((ch, s))
        out.append(cs)
    return out
a, b = carac(sys.argv[1]), carac(sys.argv[2])
prob = 0
ok_etal = 0
for i, (pa, pb) in enumerate(zip(a, b)):
    ta = "".join(c for c, _ in pa); tb = "".join(c for c, _ in pb)
    if ta != tb:
        continue  # parágrafos com troca de texto: conferidos à parte
    for k, ((ca, ra), (cb, rb)) in enumerate(zip(pa, pb)):
        if ra != rb:
            dentro = any(tb[j:j + 6] == "et al." and j <= k < j + 6 for j in range(max(0, k - 5), k + 1))
            esperado = rb == (ra.replace("<w:rPr/>", "") if ra else "") or rb in ("<w:rPr><w:i/><w:iCs/></w:rPr>",)
            if not (dentro and esperado):
                prob += 1
                if prob < 10:
                    print("formatação inesperada:", i, k, tb[max(0,k-20):k+20], ra, "->", rb)
            elif tb[k] == "e" and tb[k:k+6] == "et al.":
                ok_etal += 1
print("diferenças de formatação fora do previsto:", prob, "| et al. que ganharam itálico (parágrafos sem troca de texto):", ok_etal)
