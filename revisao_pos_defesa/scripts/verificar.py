"""Conferências de conteúdo entre o DOCX original e a versão visual.

Uso: python verificar.py <original.docx> <novo.docx>  ->  imprime o relatório das conferências.
Cada conferência imprime o que encontrou; nada é dado como aprovado sem a contagem correspondente.
"""
import difflib
import hashlib
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

from lxml import etree

sys.path.insert(0, str(Path(__file__).parent))
from docx_lib import q, texto, estilo

BASE = Path(__file__).parent
ORIG, NOVO = sys.argv[1], sys.argv[2]
log = json.load(open(BASE / "log_edicao.json", encoding="utf-8"))
MAPA = {k: {int(a): b for a, b in v.items()} for k, v in log["mapa"].items()}
NOVOS_N = log["novos"]


def corpo(docx):
    with zipfile.ZipFile(docx) as z:
        return etree.fromstring(z.read("word/document.xml")).find(q("w:body"))


def eh_lista(p):
    return (estilo(p) or "").startswith(("ndicedeilustraes", "Sumrio"))


def paragrafos(b):
    return [p for p in b.iter(q("w:p")) if not eh_lista(p)]


REF = re.compile(r"\b(Figuras?|Tabelas?)\s+(\d+[A-Za-z]?(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+[A-Za-z]?)*)")
PAT_DEPOIS = re.compile(r"\s*(?:,\s*p\.\s*\d+|(?:,\s*)?(?:da|dessa|desta|na|de|do)\s+(?:própria\s+)?(?:patente|US\b|EP\b|documento))")


def eh_patente(grupo, depois):
    return bool(re.search(r"\d+[A-Z]\b", grupo)) or bool(PAT_DEPOIS.match(depois))


def renumerar(txt):
    """Aplica ao texto original o mapa de renumeração, sem tocar remissões a figuras das patentes."""
    def sub(m):
        tipo, grupo = m.group(1), m.group(2)
        if eh_patente(grupo, txt[m.end(): m.end() + 40]):
            return m.group(0)
        k = tipo[0]
        g = re.sub(r"(\d+)([a-z]?)", lambda n: str(MAPA[k][int(n.group(1))]) + n.group(2), grupo)
        return f"{tipo} {g}" if m.group(0)[len(tipo)] == " " else m.group(0).replace(grupo, g)
    return REF.sub(sub, txt)


bo, bn = corpo(ORIG), corpo(NOVO)
po, pn = paragrafos(bo), paragrafos(bn)
to = [renumerar(texto(p)) for p in po]
tn = [texto(p) for p in pn]
print(f"parágrafos fora das listas: original {len(po)}, novo {len(pn)}")

# ------------------------------------------------------------------ 1. alinhamento dos parágrafos
sm = difflib.SequenceMatcher(None, to, tn, autojunk=False)
iguais = sum(i2 - i1 for op, i1, i2, j1, j2 in sm.get_opcodes() if op == "equal")
print(f"\n[1] parágrafos do original presentes sem alteração (após a renumeração): {iguais} de {len(to)}")
trocados, inseridos, removidos = [], [], []
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == "replace":
        trocados.append((list(range(i1, i2)), list(range(j1, j2))))
    elif op == "insert":
        inseridos.extend(range(j1, j2))
    elif op == "delete":
        removidos.extend(range(i1, i2))
print(f"    blocos reescritos: {len(trocados)}; parágrafos novos: {len(inseridos)}; parágrafos removidos sem substituto: {len(removidos)}")
for i in removidos:
    print("    REMOVIDO:", to[i][:160])

NUM = re.compile(r"\d+(?:[.,]\d+)*")
PAL = re.compile(r"[A-Za-zÀ-ÿ]{4,}")
texto_novo_inserido = " ".join(tn[j] for j in inseridos)
reescritos_novos = [j for _, jn in trocados for j in jn]
texto_novo_inserido += " " + " ".join(tn[j] for j in reescritos_novos)   # notas intercaladas em blocos reescritos
print("\n[1a] blocos reescritos: números e palavras do original ausentes do bloco novo")
for io, jn in trocados:
    a = " ".join(to[i] for i in io); b = " ".join(tn[j] for j in jn)
    perdas_n = Counter(NUM.findall(a)) - Counter(NUM.findall(b))
    perdas_p = Counter(w.lower() for w in PAL.findall(a)) - Counter(w.lower() for w in PAL.findall(b))
    print(f"  - original {io[0]}..{io[-1]} -> novo {jn[0]}..{jn[-1]}: «{a[:90]}…»")
    if perdas_n:
        onde = {n: ("está em parágrafo novo (nota/tabela/texto)" if re.search(r"(?<![\d.,])" + re.escape(n) + r"(?![\d]|[.,]\d)", texto_novo_inserido) else "AUSENTE") for n in perdas_n}
        print("      números que saíram do bloco:", dict(perdas_n), onde)
    if perdas_p:
        onde = {w: ("em parágrafo novo" if w in texto_novo_inserido.lower() else "ausente") for w in perdas_p}
        print("      palavras que saíram do bloco:", onde)

