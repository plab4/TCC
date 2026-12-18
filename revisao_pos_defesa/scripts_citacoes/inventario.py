"""Inventário das chamadas de citação no document.xml: parágrafo, estilo, local (corpo/tabela/nota) e trecho."""
import sys, re
from lxml import etree
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
W14 = "{http://schemas.microsoft.com/office/word/2010/wordml}"
raiz = etree.parse(sys.argv[1]).getroot()
corpo = raiz.find(W + "body")
AUT = r"(?:[A-ZÁÉÍÓÚÂÊÔÃÕÄËÏÖÜ][\w'’\-]+|de|van|von|der|e|et al\.|suitX|Exoskeleton Report|Agência Brasil|Ben|McPhee)"
pat_par = re.compile(r"\(([^()]*?(?:1[89]\d\d|20\d\d|\[20\d-\])[a-z]?[^()]*?)\)")
pat_nar = re.compile(r"((?:[A-ZÁÉÍÓÚÄÖÜa-z][\w'’\-]*[ ,;]*(?:e |et al\. )?){1,5})\((1[89]\d\d|20\d\d|\[20\d-\])[a-z]?[^()]*\)")
estilos = {}
for p in corpo.iter(W + "p"):
    txt = "".join(t.text or "" for t in p.iter(W + "t"))
    if not txt.strip():
        continue
    ps = p.find(W + "pPr/" + W + "pStyle")
    est = ps.get(W + "val") if ps is not None else "-"
    loc = "tab" if any(a.tag == W + "tbl" for a in p.iterancestors()) else "corpo"
    achados = []
    for m in re.finditer(r"\((?:[^()]|\([^()]*\))*?\)", txt):
        s = m.group(0)
        if re.search(r"(1[89]\d\d|20\d\d|\[20\d-\])[a-z]?", s) and re.search(r"[A-Za-zÀ-ÿ]{3,}", s):
            achados.append(("par", s))
    for m in re.finditer(r"([A-Za-zÀ-ÿ\.,; ]{0,60})\((1[89]\d\d|20\d\d|\[20\d-\])[a-z]?(?:, [^()]*)?\)", txt):
        achados.append(("nar", m.group(0).strip()))
    if achados:
        pid = p.get(W14 + "paraId")
        print(f"[{pid}] {est} {loc}")
        for k, s in achados:
            print(f"    {k}: {s}")
