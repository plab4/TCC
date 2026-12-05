"""Infraestrutura da terceira revisão (versão superenxuta): localizar, reescrever, excluir, renomear títulos,
inserir a tabela de convenções, renumerar as tabelas e reconstruir as listas.

As edições propriamente ditas estão em editar3.py, que importa este módulo.
"""
import copy
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

from lxml import etree

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE))
from docx_lib import (q, E, S, texto, estilo, runs, NOVOS, XML, Ids, legenda, fonte_nota,  # noqa: E402,F401
                      tabela)

PROIBIDOS = [q("w:bookmarkStart"), q("w:fldSimple"), q("w:fldChar"), q("w:hyperlink"), q("w:drawing"),
             q("m:oMath"), q("w:footnoteReference")]
RPR_OK = {"i", "iCs", "b", "bCs", "vertAlign", "noProof", "lang"}


def marcar(p):
    """Texto com ⟨i⟩, ⟨b⟩, ⟨sub⟩, ⟨sup⟩ e ⟨tab⟩; devolve também propriedades de run fora do padrão."""
    out, extras = [], Counter()
    for r in p.iter(q("w:r")):
        rp = r.find(q("w:rPr"))
        fl = {"i": False, "b": False, "sub": False, "sup": False}
        if rp is not None:
            for c in rp:
                n = etree.QName(c).localname
                if n in ("i", "iCs") and c.get(q("w:val")) not in ("0", "false"):
                    fl["i"] = True
                elif n in ("b", "bCs") and c.get(q("w:val")) not in ("0", "false"):
                    fl["b"] = True
                elif n == "vertAlign":
                    fl["sub"] = c.get(q("w:val")) == "subscript"
                    fl["sup"] = c.get(q("w:val")) == "superscript"
                if n not in RPR_OK:
                    extras[n] += 1
        for c in r:
            n = etree.QName(c).localname
            if n == "t":
                s = c.text or ""
                for k in ("b", "i", "sub", "sup"):
                    if fl[k]:
                        s = f"⟨{k}⟩{s}⟨/{k}⟩"
                out.append(s)
            elif n == "tab":
                out.append("⟨tab⟩")
            elif n not in ("rPr", "lastRenderedPageBreak"):
                extras["el=" + n] += 1
    s = "".join(out)
    for k in ("b", "i", "sub", "sup"):
        s = s.replace(f"⟨/{k}⟩⟨{k}⟩", "")
    return s, extras


def reescrever(p, marcacao):
    """Troca o conteúdo do parágrafo, mantendo o w:pPr; ⟨tab⟩ vira uma tabulação."""
    for tag in PROIBIDOS:
        if p.find(".//" + tag) is not None:
            raise ValueError("parágrafo com elemento protegido: " + tag)
    for filho in list(p):
        if filho.tag != q("w:pPr"):
            p.remove(filho)
    partes = marcacao.split("⟨tab⟩")
    for i, parte in enumerate(partes):
        if i:
            r = E("r"); S(r, "tab"); p.append(r)
        for r in runs(parte):
            p.append(r)


def trocar_wt(p, velho, novo):
    """Troca um trecho contido num único w:t (para legendas, células e títulos, que têm campos)."""
    achados = [t for t in p.iter(q("w:t")) if t.text and velho in t.text]
    if len(achados) != 1 or achados[0].text.count(velho) != 1:
        raise ValueError(f"trecho não encontrado uma única vez num w:t: {velho!r} ({len(achados)})")
    t = achados[0]
    t.text = t.text.replace(velho, novo)
    t.set(XML + "space", "preserve")


def mudar_estilo(p, novo):
    ppr = p.find(q("w:pPr"))
    if ppr is None:
        ppr = E("pPr"); p.insert(0, ppr)
    pst = ppr.find(q("w:pStyle"))
    if novo is None:
        if pst is not None:
            ppr.remove(pst)
        return
    if pst is None:
        pst = E("pStyle"); ppr.insert(0, pst)
    pst.set(q("w:val"), novo)


