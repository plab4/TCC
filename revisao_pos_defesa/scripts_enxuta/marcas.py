"""Versão com marcas de revisão: as mesmas edições de editar2.py, como w:ins e w:del sobre a versão visual.

Grava saida_rev/ (pacote) a partir de base/. Aceitar todas as marcas deve reproduzir o texto de saida/.
Uso: python marcas.py
"""
import difflib
import re
import shutil
import sys
from pathlib import Path

from lxml import etree

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE))
import editar2 as ed2  # noqa: E402
from docx_lib import q, texto, estilo, XML  # noqa: E402

AUTOR, DATA = "Claude", "2026-12-04T00:00:00Z"
_id = [9000]


def novo_id():
    _id[0] += 1
    return str(_id[0])


MARCA = re.compile(r"(⟨/?(?:i|sub|sup|b)⟩)")


def tokens(marcado):
    """Lista de (texto, formato) com palavras, espaços e pontuação separados."""
    est = {"i": False, "sub": False, "sup": False, "b": False}
    out = []
    for parte in MARCA.split(marcado):
        if not parte:
            continue
        m = re.fullmatch(r"⟨(/?)(i|sub|sup|b)⟩", parte)
        if m:
            est[m.group(2)] = m.group(1) == ""
            continue
        fmt = tuple(k for k in ("b", "i", "sub", "sup") if est[k])
        for t in re.findall(r"\w+|\s+|[^\w\s]", parte):
            out.append((t, fmt))
    return out


def run(txt, fmt, apagado=False):
    r = etree.Element(q("w:r"))
    if fmt:
        rpr = etree.SubElement(r, q("w:rPr"))
        if "b" in fmt:
            etree.SubElement(rpr, q("w:b")); etree.SubElement(rpr, q("w:bCs"))
        if "i" in fmt:
            etree.SubElement(rpr, q("w:i")); etree.SubElement(rpr, q("w:iCs"))
        if "sub" in fmt:
            etree.SubElement(rpr, q("w:vertAlign")).set(q("w:val"), "subscript")
        if "sup" in fmt:
            etree.SubElement(rpr, q("w:vertAlign")).set(q("w:val"), "superscript")
    t = etree.SubElement(r, q("w:delText" if apagado else "w:t"))
    t.text = txt
    t.set(XML + "space", "preserve")
    return r


def agrupar(toks):
    """Junta tokens consecutivos de mesmo formato."""
    out = []
    for t, f in toks:
        if out and out[-1][1] == f:
            out[-1] = (out[-1][0] + t, f)
        else:
            out.append((t, f))
    return out


def blocos(a, b):
    """Opcodes por token, com trechos iguais muito curtos entre mudanças absorvidos pela mudança."""
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    ops = [list(o) for o in sm.get_opcodes()]
    curto = lambda i1, i2: len("".join(t for t, _ in a[i1:i2]).strip()) <= 3 or \
        sum(1 for t, _ in a[i1:i2] if re.match(r"\w", t)) <= 1
    for k in range(1, len(ops) - 1):
        if ops[k][0] == "equal" and ops[k - 1][0] != "equal" and ops[k + 1][0] != "equal" and curto(ops[k][1], ops[k][2]):
            ops[k][0] = "replace"
    out = []
    for op in ops:
        if out and op[0] != "equal" and out[-1][0] != "equal":
            out[-1] = ["replace", out[-1][1], op[2], out[-1][3], op[4]]
        else:
            out.append(op)
    return out


