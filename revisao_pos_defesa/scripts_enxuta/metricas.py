"""Contagem de palavras por seção, antes e depois, e nos parágrafos alterados (log_enxuto.json).

Uso: python metricas.py [versao_visual.docx] [versao_enxuta.docx] > metricas.txt
"""
import re, sys, zipfile, json
sys.path.insert(0, ".")
from lxml import etree
from docx_lib import q, texto, estilo
from collections import OrderedDict, defaultdict

def contagem(f):
    b = etree.fromstring(zipfile.ZipFile(f).read("word/document.xml")).find(q("w:body"))
    cap, sec = None, None
    d = OrderedDict()
    for p in b.iter(q("w:p")):
        s = estilo(p) or "Normal"
        if s.startswith(("ndicedeilustraes", "Sumrio")): continue
        t = texto(p)
        if s == "Ttulo1":
            m = re.match(r"Capítulo\s*(\d+)", t); cap = m.group(1) if m else None; sec = f"{cap} (abertura)" if cap else None
            continue
        if s == "Ttulo2":
            m = re.match(r"(\d+\.\d+)", t); sec = m.group(1) if m else sec
            continue
        if cap is None: continue
        cls = "corrido" if s in ("Normal", "Primeiropargrafo") and p.getparent().tag != q("w:tc") else \
              "notas" if s in ("Legenda", "Fonteenota") else "outros"
        d.setdefault(sec, defaultdict(int))[cls] += len(t.split())
    return d
antes = sys.argv[1] if len(sys.argv) > 1 else "../visual/teste6.docx"
depois = sys.argv[2] if len(sys.argv) > 2 else "enx5.docx"
a, b = contagem(antes), contagem(depois)
print("| Seção | Texto corrido antes | depois | variação | Legendas e notas antes | depois |")
print("|---|---:|---:|---:|---:|---:|")
tot = defaultdict(lambda: [0, 0, 0, 0])
for sec in a:
    x, y = a[sec]["corrido"], b.get(sec, {}).get("corrido", 0)
    xn, yn = a[sec]["notas"], b.get(sec, {}).get("notas", 0)
    cap = sec.split(".")[0].split(" ")[0]
    for k, v in zip(range(4), (x, y, xn, yn)): tot[cap][k] += v
    if x != y or xn != yn:
        print(f"| {sec} | {x} | {y} | {(y - x) / x * 100:+.1f}% | {xn} | {yn} |")
print()
for cap in ("2", "3", "4"):
    x, y, xn, yn = tot[cap]
    print(f"capítulo {cap}: corrido {x} -> {y} ({(y - x) / x * 100:+.1f}%); legendas e notas {xn} -> {yn} ({yn - xn:+d})")
x = tot["2"][0] + tot["3"][0]; y = tot["2"][1] + tot["3"][1]
print(f"capítulos 2 e 3: corrido {x} -> {y} ({(y - x) / x * 100:+.1f}%)")
x = sum(v[0] for v in tot.values()); y = sum(v[1] for v in tot.values())
print(f"documento (caps. 1 a 5): corrido {x} -> {y} ({(y - x) / x * 100:+.1f}%)")
log = json.load(open("log_enxuto.json", encoding="utf-8"))["edicoes"]
w = lambda s: len(re.sub(r"⟨/?(?:i|b|sub|sup)⟩", "", s or "").split())
por = defaultdict(lambda: [0, 0])
for r in log:
    if r["tipo"] == "estilo": continue
    c = r["secao"].split(".")[0].replace("Capítulo ", "")
    alvo = "notas" if r["estilo"] in ("Legenda", "Fonteenota") else "corrido"
    por[(c, alvo)][0] += w(r["antes"]); por[(c, alvo)][1] += w(r["depois"])
for k in sorted(por):
    x, y = por[k]; print(f"parágrafos alterados, cap. {k[0]}, {k[1]}: {x} -> {y} ({(y - x) / x * 100:+.1f}%)")
x = sum(v[0] for k, v in por.items() if k[1] == "corrido"); y = sum(v[1] for k, v in por.items() if k[1] == "corrido")
print(f"parágrafos alterados de texto corrido (todos): {x} -> {y} ({(y - x) / x * 100:+.1f}%)")
x = sum(v[0] for k, v in por.items() if k[1] == "corrido" and k[0] in ("2", "3")); y = sum(v[1] for k, v in por.items() if k[1] == "corrido" and k[0] in ("2", "3"))
print(f"parágrafos alterados de texto corrido, caps. 2 e 3: {x} -> {y} ({(y - x) / x * 100:+.1f}%)")