# ------------------------------------------------------------------ registro de edições
CLASSES = {
    "C": "corte de texto redundante ou genérico",
    "F": "descrição que a figura, a tabela ou a equação já mostra",
    "U": "fusão de parágrafos ou seções com conteúdo sobreposto",
    "M": "conteúdo matemático ou numérico preservado",
    "N": "trecho mantido por ser necessário à reprodução ou à interpretação",
    "Q": "correção de remissão (figura de patente sem qualificação, seção, citação)",
}
E_ = []


def ed(id_, secao, tipo, prefixo, novo=None, trocas=None, notas=(), estilo_=None, wt=False):
    """tipo: reescrever | trocar | excluir | estilo | titulo | titulo_excluir.
    wt=True: as trocas são feitas em w:t, sem reescrever o parágrafo (legendas e células)."""
    E_.append(dict(id=id_, secao=secao, tipo=tipo, prefixo=prefixo, novo=novo, trocas=trocas or [],
                   notas=list(notas), estilo=estilo_, wt=wt))


# ------------------------------------------------------------------ renumeração das tabelas
REF = re.compile(r"\b(Figuras?|Tabelas?)\s+(\d+[A-Za-z]?(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+[A-Za-z]?)*)")
PAT_DEPOIS = re.compile(r"\s*(?:,\s*p\.\s*\d+|(?:,\s*)?(?:da|dessa|desta|na|de|do|das)\s+(?:própria\s+)?"
                        r"(?:patente|US\b|EP\b|documento))")


def eh_patente(grupo, depois):
    if re.search(r"\d+[A-Z]\b", grupo):
        return True
    return bool(PAT_DEPOIS.match(depois))


def renumerar_tabelas(corpo, log):
    """Tabela n -> n + 1 em todo o corpo (texto e células), fora dos campos SEQ."""
    for p in corpo.iter(q("w:p")):
        if (estilo(p) or "").startswith(("Sumrio", "ndicedeilustraes")):
            continue
        ts = [t for t in p.iter(q("w:t")) if t.getparent().getparent().tag != q("w:fldSimple")]
        if not ts:
            continue
        completo = "".join(t.text or "" for t in ts)
        pos, ini = [], 0
        for t in ts:
            pos.append((ini, ini + len(t.text or ""), t)); ini += len(t.text or "")
        trocas = []
        for m in REF.finditer(completo):
            tipo, grupo = m.group(1), m.group(2)
            if not tipo.startswith("Tabela"):
                continue
            depois = completo[m.end(): m.end() + 40]
            contexto = completo[max(0, m.start() - 50): m.end() + 30]
            if eh_patente(grupo, depois):
                log.append({"contexto": contexto, "de": None, "para": None, "obs": "patente"})
                continue
            dono = [x for x in pos if x[0] <= m.start(2) and m.end(2) <= x[1]]
            if not dono:
                raise ValueError("remissão partida entre runs: " + contexto)
            novo = re.sub(r"\d+", lambda k: str(int(k.group(0)) + 1), grupo)
            log.append({"contexto": contexto, "de": f"{tipo} {grupo}", "para": f"{tipo} {novo}"})
            trocas.append((dono[0], m.start(2) - dono[0][0], m.end(2) - dono[0][0], novo))
        for (a, b, t), i0, i1, novo in sorted(trocas, key=lambda x: -x[1]):
            t.text = t.text[:i0] + novo + t.text[i1:]


def recontar_seq(corpo):
    """Regrava, em ordem, o valor guardado dos campos SEQ Figura e SEQ Tabela."""
    cont = Counter()
    for fs in corpo.iter(q("w:fldSimple")):
        m = re.search(r"SEQ (Figura|Tabela)", fs.get(q("w:instr")) or "")
        if not m:
            continue
        cont[m.group(1)] += 1
        ts = list(fs.iter(q("w:t")))
        assert len(ts) == 1
        ts[0].text = str(cont[m.group(1)])
    return dict(cont)


# ------------------------------------------------------------------ listas de figuras e de tabelas
def legendas(corpo, tipo):
    return [p for p in corpo.iter(q("w:p")) if estilo(p) == "Legenda" and p.find(q("w:fldSimple")) is not None
            and f"SEQ {tipo}" in p.find(q("w:fldSimple")).get(q("w:instr"))]


