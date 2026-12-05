"""Mede, antes de montar, a economia de palavras de um módulo de edições sobre o texto atual de saida/.

Uso: python3 medir_etapa.py <módulo> [documento.xml]
Resolve os prefixos como editar3_base.aplicar e compara as palavras do parágrafo antes e depois."""
import re
import sys
from collections import defaultdict
from pathlib import Path

from lxml import etree

sys.path.insert(0, str(Path(__file__).parent))
from docx_lib import q, texto, estilo  # noqa: E402
import editar3_base as eb  # noqa: E402


def sem_marcas(s):
    return re.sub(r"⟨/?(?:i|b|sub|sup)⟩", "", s).replace("⟨tab⟩", "\t")


def main():
    mod = __import__(sys.argv[1])
    xml = sys.argv[2] if len(sys.argv) > 2 else "saida/word/document.xml"
    raiz = etree.parse(xml).getroot()
    corpo = raiz.find(q("w:body"))
    cap_de, cap = {}, None
    for el in corpo:
        if el.tag == q("w:p") and estilo(el) == "Ttulo1":
            m = re.match(r"Capítulo (\d+)", texto(el))
            cap = int(m.group(1)) if m else None
        for p in ([el] if el.tag == q("w:p") else el.iter(q("w:p"))):
            cap_de[p] = cap
    todos = [p for p in corpo.iter(q("w:p")) if not (estilo(p) or "").startswith(("ndicedeilustraes", "Sumrio"))]
    eb.E_.clear()
    mod.registrar()
    soma, usados, erros = defaultdict(int), set(), 0
    for e in eb.E_:
        cand = [p for p in todos if texto(p).startswith(e["prefixo"])]
        if len(cand) != 1:
            print(f"ERRO {e['id']}: prefixo encontrado {len(cand)} vezes: {e['prefixo']!r}")
            erros += 1
            continue
        p = cand[0]
        if id(p) in usados:
            print(f"ERRO {e['id']}: parágrafo já usado")
            erros += 1
        usados.add(id(p))
        antes = len(texto(p).split())
        if e["tipo"] == "excluir":
            depois = 0
        elif e["tipo"] == "reescrever":
            depois = len(sem_marcas(e["novo"]).split())
        else:
            continue
        soma[cap_de.get(p)] += depois - antes
        print(f"{e['id']:8s} cap {cap_de.get(p)} {antes:4d} -> {depois:4d} ({depois - antes:+d})")
    print("por capítulo:", dict(soma), "| total:", sum(soma.values()), "| erros:", erros)


if __name__ == "__main__":
    main()
