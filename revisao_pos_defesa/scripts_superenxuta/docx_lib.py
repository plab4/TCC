"""Funções de apoio para editar o document.xml do TCC com lxml, sem reformatar o restante."""
import copy
import random
import re
from lxml import etree

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "pic": "http://schemas.openxmlformats.org/drawingml/2006/picture",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "wp14": "http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
}
XML = "{http://www.w3.org/XML/1998/namespace}"


def q(tag):
    p, n = tag.split(":")
    return "{%s}%s" % (NS[p], n)


def E(tag, **attrs):
    el = etree.Element(q("w:" + tag) if ":" not in tag else q(tag))
    for k, v in attrs.items():
        el.set(q("w:" + k) if ":" not in k else q(k), str(v))
    return el


def S(pai, tag, **attrs):
    el = E(tag, **attrs)
    pai.append(el)
    return el


def texto(el):
    return "".join(t.text or "" for t in el.iter(q("w:t")))


def estilo(p):
    ps = p.find(q("w:pPr") + "/" + q("w:pStyle"))
    return ps.get(q("w:val")) if ps is not None else None


# ---------------------------------------------------------------- runs a partir de marcação
MARCA = re.compile(r"(⟨/?(?:i|sub|sup|b)⟩)")


def runs(marcacao, hyperlink=False, noproof=False):
    """Converte texto com ⟨i⟩, ⟨sub⟩, ⟨sup⟩ e ⟨b⟩ em runs w:r, na ordem do esquema de w:rPr."""
    est = {"i": False, "sub": False, "sup": False, "b": False}
    saida = []
    for tok in MARCA.split(marcacao):
        if not tok:
            continue
        m = re.fullmatch(r"⟨(/?)(i|sub|sup|b)⟩", tok)
        if m:
            est[m.group(2)] = m.group(1) == ""
            continue
        r = E("r")
        rpr = E("rPr")
        if hyperlink:
            S(rpr, "rStyle", val="Hyperlink")
        if est["b"]:
            S(rpr, "b"); S(rpr, "bCs")
        if est["i"]:
            S(rpr, "i"); S(rpr, "iCs")
        if hyperlink or noproof:
            S(rpr, "noProof")
        if est["sub"]:
            S(rpr, "vertAlign", val="subscript")
        if est["sup"]:
            S(rpr, "vertAlign", val="superscript")
        if len(rpr):
            r.append(rpr)
        t = S(r, "t")
        t.text = tok
        t.set(XML + "space", "preserve")
        NOVOS.add(t)              # texto novo: fica fora da renumeração das remissões antigas
        saida.append(r)
    return saida


NOVOS = set()


def paragrafo(marcacao, estilo_=None, ppr=None, keepnext=False):
    p = E("p")
    if ppr is not None:
        p.append(copy.deepcopy(ppr))
    elif estilo_ or keepnext:
        pp = S(p, "pPr")
        if estilo_:
            S(pp, "pStyle", val=estilo_)
        if keepnext:
            S(pp, "keepNext")
    for r in runs(marcacao):
        p.append(r)
    return p


def reescrever(p, marcacao):
    """Troca todo o conteúdo do parágrafo, mantendo o w:pPr. Recusa parágrafos com campos ou marcadores."""
    proibidos = [q("w:bookmarkStart"), q("w:fldSimple"), q("w:fldChar"), q("w:hyperlink"), q("w:drawing"),
                 q("m:oMath"), q("w:footnoteReference")]
    for tag in proibidos:
        if p.find(".//" + tag) is not None:
            raise ValueError("parágrafo com elemento protegido: " + tag)
    antigo = texto(p)
    for filho in list(p):
        if filho.tag != q("w:pPr"):
            p.remove(filho)
    for r in runs(marcacao):
        p.append(r)
    return antigo


def trocar(p, velho, novo):
    """Troca um trecho que esteja inteiro dentro de um único w:t."""
    achados = [t for t in p.iter(q("w:t")) if t.text and velho in t.text]
    if len(achados) != 1 or achados[0].text.count(velho) != 1:
        raise ValueError(f"trecho não encontrado uma única vez num w:t: {velho!r} ({len(achados)})")
    t = achados[0]
    t.text = t.text.replace(velho, novo)
    t.set(XML + "space", "preserve")


# ---------------------------------------------------------------- identificadores
class Ids:
    def __init__(self, raiz, rels):
        self.bm = max([int(b.get(q("w:id"))) for b in raiz.iter(q("w:bookmarkStart"))] + [0]) + 1
        self.doc = max([int(d.get("id")) for d in raiz.iter(q("wp:docPr"))] + [0]) + 1
        self.rid = max(int(m.group(1)) for r in rels for m in [re.fullmatch(r"rId(\d+)", r.get("Id"))] if m) + 1
        # o próximo nome _Toc fica acima de todos os existentes (a versão enxuta já usa _Toc9000000NN)
        tocs = [int(m.group(1)) for b in raiz.iter(q("w:bookmarkStart"))
                for m in [re.fullmatch(r"_Toc(\d+)", b.get(q("w:name")) or "")] if m]
        self.toc = max(tocs + [900000000]) + 1
        # identificadores hexadecimais já usados no documento, para não repetir
        self.hex = {v for el in raiz.iter() for k, v in el.attrib.items()
                    if k.endswith(("}paraId", "}textId", "}anchorId", "}editId"))}

    def bookmark(self):
        n = self.bm; self.bm += 1; return n

    def docpr(self):
        n = self.doc; self.doc += 1; return n

    def rel(self):
        n = self.rid; self.rid += 1; return f"rId{n}"

    def nome_toc(self):
        n = self.toc; self.toc += 1; return f"_Toc{n}"

    def hex8(self):
        while True:
            h = "%08X" % random.randint(0x10000000, 0x7FFFFFFF)
            if h not in self.hex:
                self.hex.add(h); return h


