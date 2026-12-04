"""Matriz de rastreabilidade: cada parágrafo do original, por seção, e o que aconteceu com ele.

Uso: python matriz.py <original.docx> <novo.docx>  ->  grava matriz.md e matriz.json
"""
import difflib
import json
import re
import sys
import zipfile
from collections import OrderedDict
from pathlib import Path

from lxml import etree

sys.path.insert(0, str(Path(__file__).parent))
from docx_lib import q, texto, estilo
import importlib.util

spec = importlib.util.spec_from_file_location("ver", str(Path(__file__).parent / "verificar.py"))
BASE = Path(__file__).parent
ORIG, NOVO = sys.argv[1], sys.argv[2]
log = json.load(open(BASE / "log_edicao.json", encoding="utf-8"))
MAPA = {k: {int(a): b for a, b in v.items()} for k, v in log["mapa"].items()}

REF = re.compile(r"\b(Figuras?|Tabelas?)\s+(\d+[A-Za-z]?(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+[A-Za-z]?)*)")
PAT_DEPOIS = re.compile(r"\s*(?:,\s*p\.\s*\d+|(?:,\s*)?(?:da|dessa|desta|na|de|do)\s+(?:própria\s+)?(?:patente|US\b|EP\b|documento))")


def eh_patente(grupo, depois):
    return bool(re.search(r"\d+[A-Z]\b", grupo)) or bool(PAT_DEPOIS.match(depois))


def renumerar(txt):
    def sub(m):
        tipo, grupo = m.group(1), m.group(2)
        if eh_patente(grupo, txt[m.end(): m.end() + 40]):
            return m.group(0)
        g = re.sub(r"(\d+)([a-z]?)", lambda n: str(MAPA[tipo[0]][int(n.group(1))]) + n.group(2), grupo)
        return m.group(0).replace(grupo, g)
    return REF.sub(sub, txt)


def corpo(docx):
    with zipfile.ZipFile(docx) as z:
        return etree.fromstring(z.read("word/document.xml")).find(q("w:body"))


def paragrafos_com_secao(b):
    """Parágrafos fora das listas, com a seção (título 1 ou 2) em que estão."""
    out, cap, sec = [], "Elementos pré-textuais", ""
    for p in b.iter(q("w:p")):
        s = estilo(p) or ""
        if s.startswith(("ndicedeilustraes", "Sumrio")):
            continue
        t = texto(p)
        if s == "Ttulo1":
            m = re.match(r"Capítulo\s*(\d+)\s*(.*)", t)
            cap = f"Capítulo {m.group(1)}: {m.group(2)}" if m else t.strip().capitalize()
            sec = ""
        elif s == "Ttulo2":
            m = re.match(r"(\d+\.\d+)\s*(.*)", t)
            sec = f"{m.group(1)} {m.group(2)}" if m else t
        out.append((p, t, cap, sec))
    return out


po, pn = paragrafos_com_secao(corpo(ORIG)), paragrafos_com_secao(corpo(NOVO))
to = [renumerar(t) for _, t, _, _ in po]
tn = [t for _, t, _, _ in pn]
sm = difflib.SequenceMatcher(None, to, tn, autojunk=False)

estado = [None] * len(po)
destino = [None] * len(po)
blocos, inseridos = [], []
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == "equal":
        for k in range(i2 - i1):
            i = i1 + k
            estado[i] = "idêntico" if to[i] == po[i][1] else "idêntico, com remissões renumeradas"
            destino[i] = j1 + k
    elif op == "replace":
        for i in range(i1, i2):
            estado[i] = "reescrito ou intercalado com figuras"
            destino[i] = j1
        blocos.append((i1, i2, j1, j2))
    elif op == "delete":
        for i in range(i1, i2):
            estado[i] = "REMOVIDO"
    elif op == "insert":
        inseridos.append((j1, j2))


def chave_secao(item):
    _, _, cap, sec = item
    return cap if not sec else f"{cap}; seção {sec}"


