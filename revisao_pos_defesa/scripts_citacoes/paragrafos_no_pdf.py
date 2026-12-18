"""Verifica se cada parágrafo do DOCX fora de tabelas aparece, como sequência contígua de palavras, no texto do PDF."""
import re, sys
from lxml import etree
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
xml, pdftxt = sys.argv[1], sys.argv[2]
corpo = etree.parse(xml).getroot().find(W + "body")
pdf = open(pdftxt, encoding="utf-8").read()
linhas = []
for l in pdf.split("\n"):
    s = l.strip()
    if re.fullmatch(r"\d{1,3}", s):
        continue
    if re.fullmatch(r"(CAPÍTULO \d+\. .+|REFERÊNCIAS|APÊNDICE.*)\s+\d{1,3}", s):
        continue
    linhas.append(l)
pdf = "\n".join(linhas).replace("\f", "\n")
pdf = re.sub(r"(\w)-\n\s*([a-zà-ú])", r"\1\2", pdf)
tok = lambda s: re.findall(r"[A-Za-zÀ-ÿ]+|\d+", s)
P = " " + " ".join(tok(pdf)) + " "
falta = 0
total = 0
for p in corpo.iter(W + "p"):
    if any(a.tag == W + "tbl" for a in p.iterancestors()):
        continue
    s = "".join(t.text or "" for t in p.iter(W + "t"))
    tk = tok(s)
    if len(tk) < 6:
        continue
    total += 1
    alvo = " " + " ".join(tk) + " "
    if alvo not in P:
        # tenta por pedaços de 12 palavras para localizar a divergência
        ruins = []
        for k in range(0, len(tk), 12):
            ped = " " + " ".join(tk[k:k + 12]) + " "
            if ped not in P:
                ruins.append(" ".join(tk[k:k + 12]))
        if ruins:
            falta += 1
            print("NÃO ACHADO:", s[:110].replace("\n", " "), "||", ruins[:3])
print("parágrafos testados", total, "com divergência", falta)