def marcar_paragrafo(p, antes, depois):
    a, b = tokens(antes), tokens(depois)
    for filho in list(p):
        if filho.tag != q("w:pPr"):
            p.remove(filho)
    for tag, i1, i2, j1, j2 in blocos(a, b):
        if tag == "equal":
            for t, f in agrupar(a[i1:i2]):
                p.append(run(t, f))
            continue
        if i2 > i1:
            d = etree.SubElement(p, q("w:del"), {q("w:id"): novo_id(), q("w:author"): AUTOR, q("w:date"): DATA})
            for t, f in agrupar(a[i1:i2]):
                d.append(run(t, f, apagado=True))
        if j2 > j1:
            n = etree.SubElement(p, q("w:ins"), {q("w:id"): novo_id(), q("w:author"): AUTOR, q("w:date"): DATA})
            for t, f in agrupar(b[j1:j2]):
                n.append(run(t, f))


def excluir_paragrafo(p):
    for r in list(p.iter(q("w:r"))):
        for t in r.findall(q("w:t")):
            t.tag = q("w:delText")
        pai = r.getparent()
        d = etree.Element(q("w:del"), {q("w:id"): novo_id(), q("w:author"): AUTOR, q("w:date"): DATA})
        pai.replace(r, d)
        d.append(r)
    ppr = p.find(q("w:pPr"))
    if ppr is None:
        ppr = etree.Element(q("w:pPr")); p.insert(0, ppr)
    rpr = ppr.find(q("w:rPr"))
    if rpr is None:
        rpr = etree.Element(q("w:rPr"))
        fim = [c for c in ppr if c.tag in (q("w:sectPr"), q("w:pPrChange"))]
        if fim:
            fim[0].addprevious(rpr)
        else:
            ppr.append(rpr)
    rpr.insert(0, etree.Element(q("w:del"), {q("w:id"): novo_id(), q("w:author"): AUTOR, q("w:date"): DATA}))


def trocar_estilo(p, novo):
    ppr = p.find(q("w:pPr"))
    if ppr is None:
        ppr = etree.Element(q("w:pPr")); p.insert(0, ppr)
    antigo = etree.Element(q("w:pPr"))
    pst = ppr.find(q("w:pStyle"))
    if pst is not None:
        antigo.append(etree.fromstring(etree.tostring(pst)))
    else:
        pst = etree.Element(q("w:pStyle")); ppr.insert(0, pst)
    pst.set(q("w:val"), novo)
    ch = etree.SubElement(ppr, q("w:pPrChange"), {q("w:id"): novo_id(), q("w:author"): AUTOR, q("w:date"): DATA})
    ch.append(antigo)


def main():
    saida = BASE / "saida_rev"
    if saida.exists():
        shutil.rmtree(saida)
    shutil.copytree(BASE / "base", saida)
    doc_path = saida / "word" / "document.xml"
    arv = etree.parse(str(doc_path))
    corpo = arv.getroot().find(q("w:body"))
    todos = [p for p in corpo.iter(q("w:p")) if not (estilo(p) or "").startswith(("ndicedeilustraes", "Sumrio"))]
    for e in ed2.E:
        cand = [p for p in todos if texto(p).startswith(e["prefixo"])]
        assert len(cand) == 1, e["id"]
        p = cand[0]
        antes, extras = ed2.marcar(p)
        assert not extras, (e["id"], extras)
        if e["tipo"] == "reescrever":
            marcar_paragrafo(p, antes, e["novo"])
        elif e["tipo"] == "trocar":
            depois = antes
            for velho, nv in e["trocas"]:
                assert depois.count(velho) == 1, (e["id"], velho)
                depois = depois.replace(velho, nv)
            marcar_paragrafo(p, antes, depois)
        elif e["tipo"] == "excluir":
            excluir_paragrafo(p)
        elif e["tipo"] == "estilo":
            trocar_estilo(p, e["estilo"])
    # as imagens novas das Figuras 6 e 7 entram como na versão limpa (troca de imagem não tem marca de revisão)
    for nome in ("image27.png", "image28.png"):
        shutil.copyfile(BASE / "saida" / "word" / "media" / nome, saida / "word" / "media" / nome)
    arv.write(str(doc_path), xml_declaration=True, encoding="UTF-8", standalone=True)
    print("marcas:", _id[0] - 9000)


if __name__ == "__main__":
    main()