def runs_da_legenda(p):
    saida = []
    for el in p:
        if el.tag == q("w:r"):
            t = el.find(q("w:t"))
            if t is None:
                continue
            rp = el.find(q("w:rPr"))
            va = None
            if rp is not None and rp.find(q("w:vertAlign")) is not None:
                va = rp.find(q("w:vertAlign")).get(q("w:val"))
            ital = rp is not None and rp.find(q("w:i")) is not None
            r = E("r"); rpr = S(r, "rPr"); S(rpr, "rStyle", val="Hyperlink")
            if ital:
                S(rpr, "i"); S(rpr, "iCs")
            S(rpr, "noProof")
            if va:
                S(rpr, "vertAlign", val=va)
            tt = S(r, "t"); tt.text = t.text; tt.set(XML + "space", "preserve")
            saida.append(r)
        elif el.tag == q("w:fldSimple"):
            r = E("r"); rpr = S(r, "rPr"); S(rpr, "rStyle", val="Hyperlink"); S(rpr, "noProof")
            tt = S(r, "t"); tt.text = texto(el); saida.append(r)
    return saida


def run_wh(filho_tag=None, **attrs):
    r = E("r"); rpr = S(r, "rPr"); S(rpr, "noProof"); S(rpr, "webHidden")
    if filho_tag:
        S(r, filho_tag, **attrs)
    return r


def entrada(p_leg, ppr, pagina="0"):
    p = E("p"); p.append(copy.deepcopy(ppr))
    nome = p_leg.find(q("w:bookmarkStart")).get(q("w:name"))
    h = S(p, "hyperlink", anchor=nome, history="1")
    for r in runs_da_legenda(p_leg):
        h.append(r)
    h.append(run_wh("tab"))
    h.append(run_wh("fldChar", fldCharType="begin"))
    r = run_wh(); it = S(r, "instrText"); it.text = f" PAGEREF {nome} \\h "; it.set(XML + "space", "preserve"); h.append(r)
    h.append(run_wh())
    h.append(run_wh("fldChar", fldCharType="separate"))
    r = run_wh(); tt = S(r, "t"); tt.text = pagina; h.append(r)
    h.append(run_wh("fldChar", fldCharType="end"))
    return p


def reconstruir_lista(corpo, tipo):
    instr = f'TOC \\h \\z \\c "{tipo}"'
    primeiro = [p for p in corpo if p.tag == q("w:p") and any(instr in (it.text or "") for it in p.iter(q("w:instrText")))]
    assert len(primeiro) == 1, tipo
    primeiro = primeiro[0]
    ppr = primeiro.find(q("w:pPr"))
    lista = [primeiro]
    el = primeiro.getnext()
    while True:
        lista.append(el)
        if any(fc.get(q("w:fldCharType")) == "end" for fc in el.iter(q("w:fldChar"))) and el.find(q("w:hyperlink")) is None:
            break
        el = el.getnext()
    fim = lista[-1]
    # páginas antigas, por âncora, para não zerar a lista antes da repaginação
    antigas = {}
    for p in lista:
        for h in p.findall(q("w:hyperlink")):
            ts = [t.text for t in h.iter(q("w:t"))]
            antigas[h.get(q("w:anchor"))] = ts[-1] if ts else "0"
    novos_p = []
    for p_leg in legendas(corpo, tipo):
        nome = p_leg.find(q("w:bookmarkStart")).get(q("w:name"))
        novos_p.append(entrada(p_leg, ppr, antigas.get(nome, "0")))
    abre = []
    r = E("r"); S(r, "fldChar", fldCharType="begin"); abre.append(r)
    r = E("r"); it = S(r, "instrText"); it.text = f" {instr} "; it.set(XML + "space", "preserve"); abre.append(r)
    r = E("r"); S(r, "fldChar", fldCharType="separate"); abre.append(r)
    pos = novos_p[0].find(q("w:pPr"))
    for r in reversed(abre):
        pos.addnext(r)
    for p in lista[:-1]:
        corpo.remove(p)
    for p in novos_p:
        fim.addprevious(p)
    return len(novos_p)


# ------------------------------------------------------------------ títulos e sumário
def entrada_sumario(corpo, nome):
    achadas = [p for p in corpo if p.tag == q("w:p") and (estilo(p) or "").startswith("Sumrio")
               and any(h.get(q("w:anchor")) == nome for h in p.findall(q("w:hyperlink")))]
    assert len(achadas) == 1, nome
    return achadas[0]


