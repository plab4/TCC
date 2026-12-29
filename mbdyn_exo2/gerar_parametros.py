"""Gera parametros.set para o MBDyn a partir de torque_model_ottobock.py.

Nenhum numero do mecanismo e digitado aqui: geometria, massas e inercias saem
do modelo estatico, e s0 e K saem de results/ottobock_tcc_numeros.json. As
unidades passam de mm, N/mm e kg*mm^2 para o SI.

    python gerar_parametros.py                      (curva tracejada, K = K40)
    python gerar_parametros.py --curva pontilhada
    python gerar_parametros.py --k 3.0              (N/mm)
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import torque_model_ottobock as m  # noqa: E402

NUMEROS = AQUI.parent/"results"/"ottobock_tcc_numeros.json"


def geometria():
    par = m.PARAMETROS_CAD
    return m.montar_geometria(
        par["C1"], par["C2"], m.derivar_alpha(par["GAMMA"]), par["GAMMA"],
        m.C3_MODELO, par["BETA"], par["P"],
        m.derivar_phi(par["PHI_ABS_POSE"], par["Q_POSE"]),
        m.derivar_delta(par["Q_POSE"], par["BRACO_POSE"]))


def conjunto():
    return m.montar_conjunto_braco(
        m.ESTATURA, m.MASSA_CORPORAL, m.DE_LEVA_TAB4,
        (m.MASSA_BRACO_EXO, m.CG_BRACO_EXO_FUSION, m.IZZ_CG_BRACO_EXO),
        m.O_FUSION, m.PARAMETROS_CAD["BRACO_POSE"])


def projeto(curva="tracejada", k=None):
    """(s0 mm, K N/mm). K40 so existe para a curva do projeto (tracejada)."""
    d = json.loads(NUMEROS.read_text(encoding="utf-8"))
    s0 = d["razoes"]["s0"][curva]
    return s0, (d["projeto"]["K"] if k is None else k)


def texto(curva="tracejada", k=None):
    geo, e = geometria(), m.E_CAD
    s0, k_nmm = projeto(curva, k)
    ax, ay = m.ponto_A(geo)
    # referencial do braco: x ao longo do eixo do braco, que aponta em
    # theta - 90 graus; a alavanca faz com ele 180 graus + delta
    q_local = np.pi + geo.delta
    px, py = m.ponto_P(q_local, e, geo)
    cx, cy = m.ponto_78(q_local, geo)
    d78 = m.calculate_d(e, geo)
    linhas = [
        "# GERADO por gerar_parametros.py. Nao editar a mao.",
        "# Origem: torque_model_ottobock.py e results/ottobock_tcc_numeros.json.",
        f"# Curva da Figura 16 da EP 3 504 033 B1: {curva}. Unidades SI.",
        "",
        "# ancoragem A no tronco, em relacao ao pivo O [m]",
        ("X_A", ax/1e3), ("Y_A", ay/1e3),
        "# pino P da alavanca, no referencial do braco [m]",
        ("X_P", px/1e3), ("Y_P", py/1e3),
        "# elemento 78, no referencial do braco [m]",
        ("X_C", cx/1e3), ("Y_C", cy/1e3),
        "# elastico: comprimento livre, trecho 78-P e rigidez.",
        "# K = K40 e hipotese de projeto (40 % do peso a 90 graus), nao medida.",
        ("L_LIVRE", s0/1e3), ("D_78P", d78/1e3), ("K_EL", k_nmm*1e3),
        "",
        "# gravidade [m/s^2]",
        ("G_ACEL", m.GRAVIDADE),
    ]
    nomes = ("BRACO", "ANTEBRACO", "MAO", "EXO")
    for nome, c in zip(nomes, conjunto()["corpos"], strict=True):
        linhas += [f"# {nome.lower()}: massa [kg], CG no referencial do braco "
                   "[m], Izz no CG [kg m^2]",
                   (f"M_{nome}", c["massa"]), (f"XG_{nome}", c["pos"][0]/1e3),
                   (f"YG_{nome}", c["pos"][1]/1e3),
                   (f"J_{nome}", c["izz_cg"]/1e6)]
    escala = m.ESTATURA/m.ESTATURA_REF_DE_LEVA
    linhas += ["", "# comprimentos dos segmentos (De Leva), do ombro para a mao "
               "[m]"]
    linhas += [(f"L_{nome}", seg[2]*escala/1e3)
               for nome, seg in zip(nomes, m.DE_LEVA_TAB4)]
    return "\n".join(x if isinstance(x, str) else
                     f"set: const real {x[0]} = {float(x[1])!r};"
                     for x in linhas) + "\n"


if __name__ == "__main__":
    leitor = argparse.ArgumentParser(description="Gera parametros.set")
    leitor.add_argument("--curva", default="tracejada",
                        choices=("pontilhada", "tracejada", "continua"))
    leitor.add_argument("--k", type=float, default=None, help="K em N/mm")
    a = leitor.parse_args()
    (AQUI/"parametros.set").write_text(texto(a.curva, a.k), encoding="ascii")
    print((AQUI/"parametros.set").read_text())
