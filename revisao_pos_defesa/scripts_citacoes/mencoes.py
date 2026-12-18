"""Procura menções a autores das Referências sem data logo em seguida, citações diretas entre aspas e 'et al' sem ponto."""
import sys, re
from lxml import etree
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
raiz = etree.parse(sys.argv[1]).getroot()
corpo = raiz.find(W + "body")
nomes = ["Agência Brasil","Arakelian","Atia","Bär","Barsotti","Bouteraa","Brent","Leva","Looze","Doyle","Exoskeleton Report",
         "Gopura","Grazi","Gull","Herder","Kim","Manoel","Mizera","Moeller","Näf","Nasr","Nguyen","Obukhov","Okabe","Palazzi",
         "Perry","Rahman","Reyes","Seidler","Shen","Spada","suitX","Molen","Engelhoven","Wu","Yoon","Zeiaee","Kazerooni","Brittes"]
paras = []
for p in corpo.iter(W + "p"):
    txt = "".join(t.text or "" for t in p.iter(W + "t"))
    paras.append(txt)
inicio_ref = max(i for i, t in enumerate(paras) if t.strip() == "Referências")
for i, txt in enumerate(paras[:inicio_ref]):
    for n in nomes:
        for m in re.finditer(r"\b" + re.escape(n) + r"\b", txt):
            depois = txt[m.end():m.end() + 45]
            # considera citado se aparecer um ano em até 45 caracteres
            if not re.search(r"(1[89]\d\d|20\d\d|\[20\d-\])", depois):
                print(f"{i}: SEM DATA: ...{txt[max(0,m.start()-60):m.end()+45]}...")
    for m in re.finditer(r"[“\"«]([^”\"»]{15,})[”\"»]", txt):
        print(f"{i}: ASPAS: {m.group(0)[:120]}")
    for m in re.finditer(r"et al(?!\.)", txt):
        print(f"{i}: ET AL SEM PONTO: {txt[max(0,m.start()-30):m.end()+10]}")
print("parágrafo das Referências:", inicio_ref)
