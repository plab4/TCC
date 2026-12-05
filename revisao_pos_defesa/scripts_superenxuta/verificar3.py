"""Conferências de integridade da versão superenxuta contra a versão enxuta de entrada.

Uso: python3 verificar3.py <entrada.docx> <saida.docx>
Cada conferência imprime a contagem do que encontrou; nada é dado como aprovado sem a contagem.
"""
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

from lxml import etree

sys.path.insert(0, str(Path(__file__).parent))
from docx_lib import q, texto, estilo  # noqa: E402

ENT, SAI = sys.argv[1], sys.argv[2]


def corpo(docx):
    with zipfile.ZipFile(docx) as z:
        return etree.fromstring(z.read("word/document.xml")).find(q("w:body"))


def eh_lista(p):
    return (estilo(p) or "").startswith(("ndicedeilustraes", "Sumrio"))


def secoes(b):
    """Lista (parágrafo, capítulo) fora das listas, com capítulo 6 para o que vem depois de REFERÊNCIAS."""
    out, cap = [], 0
    for p in b.iter(q("w:p")):
        if eh_lista(p):
            continue
        t = texto(p)
        if estilo(p) == "Ttulo1":
            m = re.match(r"Capítulo (\d+)", t)
            cap = int(m.group(1)) if m else (6 if t.strip().upper().startswith("REFER") else cap)
        out.append((p, cap))
    return out


be, bs = corpo(ENT), corpo(SAI)
se, ss = secoes(be), secoes(bs)
CORRIDO = ("", "Primeiropargrafo", "Itemdelista")

# ------------------------------------------------------------------ 1. equações
def omaths(b):
    return [etree.tostring(m) for m in b.iter(q("m:oMath"))]


def numeros_eq(b):
    s = []
    for p in b.iter(q("w:p")):
        m = re.fullmatch(r"\s*\((\d{1,3})\)\s*", texto(p))
        if m and estilo(p) == "Equao":
            s.append(int(m.group(1)))
    return s


eo, en = omaths(be), omaths(bs)
print(f"[1] equações m:oMath: entrada {len(eo)}, saída {len(en)}; sequência idêntica byte a byte: {eo == en}")
ne, ns = numeros_eq(be), numeros_eq(bs)
print(f"    números de equação: entrada {len(ne)}, saída {len(ns)}; iguais: {ne == ns}; "
      f"contínuos de 1 a {len(ns)}: {ns == list(range(1, len(ns) + 1))}")

# ------------------------------------------------------------------ 2. legendas, SEQ e listas
def legendas(b, tipo):
    out = []
    for p in b.iter(q("w:p")):
        if estilo(p) != "Legenda":
            continue
        instr = " ".join(f.get(q("w:instr")) or "" for f in p.iter(q("w:fldSimple")))
        instr += " ".join(i.text or "" for i in p.iter(q("w:instrText")))
        if f"SEQ {tipo}" in instr:
            m = re.match(rf"{tipo} (\d+) – ", texto(p))
            out.append(int(m.group(1)) if m else None)
    return out


for tipo in ("Figura", "Tabela"):
    le, ls = legendas(be, tipo), legendas(bs, tipo)
    entradas = [p for p in bs.iter(q("w:p")) if (estilo(p) or "").startswith("ndicedeilustraes")
                and texto(p).startswith(tipo + " ")]
    print(f"[2] {tipo}: legendas na entrada {len(le)}, na saída {len(ls)}; números da saída contínuos: "
          f"{ls == list(range(1, len(ls) + 1))}; entradas na lista: {len(entradas)}")

# ------------------------------------------------------------------ 3. remissões a figuras, tabelas, equações e seções
REF = re.compile(r"\b(Figuras?|Tabelas?)\s+(\d+[A-Za-z]?(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+[A-Za-z]?)*)")
PAT_DEPOIS = re.compile(r"\s*(?:,\s*p\.\s*\d+|(?:,\s*)?(?:da|dessa|desta|na|de|do|das)\s+(?:própria\s+)?"
                        r"(?:patente|US\b|EP\b|documento))")