resumo = OrderedDict()
for i, item in enumerate(po):
    k = chave_secao(item)
    d = resumo.setdefault(k, {"paragrafos": 0, "idêntico": 0, "idêntico, com remissões renumeradas": 0,
                              "reescrito ou intercalado com figuras": 0, "REMOVIDO": 0})
    d["paragrafos"] += 1
    d[estado[i]] += 1

novos_por_secao = OrderedDict()
for j1, j2 in inseridos:
    for j in range(j1, j2):
        novos_por_secao.setdefault(chave_secao(pn[j]), []).append(j)
for i1, i2, j1, j2 in blocos:
    for j in range(j1, j2):
        novos_por_secao.setdefault(chave_secao(pn[j]), [])


def curto(t, n=110):
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + " (…)"


linhas = ["| Seção do original | Parágrafos | Idênticos | Idênticos com remissões renumeradas | Reescritos ou intercalados | Removidos |",
          "|---|---:|---:|---:|---:|---:|"]
for k, d in resumo.items():
    linhas.append(f"| {k} | {d['paragrafos']} | {d['idêntico']} | {d['idêntico, com remissões renumeradas']} | "
                  f"{d['reescrito ou intercalado com figuras']} | {d['REMOVIDO']} |")
tot = {c: sum(d[c] for d in resumo.values()) for c in next(iter(resumo.values()))}
linhas.append(f"| **Total** | **{tot['paragrafos']}** | **{tot['idêntico']}** | **{tot['idêntico, com remissões renumeradas']}** | "
              f"**{tot['reescrito ou intercalado com figuras']}** | **{tot['REMOVIDO']}** |")

det = ["| Nº | Seção | Trecho do original | Na versão visual |", "|---:|---|---|---|"]
for n, (i1, i2, j1, j2) in enumerate(blocos, 1):
    orig = " / ".join(curto(po[i][1], 90) for i in range(i1, i2))
    novo_ = []
    n_cel = 0
    for j in range(j1, j2):
        st = estilo(pn[j][0]) or ""
        if pn[j][0].getparent().tag == q("w:tc"):
            n_cel += 1
            if j + 1 < j2 and pn[j + 1][0].getparent().tag == q("w:tc"):
                continue
            novo_.append(f"[tabela com {n_cel} células]"); n_cel = 0
        elif st == "Legenda":
            novo_.append("legenda: " + curto(tn[j], 60))
        elif st == "Figura":
            novo_.append("[imagem]")
        elif st == "Fonteenota":
            novo_.append(("nota: " if tn[j].startswith("Nota") else "fonte: ") + curto(tn[j].split(":", 1)[1], 50))
        else:
            novo_.append("texto: " + curto(tn[j], 90))
    det.append(f"| {n} | {chave_secao(po[i1])} | {orig} | {'<br>'.join(novo_)} |")

ins = ["| Seção | Elementos novos |", "|---|---|"]
for j1, j2 in inseridos:
    els = []
    for j in range(j1, j2):
        st = estilo(pn[j][0]) or ""
        if st == "Legenda":
            els.append("legenda: " + curto(tn[j], 70))
        elif st == "Figura":
            els.append("[imagem]")
        elif st == "Fonteenota":
            els.append(("nota" if tn[j].startswith("Nota") else "fonte"))
        elif st == "Textodetabela" or pn[j][0].getparent().tag == q("w:tc"):
            continue
        else:
            els.append("texto: " + curto(tn[j], 90))
    # células de tabela aparecem como parágrafos; resume a tabela numa linha
    n_cel = sum(1 for j in range(j1, j2) if pn[j][0].getparent().tag == q("w:tc"))
    if n_cel:
        els.append(f"[tabela com {n_cel} células]")
    ins.append(f"| {chave_secao(pn[j1])} | {'<br>'.join(els)} |")

Path(BASE / "matriz.md").write_text("\n".join(linhas) + "\n\n" + "\n".join(det) + "\n\n" + "\n".join(ins) + "\n", encoding="utf-8")
json.dump({"resumo": resumo, "blocos": blocos, "inseridos": inseridos}, open(BASE / "matriz.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("seções:", len(resumo), "blocos reescritos:", len(blocos), "grupos inseridos:", len(inseridos), tot)
