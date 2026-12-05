"""Texto corrido dos capítulos 1 a 5 em três contagens: todas as palavras; sem as citações entre parênteses
(autor, ano) nem as narrativas autor (ano); e, além disso, sem os tokens com algarismos (números, valores, símbolos
numerados). Uso: python3 metrica_prosa.py <docx>..."""
import re, sys, zipfile
from collections import defaultdict
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
from docx_lib import q, texto, estilo

ANO = r"(?:1[89]\d\d|20\d\d)[a-z]?|\[202-\]"
CIT_PAR = re.compile(r"\((?:[^()]*?(?:" + ANO + r"))(?:;[^()]*?(?:" + ANO + r"))*\)")
CIT_NAR = re.compile(r"(?:[A-ZÀ-Ý][\w'’\-]+(?:\s+(?:de|da|van|der|von|du)\s+[A-ZÀ-Ý][\w\-]+)*"
                     r"(?:,\s+[A-ZÀ-Ý][\w\-]+)*(?:\s+e\s+[A-ZÀ-Ý][\w\-]+)?(?:\s+et al\.)?|de Leva|van der Molen|"
                     r"van Engelhoven|de Looze)\s+\((?:" + ANO + r")(?:;\s*(?:" + ANO + r"))*\)")

def medir(docx):
    b = etree.fromstring(zipfile.ZipFile(docx).read("word/document.xml")).find(q("w:body"))
    cap, out = None, defaultdict(lambda: [0, 0, 0])
    for p in b.iter(q("w:p")):
        st = estilo(p) or ""
        if st.startswith(("Sumrio", "ndicedeilustraes")):
            continue
        t = texto(p)
        if st == "Ttulo1":
            m = re.match(r"Capítulo (\d+)", t)
            cap = int(m.group(1)) if m else None
            continue
        if cap is None or st not in ("", "Primeiropargrafo", "Itemdelista"):
            continue
        if p.getparent().tag != q("w:body"):
            continue
        tot = len(t.split())
        s = CIT_NAR.sub(" ", CIT_PAR.sub(" ", t))
        sem_cit = len(s.split())
        sem_num = len([w for w in s.split() if not re.search(r"\d", w)])
        o = out[cap]; o[0] += tot; o[1] += sem_cit; o[2] += sem_num
    return out

res = {d: medir(d) for d in sys.argv[1:]}
for d, r in res.items():
    t = [sum(v[i] for v in r.values()) for i in range(3)]
    print(Path(d).name, dict(sorted((k, v) for k, v in r.items())), "total", t)