def renomear_titulo(corpo, p, numero, titulo):
    ts = list(p.iter(q("w:t")))
    assert len(ts) == 2, [t.text for t in ts]
    antes = (ts[0].text, ts[1].text)
    ts[0].text, ts[1].text = numero, titulo
    nome = p.find(q("w:bookmarkStart")).get(q("w:name"))
    ent = entrada_sumario(corpo, nome)
    te = list(ent.find(q("w:hyperlink")).iter(q("w:t")))
    assert te[0].text == antes[0] and te[1].text == antes[1], [t.text for t in te]
    te[0].text, te[1].text = numero, titulo
    return antes


def excluir_titulo(corpo, p):
    nome = p.find(q("w:bookmarkStart")).get(q("w:name"))
    ent = entrada_sumario(corpo, nome)
    fc = [f.get(q("w:fldCharType")) for f in ent.iter(q("w:fldChar"))]
    assert fc.count("begin") == fc.count("end") == 1, "entrada do sumário com campo aberto"
    corpo.remove(ent)
    p.getparent().remove(p)


def aplicar(corpo, edicoes, log, marcas=None):
    """marcas: dicionário parágrafo -> id da edição anterior; numa segunda etapa, registra em
    id_etapa1 a edição da primeira etapa que produziu o texto de partida."""
    todos = [p for p in corpo.iter(q("w:p")) if not (estilo(p) or "").startswith(("ndicedeilustraes", "Sumrio"))]
    alvo = {}
    for e in edicoes:                       # resolve todos os alvos antes de editar
        cand = [p for p in todos if texto(p).startswith(e["prefixo"])]
        if len(cand) != 1:
            raise SystemExit(f"{e['id']}: prefixo encontrado {len(cand)} vezes: {e['prefixo']!r}")
        if id(cand[0]) in {id(v) for v in alvo.values()}:
            raise SystemExit(f"{e['id']}: parágrafo já usado por outra edição")
        alvo[e["id"]] = cand[0]
    for e in edicoes:
        p = alvo[e["id"]]
        antes, extras = marcar(p)
        reg = dict(id=e["id"], secao=e["secao"], tipo=e["tipo"], estilo=estilo(p) or "Normal",
                   antes=antes, depois=None, notas=e["notas"])
        if marcas is not None:
            if p in marcas:
                reg["id_etapa1"] = marcas[p]
            marcas[p] = e["id"]
        if e["tipo"] == "reescrever":
            if extras:
                raise SystemExit(f"{e['id']}: propriedades de run fora do padrão {dict(extras)}")
            reescrever(p, e["novo"]); reg["depois"] = e["novo"]
        elif e["tipo"] == "trocar" and not e["wt"]:
            if extras:
                raise SystemExit(f"{e['id']}: propriedades de run fora do padrão {dict(extras)}")
            novo = antes
            for velho, nv in e["trocas"]:
                if novo.count(velho) != 1:
                    raise SystemExit(f"{e['id']}: trecho encontrado {novo.count(velho)} vezes: {velho!r}")
                novo = novo.replace(velho, nv)
            reescrever(p, novo); reg["depois"] = novo
        elif e["tipo"] == "trocar":
            for velho, nv in e["trocas"]:
                trocar_wt(p, velho, nv)
            reg["depois"] = marcar(p)[0]
        elif e["tipo"] == "excluir":
            for tag in PROIBIDOS:
                if p.find(".//" + tag) is not None:
                    raise SystemExit(f"{e['id']}: parágrafo a excluir tem elemento protegido {tag}")
            p.getparent().remove(p)
        elif e["tipo"] == "titulo":
            numero, titulo = e["novo"]
            a = renomear_titulo(corpo, p, numero, titulo)
            reg["antes"] = f"{a[0]} {a[1]}"; reg["depois"] = f"{numero} {titulo}"
        elif e["tipo"] == "titulo_excluir":
            excluir_titulo(corpo, p)
        if e["estilo"] is not None and e["tipo"] not in ("excluir", "titulo_excluir"):
            mudar_estilo(p, None if e["estilo"] == "Normal" else e["estilo"])
            reg["estilo_novo"] = e["estilo"]
        log.append(reg)
