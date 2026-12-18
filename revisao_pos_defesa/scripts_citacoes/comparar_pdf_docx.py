"""Compara a sequência de palavras do PDF enviado com o texto do DOCX (document.xml)."""
import re, sys, difflib
from lxml import etree
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
xml, pdftxt = sys.argv[1], sys.argv[2]
arv = etree.parse(xml)
corpo = arv.getroot().find(W + "body")
paras = []
for p in corpo.iter(W + "p"):
    s = "".join(t.text or "" for t in p.iter(W + "t", M + "t"))
    paras.append(s)
doc = "\n".join(paras)
pdf = open(pdftxt, encoding="utf-8").read()
# junta hifenização de fim de linha (letra-\n letra minúscula)
pdf = re.sub(r"(\w)-\n\s*([a-zà-ú])", r"\1\2", pdf)
tok = lambda s: re.findall(r"[A-Za-zÀ-ÿ]+|\d+", s)
a, b = tok(doc), tok(pdf)
print("palavras docx", len(a), "pdf", len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == "equal":
        continue
    da, db = " ".join(a[i1:i2]), " ".join(b[j1:j2])
    # ignora números de página e cabeçalhos isolados
    if op == "insert" and re.fullmatch(r"(\d+|CAPÍTULO \d+ [A-ZÇÃÕÉÍÓÚÂÊ ]+ \d+|REFERÊNCIAS \d+|[A-ZÇÃÕÉÍÓÚÂÊ ]+)", db.strip()):
        continue
    n += 1
    ctx = " ".join(a[max(0, i1 - 6):i1])
    print(f"{op:7s} | ...{ctx} | DOCX: {da[:150]!r} | PDF: {db[:150]!r}")
print("diferenças relevantes:", n)
