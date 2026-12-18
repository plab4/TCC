"""Confere que cada chamada de citação tem entrada nas Referências (mesmo primeiro autor e mesmo ano)
e que cada entrada é citada. Uso: python3 -I conferir_referencias.py <document.xml>"""
import re
import sys

from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
raiz = etree.parse(sys.argv[1]).getroot()
ps = ["".join(x.text or "" for x in p.iter(W + "t")) for p in raiz.find(W + "body").iter(W + "p")]
ref = max(i for i, t in enumerate(ps) if t.strip() == "Referências")
entradas = []
for t in ps[ref + 1:]:
    if not t.strip():
        continue
    m = re.match(r"^([^,.]+?)(?:,|\.)", t)
    entradas.append((m.group(1).strip().upper(), re.findall(r"(?:19|20)\d\d[ab]?|\[202-\]", t)))
texto = " ".join(ps[:ref])
ANO = r"((?:1[89]\d\d|20\d\d)[a-z]?|\[20\d-\])"
chaves = []
for g in re.findall(r"\(([^()]*?(?:1[89]\d\d|20\d\d|\[20\d-\])[a-z]?[^()]*?)\)", texto):
    pos = 0
    for m in re.finditer(r", " + ANO + r"(?:, p\. \d+)?", g):
        item = g[pos:m.start()]
        chaves.append((item.split(";")[0].replace(" et al.", "").strip(), m.group(1), "par"))
        pos = m.end() + 1
padrao_nar = (r"([A-ZÁÉÍÓÚÄÖÜ][\w'’\-]+(?: der [A-Z]\w+| [A-Z]\w+)?)(?:, [A-Z][\w]+)*"
              r"(?: e [A-Z][\w]+)?(?: et al\.)? \(" + ANO)
for m in re.finditer(padrao_nar, texto):
    chaves.append((m.group(1), m.group(2), "nar"))
sem = [c for c in chaves if not any(e[0] == c[0].upper() and c[1] in e[1] for e in entradas)]
usadas = {(n.upper(), a) for n, a, _ in chaves}
citadas = sum(1 for e in entradas if any((e[0], a) in usadas for a in e[1]))
print(f"chamadas: {len(chaves)} (entre parênteses {sum(c[2] == 'par' for c in chaves)}, "
      f"no texto {sum(c[2] == 'nar' for c in chaves)}) | sem entrada: {sem or 'nenhuma'} | "
      f"entradas citadas: {citadas} de {len(entradas)}")
