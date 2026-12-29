"""Desenha o movimento com as posicoes calculadas pelo MBDyn.

    python animar.py [--caso elevacao_com_exo_T4]

Le o .mov de saida/ (rodar elevacao.py antes) e grava poses.png e
movimento.gif. Cada corpo e desenhado a partir da posicao e do angulo do seu
proprio no; nada e recalculado a partir do angulo imposto.
"""
import argparse
from pathlib import Path

import matplotlib
import numpy as np

import validar as v

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.animation import FuncAnimation, PillowWriter  # noqa: E402

AQUI = Path(__file__).resolve().parent
NOS = {"BRACO": 2, "ANTEBRACO": 3, "MAO": 4}
NO_EXO, NO_A, NO_P, NO_78 = 5, 11, 12, 13
NOMES = {"BRACO": "braço", "ANTEBRACO": "antebraço", "MAO": "mão"}
CORES = {"BRACO": "#191919", "ANTEBRACO": "#666666", "MAO": "#a3a3a3"}
AZUL, LARANJA, GRADE = "#2a78d6", "#eb6834", "#e7e7e7"
PASSO, PARTIDA = 2.5e-4, 0.2      # s, iguais aos dos .mbd


def carregar(caso):
    """Pontos de cada corpo [mm] em cada passo, a partir dos nos."""
    p, arq = v.ler_parametros(), AQUI/"saida"/f"{caso}.mov"
    no = {r: v.ler_linhas(arq, r) for r in (*NOS.values(), NO_EXO, NO_A, NO_P,
                                            NO_78)}
    q, inicio = {"seg": {}}, 0.0
    for nome, r in NOS.items():
        a, cg = np.radians(no[r][:, 6]), no[r][:, 1:3]
        eixo = np.column_stack([np.cos(a), np.sin(a)])
        fim = inicio + p[f"L_{nome}"]
        q["seg"][nome] = (1e3*(cg + (inicio - p[f"XG_{nome}"])*eixo),
                          1e3*(cg + (fim - p[f"XG_{nome}"])*eixo), 1e3*cg)
        inicio = fim
    q["exo"], q["A"], q["P"], q["C"] = (1e3*no[r][:, 1:3]
                                        for r in (NO_EXO, NO_A, NO_P, NO_78))
    q["theta"] = no[NOS["BRACO"]][:, 6] + 90
    ap, ac = q["P"] - q["A"], q["C"] - q["A"]
    q["contato"] = ap[:, 0]*ac[:, 1] - ap[:, 1]*ac[:, 0] >= 0
    return q


def elastico(q, i):
    meio = [q["C"][i]] if q["contato"][i] else []
    return np.array([q["A"][i], *meio, q["P"][i]]).T