# ---------------------------------------------------------------- legenda, figura, fonte
def legenda(ids, tipo, chave, titulo, tabela=False):
    p = E("p")
    pp = S(p, "pPr"); S(pp, "pStyle", val="Legenda")
    if tabela:
        S(pp, "spacing", after="258")
    bid = ids.bookmark(); nome = ids.nome_toc()
    S(p, "bookmarkStart", id=bid, name=nome)
    r = S(p, "r"); t = S(r, "t"); t.text = tipo + " "; t.set(XML + "space", "preserve")
    fs = S(p, "fldSimple", instr=f" SEQ {tipo} \\* ARABIC ")
    r2 = S(fs, "r"); rp = S(r2, "rPr"); S(rp, "noProof")
    t2 = S(r2, "t"); t2.text = "{%s:%s}" % (tipo[0], chave)
    for rr in runs(" – " + titulo):
        p.append(rr)
    S(p, "bookmarkEnd", id=bid)
    return p


def figura(ids, modelo_run, rid, largura_emu, altura_emu, descr):
    p = E("p")
    pp = S(p, "pPr"); S(pp, "pStyle", val="Figura")
    r = copy.deepcopy(modelo_run)
    inl = r.find(".//" + q("wp:inline"))
    inl.set(q("wp14:anchorId"), ids.hex8()); inl.set(q("wp14:editId"), ids.hex8())
    inl.find(q("wp:extent")).set("cx", str(largura_emu)); inl.find(q("wp:extent")).set("cy", str(altura_emu))
    n = ids.docpr()
    dp = inl.find(q("wp:docPr")); dp.set("id", str(n)); dp.set("name", f"Imagem {n}"); dp.set("descr", descr)
    cnv = inl.find(".//" + q("pic:cNvPr")); cnv.set("id", str(n)); cnv.set("name", f"Imagem {n}")
    inl.find(".//" + q("a:blip")).set(q("r:embed"), rid)
    ext = inl.find(".//" + q("a:xfrm") + "/" + q("a:ext")); ext.set("cx", str(largura_emu)); ext.set("cy", str(altura_emu))
    p.append(r)
    return p


def fonte_nota(marcacao, keepnext=False):
    return paragrafo(marcacao, "Fonteenota", keepnext=keepnext)


# ---------------------------------------------------------------- tabela no padrão do TCC
def tabela(modelo_tblpr, colunas, linhas, quebra_livre=False):
    """colunas: [(cabeçalho, largura_dxa)]; linhas: [[marcação por célula]]."""
    tbl = E("tbl")
    tbl.append(copy.deepcopy(modelo_tblpr))
    grid = S(tbl, "tblGrid")
    for _, w in colunas:
        S(grid, "gridCol", w=w)
    n = len(colunas)

    def celula(tr, k, marcacao, cab, ultima, keep):
        tc = S(tr, "tc"); tcp = S(tc, "tcPr")
        S(tcp, "tcW", w=colunas[k][1], type="dxa")
        if cab or ultima:
            bd = S(tcp, "tcBorders")
            if cab:
                S(bd, "top", val="single", sz="8", space="0", color="000000")
                S(bd, "bottom", val="single", sz="4", space="0", color="000000")
            else:
                S(bd, "bottom", val="single", sz="8", space="0", color="000000")
        if k == 0:
            m = S(tcp, "tcMar"); S(m, "left", w="0", type="dxa")
        elif k == n - 1:
            m = S(tcp, "tcMar"); S(m, "right", w="0", type="dxa")
        p = S(tc, "p"); pp = S(p, "pPr"); S(pp, "pStyle", val="Textodetabela")
        if keep:
            S(pp, "keepNext")
        if cab:
            S(pp, "jc", val="center")
            marcacao = "⟨b⟩" + marcacao + "⟨/b⟩"
        for r in runs(marcacao):
            p.append(r)

    tr = S(tbl, "tr"); trp = S(tr, "trPr"); S(trp, "cantSplit"); S(trp, "tblHeader"); S(trp, "jc", val="center")
    for k, (cab, _) in enumerate(colunas):
        celula(tr, k, cab, True, False, True)
    for i, linha in enumerate(linhas):
        tr = S(tbl, "tr"); trp = S(tr, "trPr"); S(trp, "cantSplit"); S(trp, "jc", val="center")
        ultima = i == len(linhas) - 1
        keep = (not quebra_livre) or i == 0
        for k, cel in enumerate(linha):
            celula(tr, k, cel, False, ultima, keep and not ultima or (keep and not quebra_livre))
    return tbl