def numeros_grupo(g):
    out = []
    for a, sep, b_ in re.findall(r"(\d+)[A-Za-z]?(?:\s+(a)\s+(\d+))?", g):
        out.append(int(a))
    partes = re.findall(r"(\d+)[a-z]?", g)
    if re.search(r"\d+[a-z]?\s+a\s+\d+", g):
        nums = [int(x) for x in partes]
        out = []
        toks = re.split(r"(\s+a\s+|\s*,\s*|\s+e\s+)", g)
        prev = None
        intervalo = False
        for t in toks:
            if re.fullmatch(r"\s+a\s+", t):
                intervalo = True
                continue
            m = re.match(r"(\d+)", t.strip())
            if not m:
                continue
            n = int(m.group(1))
            if intervalo and prev is not None:
                out.extend(range(prev + 1, n + 1))
                intervalo = False
            else:
                out.append(n)
            prev = n
    return out


def citacoes(lista, tipo_alvo):
    """Primeira citação (índice) de cada número de figura ou tabela fora das legendas e notas."""
    prim, todos = {}, Counter()
    for i, (p, cap) in enumerate(lista):
        if estilo(p) in ("Legenda",):
            continue
        t = texto(p)
        for m in REF.finditer(t):
            if not m.group(1).startswith(tipo_alvo):
                continue
            if PAT_DEPOIS.match(t[m.end(): m.end() + 40]) or re.search(r"\d+[A-Z]\b", m.group(2)):
                continue
            for n in numeros_grupo(m.group(2)):
                todos[n] += 1
                prim.setdefault(n, i)
    return prim, todos


for tipo in ("Figura", "Tabela"):
    prim, todos = citacoes(ss, tipo)
    pos_leg = {}
    for i, (p, cap) in enumerate(ss):
        if estilo(p) == "Legenda":
            m = re.match(rf"{tipo} (\d+) – ", texto(p))
            if m:
                pos_leg[int(m.group(1))] = i
    inexistentes = sorted(n for n in todos if n not in pos_leg)
    nao_citadas = sorted(n for n in pos_leg if n not in todos)
    depois = sorted(n for n in pos_leg if n in prim and prim[n] > pos_leg[n])
    print(f"[3] {tipo}: citadas que não existem: {inexistentes}; sem citação no texto: {nao_citadas}; "
          f"primeira citação depois da legenda: {depois}")
    for n in depois:
        print(f"      {tipo} {n}: primeira citação no parágrafo {prim[n]}, legenda no {pos_leg[n]}: "
              f"«{texto(ss[prim[n]][0])[:100]}»")

eqs = Counter()
for p, cap in ss:
    for m in re.finditer(r"Equaç(?:ão|ões)\s+((?:\(\d+\)(?:\s*(?:,|e|a)\s*)?)+)", texto(p)):
        for a, b_ in re.findall(r"\((\d+)\)(?:\s*a\s*\((\d+)\))?", m.group(1)):
            eqs[int(a)] += 1
            if b_:
                for n in range(int(a) + 1, int(b_) + 1):
                    eqs[n] += 1
print(f"[3] Equação: remissões a números inexistentes: {sorted(n for n in eqs if n not in ns)}; "
      f"equações nunca citadas por número: {len([n for n in ns if n not in eqs])} (contagem informativa)")

titulos = set()
for p, cap in ss:
    if estilo(p) in ("Ttulo2", "Ttulo3"):
        m = re.match(r"(\d+(?:\.\d+)+)", texto(p))
        if m:
            titulos.add(m.group(1))
sec_ref = Counter()
for p, cap in ss:
    if estilo(p) in ("Ttulo1", "Ttulo2", "Ttulo3"):
        continue
    for m in re.finditer(r"\bseç(?:ão|ões)\s+(\d+\.\d+(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+\.\d+)*)", texto(p)):
        for s in re.findall(r"\d+\.\d+", m.group(1)):
            sec_ref[s] += 1
print(f"[3] seção: títulos numerados {len(titulos)}; remissões a seções inexistentes: "
      f"{sorted(s for s in sec_ref if s not in titulos)}")
cap_ref = Counter()
for p, cap in ss:
    for m in re.finditer(r"\bcapítulos?\s+(\d+)", texto(p)):
        cap_ref[int(m.group(1))] += 1
