"""Mostra o contexto, na entrada, de cada número que desapareceu dos capítulos 1 a 5 da saída.

Uso: python3 sumidos.py <entrada.docx> <saida.docx> > sumidos_contexto.txt
Usa o mesmo recorte da conferência [6] de verificar3.py: todos os parágrafos dos capítulos 1 a 5, inclusive
células de tabela, legendas, fontes e notas, fora do sumário e das listas. Para cada número da entrada ausente
da saída, imprime a primeira ocorrência na entrada: capítulo, estilo do parágrafo (N para Normal) e o texto
em volta (110 caracteres antes e 60 depois).
"""
import re
import sys
import zipfile
from pathlib import Path

from lxml import etree

sys.path.insert(0, str(Path(__file__).parent))
from docx_lib import q, texto, estilo  # noqa: E402

NUM = re.compile(r"(?<![\w])[−-]?\d+(?:[.,]\d+)*")


def corpo(docx):
    with zipfile.ZipFile(docx) as z:
        return etree.fromstring(z.read("word/document.xml")).find(q("w:body"))


def capitulos_1_a_5(b):
    """Parágrafos dos capítulos 1 a 5 com o número do capítulo, como em verificar3.secoes."""
    out, cap = [], 0
    for p in b.iter(q("w:p")):
        if (estilo(p) or "").startswith(("ndicedeilustraes", "Sumrio")):
            continue
        t = texto(p)
        if estilo(p) == "Ttulo1":
            m = re.match(r"Capítulo (\d+)", t)
            cap = int(m.group(1)) if m else (6 if t.strip().upper().startswith("REFER") else cap)
        if 1 <= cap <= 5:
            out.append((p, cap))
    return out


def main():
    entrada = capitulos_1_a_5(corpo(sys.argv[1]))
    saida = capitulos_1_a_5(corpo(sys.argv[2]))
    na_saida = {n.replace("−", "-") for p, _ in saida for n in NUM.findall(texto(p))}
    primeira = {}
    for p, cap in entrada:
        t = texto(p)
        for m in NUM.finditer(t):
            n = m.group(0).replace("−", "-")
            if n not in na_saida and n not in primeira:
                primeira[n] = (cap, estilo(p) or "N", t[max(0, m.start() - 110):m.end() + 60])
    for n in sorted(primeira):
        cap, est, ctx = primeira[n]
        print(f"{n:>10} | cap {cap} [{est}] …{ctx}…")


if __name__ == "__main__":
    main()