def limpar(ax, titulo):
    ax.set_aspect("equal")
    ax.set_title(titulo, fontsize=10, color="#191919")
    ax.grid(color=GRADE, lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[:].set_color(GRADE)
    ax.tick_params(colors="#666666", length=0, labelsize=8)
    ax.set_xlabel("x (mm)", color="#666666", fontsize=9)
    ax.set_ylabel("y (mm)", color="#666666", fontsize=9)


def poses(q, caminho):
    fig, ax = plt.subplots(figsize=(6.2, 7.4), constrained_layout=True)
    limpar(ax, "Posições calculadas pelo MBDyn, de 0° a 180°")
    fim = q["theta"].argmax()
    for alvo in range(0, 181, 30):
        i = np.abs(q["theta"][:fim + 1] - alvo).argmin()
        for nome, (a, b, cg) in q["seg"].items():
            ax.plot(*np.array([a[i], b[i]]).T, color=CORES[nome], lw=4,
                    solid_capstyle="round",
                    label=NOMES[nome] if alvo == 0 else None)
            ax.plot(*cg[i], "o", color="w", ms=8, mec=CORES[nome], mew=1.8,
                    label="centro de massa" if alvo == 0 and nome == "BRACO"
                    else None)
        ax.plot(*elastico(q, i), color=LARANJA, lw=1.5,
                label="elástico" if alvo == 0 else None)
        b = q["seg"]["MAO"][1][i]
        ax.annotate(f"{alvo}°", b, xytext=0.027*b, textcoords="offset points",
                    ha="center", va="center", fontsize=10, color="#191919")
    ax.plot(0, 0, "o", color=AZUL, ms=9, mec="w", mew=1.5,
            label="articulação 20 e ombro")
    ax.plot(*q["A"][0], "s", color=AZUL, ms=8, mec="w", mew=1.5,
            label="ancoragem A (barra 18)")
    ax.set(xlim=(-190, 760), ylim=(-730, 730))
    fig.legend(frameon=False, fontsize=8, loc="outside lower center", ncols=4,
               labelcolor="#666666")
    fig.savefig(caminho, dpi=170, facecolor="white")
    plt.close(fig)


def animacao(q, caminho, qps=12.5):     # 80 ms por quadro, exato no GIF
    n0 = round(PARTIDA/PASSO)
    quadros = np.arange(n0, len(q["theta"]), round(1/qps/PASSO))
    fig, (ax, zoom) = plt.subplots(1, 2, figsize=(8.6, 5.6), width_ratios=(1, 1),
                                   constrained_layout=True)
    limpar(ax, "Conjunto")
    limpar(zoom, "Detalhe na articulação 20")
    ax.set(xlim=(-190, 700), ylim=(-690, 690))
    zoom.set(xlim=(-48, 48), ylim=(-74, 74))
    itens = []
    for e in (ax, zoom):
        el, = e.plot([], [], color=LARANJA, lw=2, label="elástico", zorder=4)
        al, = e.plot([], [], color=AZUL, lw=3, label="alavanca do exo",
                     solid_capstyle="round", zorder=3)
        segs = {n: e.plot([], [], color=CORES[n], lw=5 if e is ax else 7,
                          alpha=1 if e is ax else 0.25, label=NOMES[n],
                          solid_capstyle="round")[0] for n in NOS}
        cgs, = e.plot([], [], "o", color="w", mec="#191919", mew=1.5, ms=7,
                      zorder=5, ls="", label="centro de massa")
        e.plot(0, 0, "o", color=AZUL, ms=7, mec="w", zorder=6)
        itens.append((el, al, segs, cgs))
    ax.plot(*q["A"][0], "s", color=AZUL, ms=7, mec="w")
    c78, = zoom.plot([], [], "o", color="#191919", ms=9, mec="w", zorder=7,
                     ls="", label="elemento 78")
    fig.legend(handles=[*ax.get_legend_handles_labels()[0], c78],
               frameon=False, fontsize=8, loc="outside lower center", ncols=7,
               labelcolor="#666666")
    titulo = fig.suptitle("", fontsize=11, color="#191919")

    def quadro(i):
        for el, al, segs, cgs in itens:
            el.set_data(*elastico(q, i))
            al.set_data([0, q["P"][i, 0]], [0, q["P"][i, 1]])
            for nome, linha in segs.items():
                a, b, _ = q["seg"][nome]
                linha.set_data(*np.array([a[i], b[i]]).T)
            cgs.set_data(*np.array([*(s[2][i] for s in q["seg"].values()),
                                    q["exo"][i]]).T)
        c78.set_data([q["C"][i, 0]], [q["C"][i, 1]])
        regime = "II (encosta no 78)" if q["contato"][i] else "I (livre)"
        titulo.set_text(f"t = {(i - n0)*PASSO:4.1f} s    θ = {q['theta'][i]:3.0f}°"
                        f"    regime {regime}".replace(".", ","))

    # o arranjo e calculado uma vez so; refaze-lo a cada quadro e lento
    quadro(n0)
    fig.canvas.draw()
    fig.set_layout_engine("none")
    FuncAnimation(fig, quadro, quadros).save(caminho, PillowWriter(fps=qps),
                                             dpi=100)
    plt.close(fig)


if __name__ == "__main__":
    leitor = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    leitor.add_argument("--caso", default="elevacao_com_exo_T4")
    a = leitor.parse_args()
    dados = carregar(a.caso)
    # os segmentos tem de continuar ligados nas juntas
    s = dados["seg"]
    abertura = max(np.abs(s["BRACO"][0]).max(),
                   np.abs(s["BRACO"][1] - s["ANTEBRACO"][0]).max(),
                   np.abs(s["ANTEBRACO"][1] - s["MAO"][0]).max())
    print(f"theta de {dados['theta'].min():.3f} a {dados['theta'].max():.3f} "
          f"graus; maior abertura nas juntas: {abertura:.2e} mm")
    poses(dados, AQUI/"saida"/"poses.png")
    animacao(dados, AQUI/"saida"/"movimento.gif")