print(f"    remissões a capítulos: {dict(cap_ref)}")

# ------------------------------------------------------------------ 4. travessões e meias-riscas
problema = []
for p, cap in ss:
    st = estilo(p) or ""
    if st in ("Legenda",) or eh_lista(p) or not 1 <= cap <= 5:
        continue
    t = texto(p)
    if "—" in t or ("–" in t and st != "Legenda"):
        problema.append((st, t[:120]))
print(f"[4] parágrafos dos capítulos 1 a 5, fora das legendas, com U+2014 ou U+2013: {len(problema)}")
for st, t in problema:
    print(f"      [{st}] {t}")

# ------------------------------------------------------------------ 5. referências bibliográficas e citações
def refs(lista):
    i = next(k for k, (p, cap) in enumerate(lista)
             if estilo(p) == "Ttulo1" and texto(p).strip().upper().startswith("REFER"))
    return [texto(p) for p, cap in lista[i + 1:] if texto(p).strip()]


re_, rs = refs(se), refs(ss)
print(f"[5] entradas de REFERÊNCIAS: entrada {len(re_)}, saída {len(rs)}; idênticas: {re_ == rs}")


def chave(r):
    autor = r.split(",")[0].split(".")[0].strip()
    base = r.split("Disponível em")[0].split("DOI:")[0]
    anos = re.findall(r"(?<![\d/.])((?:19|20)\d\d)(?![\d/])", base)
    ano = "[202-]" if "[202-]" in base else (anos[-1] if anos else "?")
    return autor, ano


def texto_corpo(lista):
    return "\n".join(texto(p) for p, cap in lista if 1 <= cap <= 5)


tce, tcs = texto_corpo(se), texto_corpo(ss)


def ocorrencias(autor, ano, txt):
    nome = autor.lower()
    nome = {"agência brasil": "agência brasil", "exoskeleton report": "exoskeleton report"}.get(nome, nome)
    padrao = re.escape(nome).replace(r"\ ", r"\s+")
    n = 0
    for m in re.finditer(padrao, txt.lower()):
        janela = txt[m.end(): m.end() + 120]
        if ano in janela:
            n += 1
    return n


sem_cit = []
for r in rs:
    autor, ano = chave(r)
    a, b_ = ocorrencias(autor, ano, tce), ocorrencias(autor, ano, tcs)
    if b_ == 0:
        sem_cit.append((autor, ano, a))
    print(f"    {autor} ({ano}): citações nos capítulos 1 a 5, entrada {a}, saída {b_}")
print(f"    referências sem citação na saída: {sem_cit}")

# ------------------------------------------------------------------ 6. números: perdidos e novos
NUM = re.compile(r"(?<![\w])[−-]?\d+(?:[.,]\d+)*")


def numeros(lista, so_corpo=True):
    c = Counter()
    for p, cap in lista:
        if so_corpo and not 1 <= cap <= 5:
            continue
        c.update(n.replace("−", "-") for n in NUM.findall(texto(p)))
    return c


ce, cs = numeros(se), numeros(ss)
novos = sorted(n for n in cs if n not in ce)
print(f"[6] números distintos nos capítulos 1 a 5: entrada {len(ce)}, saída {len(cs)}; "
      f"números da saída ausentes da entrada: {novos}")
sumidos = sorted(n for n in ce if n not in cs)
print(f"    números da entrada que não aparecem mais em lugar nenhum dos capítulos 1 a 5 (texto, tabelas, notas): "
      f"{len(sumidos)}")
print("    " + "; ".join(sumidos))

# ------------------------------------------------------------------ 7. imagens e tabelas do corpo
def blips(b):
    return [x.get(q("r:embed")) for x in b.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip")]


tabs_e = sum(1 for _ in be.iter(q("w:tbl")))
tabs_s = sum(1 for _ in bs.iter(q("w:tbl")))
print(f"[7] imagens: entrada {len(blips(be))}, saída {len(blips(bs))}; w:tbl: entrada {tabs_e}, saída {tabs_s} "
      f"(a saída tem a Tabela 1 nova)")
