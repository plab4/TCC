"""Lista as anotações (comentários, realces, notas) de um PDF, com página, tipo, autor e texto.

Uso: python3 -I anotacoes.py <arquivo.pdf>
"""
import sys

from pypdf import PdfReader


def main():
    leitor = PdfReader(sys.argv[1])
    total = 0
    for i, pagina in enumerate(leitor.pages, 1):
        anots = pagina.get("/Annots")
        if not anots:
            continue
        for ref in anots:
            a = ref.get_object()
            tipo = a.get("/Subtype")
            if tipo == "/Link":
                continue
            total += 1
            conteudo = a.get("/Contents")
            autor = a.get("/T")
            rect = [round(float(x), 1) for x in a.get("/Rect", [])]
            quad = a.get("/QuadPoints")
            print(f"pág {i} | {tipo} | autor: {autor} | rect: {rect}")
            if conteudo:
                print(f"   texto: {conteudo}")
            if quad:
                print(f"   quadpoints: {[round(float(x), 1) for x in quad]}")
            popup = a.get("/Popup")
            if a.get("/IRT"):
                print("   (resposta a outra anotação)")
    print("anotações fora links:", total)


if __name__ == "__main__":
    main()
