"""Despeja os parágrafos do corpo com índice, estilo, seção e texto marcado (⟨i⟩, ⟨sub⟩, ⟨sup⟩, ⟨b⟩)."""
import re, sys, zipfile
from collections import Counter
sys.path.insert(0, "/tmp/claude-0/-home-user-tcc/400527cf-3a55-5158-84c1-9355393251e1/scratchpad/visual")
from lxml import etree
from docx_lib import q, texto, estilo

def marcar(p):
    """Texto do parágrafo com marcas de formatação; devolve também propriedades de run fora do padrão."""
    out, extras = [], Counter()
    for r in p.iter(q("w:r")):
        if r.getparent().tag == q("w:fldSimple") or any(a.tag == q("m:oMath") for a in r.iterancestors()):
            pass
        rp = r.find(q("w:rPr"))
        fl = {"i": False, "b": False, "sub": False, "sup": False}
        if rp is not None:
            for c in rp:
                n = etree.QName(c).localname
                if n in ("i", "iCs"):
                    if c.get(q("w:val")) not in ("0", "false"): fl["i"] = True
                elif n in ("b", "bCs"):
                    if c.get(q("w:val")) not in ("0", "false"): fl["b"] = True
                elif n == "vertAlign":
                    v = c.get(q("w:val"))
                    if v == "subscript": fl["sub"] = True
                    elif v == "superscript": fl["sup"] = True
                elif n in ("noProof", "lang", "rStyle"):
                    if n == "rStyle": extras["rStyle=" + c.get(q("w:val"))] += 1
                else:
                    extras[n] += 1
        for c in r:
            n = etree.QName(c).localname
            if n == "t":
                s = c.text or ""
                for k in ("b", "i", "sub", "sup"):
                    if fl[k]: s = f"⟨{k}⟩{s}⟨/{k}⟩"
                out.append(s)
            elif n == "tab": out.append("⟨tab⟩")
            elif n == "br": out.append("⟨br⟩")
            elif n in ("rPr",): pass
            elif n in ("fldChar", "instrText", "drawing", "footnoteReference", "lastRenderedPageBreak", "sym"):
                extras["el=" + n] += 1
    s = "".join(out)
    for k in ("b", "i", "sub", "sup"):
        s = s.replace(f"⟨/{k}⟩⟨{k}⟩", "")
    return s, extras

if __name__ == "__main__":
    docx = sys.argv[1]
    b = etree.fromstring(zipfile.ZipFile(docx).read("word/document.xml")).find(q("w:body"))
    sec = "pre"; n = 0
    for p in b.iter(q("w:p")):
        s = estilo(p) or "Normal"
        if s.startswith(("ndicedeilustraes", "Sumrio")): continue
        n += 1
        t, ex = marcar(p)
        if s.startswith("Ttulo"):
            sec = texto(p)[:40]
        tab = "T" if p.getparent().tag == q("w:tc") else " "
        math = "M" if p.find(".//" + q("m:oMath")) is not None else " "
        bm = "B" if p.find(q("w:bookmarkStart")) is not None else " "
        print(f"#{n:04d} [{s[:12]:12s}]{tab}{math}{bm} <{sec[:14]}> {len(texto(p).split()):3d}w | {t}" + (f"   ##EXTRAS {dict(ex)}" if ex else ""))
