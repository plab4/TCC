"""Junta cada caso da elevacao num arquivo .mbd unico, sem includes.

    python juntar.py

Grava arquivo_unico/exo_2_completo.mbd (com o exo) e exo_2_sem_exo.mbd (so o
membro), que rodam sozinhos em qualquer pasta: mbdyn -f exo_2_completo.mbd
O calculo e o mesmo; so a saida e gravada a cada 10 passos (2,5 ms), para os
arquivos de resultado ficarem 10 vezes menores.
Os arquivos de origem continuam sendo os da pasta mbdyn_exo2; depois de
altera-los, rodar este script de novo.
"""
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SAIDAS = {"elevacao_com_exo.mbd": "exo_2_completo.mbd",
          "elevacao_sem_exo.mbd": "exo_2_sem_exo.mbd"}
INCLUDE = re.compile(r'^\s*include:\s*"([^"]+)";\s*$')


def expandir(nome):
    linhas = []
    for linha in (AQUI/nome).read_text(encoding="ascii").splitlines():
        achado = INCLUDE.match(linha)
        linhas += expandir(achado[1]) if achado else [linha]
    return linhas


if __name__ == "__main__":
    pasta = AQUI/"arquivo_unico"
    pasta.mkdir(exist_ok=True)
    for origem, destino in SAIDAS.items():
        texto = "\n".join([f"# Gerado por juntar.py a partir de {origem}.",
                           *expandir(origem)]) + "\n"
        marca = "\tskip initial joint assembly;\n"
        if texto.count(marca) != 1:
            raise SystemExit(f"{origem}: nao achei onde por o output meter")
        texto = texto.replace(marca, marca + "\t# grava 1 a cada 10 passos\n"
                              "\toutput meter: meter, 0., forever, steps, 10;\n")
        if re.search(r"^\s*include\s*:", texto, re.M):
            raise SystemExit(f"{origem}: sobrou um include")
        (pasta/destino).write_text(texto, encoding="ascii", newline="\n")
        print(destino, len(texto), "bytes")