# ------------------------------------------------------------------ 2. números no documento inteiro
co = Counter(n for t in to for n in NUM.findall(t))
cn = Counter(n for t in tn for n in NUM.findall(t))
menos = {n: (co[n], cn[n]) for n in co if cn[n] < co[n]}
print(f"\n[2] números distintos no original: {len(co)}; com menos ocorrências na versão nova: {len(menos)}")
for n, (a, b) in sorted(menos.items()):
    print(f"    {n}: {a} -> {b}")

# ------------------------------------------------------------------ 3. equações
def omaths(b):
    return [etree.tostring(m) for m in b.iter(q("m:oMath"))]
eo, en = omaths(bo), omaths(bn)
print(f"\n[3] equações (m:oMath): original {len(eo)}, novo {len(en)}; sequência idêntica byte a byte: {eo == en}")
def numeros_eq(b):
    """Números das equações: parágrafos de estilo Equao (célula da tabela de equação) com o texto (N)."""
    s = []
    for p in b.iter(q("w:p")):
        m = re.fullmatch(r"\s*\((\d{1,3})\)\s*", texto(p))
        if m and estilo(p) == "Equao":
            s.append(int(m.group(1)))
    return s
no_, nn_ = numeros_eq(bo), numeros_eq(bn)
print(f"    números de equação: original {len(no_)} ({min(no_) if no_ else '-'} a {max(no_) if no_ else '-'}), novo {len(nn_)}; iguais: {no_ == nn_}; sequência 1..N contínua: {nn_ == list(range(1, len(nn_) + 1))}")

# ------------------------------------------------------------------ 4. referências bibliográficas
def refs(ps, ts):
    i = next(k for k, p in enumerate(ps) if ts[k].strip().upper() == "REFERÊNCIAS")
    return ts[i + 1:]
ro, rn = refs(po, [texto(p) for p in po]), refs(pn, tn)
print(f"\n[4] parágrafos depois do título REFERÊNCIAS: original {len(ro)}, novo {len(rn)}; idênticos: {ro == rn}")

# ------------------------------------------------------------------ 5. listas e sumário
def legendas(b, tipo):
    out = {}
    for p in b.iter(q("w:p")):
        if estilo(p) == "Legenda":
            fs = p.find(q("w:fldSimple"))
            instr = fs.get(q("w:instr")) if fs is not None else "".join(i.text or "" for i in p.iter(q("w:instrText")))
            if f"SEQ {tipo}" in instr:
                bm = p.find(q("w:bookmarkStart"))
                out[bm.get(q("w:name")) if bm is not None else None] = texto(p)
    return out
for tipo in ("Figura", "Tabela"):
    leg = legendas(bn, tipo)
    nums = [int(re.match(rf"{tipo} (\d+) – ", t).group(1)) for t in leg.values()]
    entradas = []
    for p in bn.iter(q("w:p")):
        if (estilo(p) or "").startswith("ndicedeilustraes"):
            for h in p.findall(q("w:hyperlink")):
                txt = ""
                for r in h.findall(q("w:r")):
                    if r.find(q("w:tab")) is not None:
                        break
                    txt += "".join(t.text or "" for t in r.findall(q("w:t")))
                if txt.startswith(tipo + " "):
                    entradas.append((h.get(q("w:anchor")), txt))
    ok = all(leg.get(a) == t for a, t in entradas)
    print(f"\n[5] {tipo}: legendas {len(leg)}, numeração 1..N contínua: {nums == list(range(1, len(nums) + 1))}; "
          f"entradas na lista {len(entradas)}; texto de cada entrada igual ao da legenda: {ok}")
def toc(b):
    s = []
    for p in b.iter(q("w:p")):
        if (estilo(p) or "").startswith("Sumrio"):
            for h in p.findall(q("w:hyperlink")):
                txt = ""
                for r in h.findall(q("w:r")):
                    if r.find(q("w:tab")) is not None:
                        break
                    txt += "".join(t.text or "" for t in r.findall(q("w:t")))
                s.append(txt)
    return s
so, sn = toc(bo), toc(bn)
print(f"    sumário: entradas original {len(so)}, novo {len(sn)}; títulos idênticos: {so == sn}")

# ------------------------------------------------------------------ 6. travessões e meias-riscas em texto novo ou reescrito
novos_ou_reescritos = inseridos + [j for _, jn in trocados for j in jn]
achados = []
for j in novos_ou_reescritos:
    t = tn[j]
    if estilo(pn[j]) == "Legenda":
        t = re.sub(r"^(Figura|Tabela) \d+ – ", "", t)
    for m in re.finditer(r"[—–]| - ", t):
        achados.append((j, t[max(0, m.start() - 40): m.end() + 40]))
print(f"\n[6] parágrafos novos ou reescritos: {len(novos_ou_reescritos)}; travessões, meias-riscas ou hífen isolado fora do separador da legenda: {len(achados)}")
for j, c in achados:
    print("    ", j, repr(c))

# ------------------------------------------------------------------ 7. remissões a figuras das patentes
def pat(ts):
    c = Counter()
    for t in ts:
        for m in REF.finditer(t):
            if eh_patente(m.group(2), t[m.end(): m.end() + 40]):
                c[(m.group(0) + t[m.end(): m.end() + 30]).split(";")[0][:60]] += 1
    return c
po_c, pn_c = pat(to), pat(tn)
print(f"\n[7] remissões a figuras das patentes: original {sum(po_c.values())}, novo {sum(pn_c.values())}")
print("    no original e não no novo:", dict(po_c - pn_c))
print("    novas na versão visual:")
for k, v in (pn_c - po_c).items():
    print(f"      {v}x {k!r}")

# ------------------------------------------------------------------ 8. figuras e tabelas novas: citação no texto
def citados(ps, ts, tipo):
    out = {}
    for k, (p, t) in enumerate(zip(ps, ts)):
        if estilo(p) == "Legenda":
            continue
        for m in REF.finditer(t):
            if not m.group(1).startswith(tipo) or eh_patente(m.group(2), t[m.end(): m.end() + 40]):
                continue
            g = m.group(2)
            for a, b in re.findall(r"(\d+)[a-z]?\s+a\s+(\d+)", g):
                for n in range(int(a), int(b) + 1):
                    out.setdefault(n, k)
            for n in re.findall(r"(\d+)", g):
                out.setdefault(int(n), k)
    return out
for tipo, k in (("Figura", "F"), ("Tabela", "T")):
    cit = citados(pn, tn, tipo)
    leg_pos = {int(re.match(rf"{tipo} (\d+) – ", tn[j]).group(1)): j for j in range(len(tn)) if estilo(pn[j]) == "Legenda" and tn[j].startswith(tipo + " ")}
    maximo = max(leg_pos)
    inexistentes = sorted(n for n in cit if n not in leg_pos)
    print(f"\n[8] {tipo}: números citados no texto que não existem: {inexistentes}; não citados: {sorted(set(leg_pos) - set(cit))}")
    for chave, n in NOVOS_N[k].items():
        print(f"    {tipo} {n} ({chave}): primeira citação no parágrafo {cit.get(n)}, legenda no parágrafo {leg_pos[n]}"
              f" -> {'antes' if cit.get(n, 10**9) < leg_pos[n] else 'depois ou ausente'}")

# ------------------------------------------------------------------ 9. imagens novas
with zipfile.ZipFile(NOVO) as z:
    rels = etree.fromstring(z.read("word/_rels/document.xml.rels"))
    alvo = {r.get("Id"): r.get("Target") for r in rels}
    nomes = set(z.namelist())
    blips = [b.get(q("r:embed")) for b in bn.iter(q("a:blip"))]
    falta = [r for r in blips if "word/" + alvo.get(r, "?") not in nomes]
    ext = [(int(e.get("cx")), int(e.get("cy"))) for e in bn.iter(q("wp:extent"))]
print(f"\n[9] imagens no corpo: {len(blips)}; com destino ausente no pacote: {falta}; com largura de 16 cm (5760000 EMU): {sum(1 for cx, _ in ext if cx == 5760000)}")

# ------------------------------------------------------------------ 10. integridade do original
h = hashlib.sha256(open(ORIG, "rb").read()).hexdigest()
print(f"\n[10] sha256 do original usado na comparação: {h}")

# ------------------------------------------------------------------ 11. palavras no documento inteiro
wo = Counter(w.lower() for t in to for w in PAL.findall(t))
wn = Counter(w.lower() for t in tn for w in PAL.findall(t))
menos_w = {w: (wo[w], wn[w]) for w in wo if wn[w] < wo[w]}
print(f"\n[11] palavras distintas (4 letras ou mais) no original: {len(wo)}; com menos ocorrências na versão nova: {len(menos_w)}")
for w, (a, b) in sorted(menos_w.items()):
    print(f"    {w}: {a} -> {b}")
