"""Fluxograma do procedimento, referenciais angulares e faixas angulares comparadas (valores do TCC)."""
import sys
sys.path.insert(0, "/tmp/claude-0/-home-user-tcc/400527cf-3a55-5158-84c1-9355393251e1/scratchpad/visual/figs")
from estilo import *
from fig_proprias import seta, pivo, caixa
import numpy as np
from matplotlib.patches import FancyBboxPatch, Arc, Rectangle, Patch
from matplotlib.lines import Line2D

# ------------------------------------------------------------------ fluxograma
def f_fluxograma():
    fig, ax = plt.subplots(figsize=(LARGURA, 11.6*CM)); fig.subplots_adjust(0.005, 0.005, 0.995, 0.995)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_axis_off()
    def bloco(x, y, w, h, sec, txt, cor=TINTA_2, fundo="white"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.005,rounding_size=0.012", fc=fundo, ec=cor, lw=1.0, zorder=3))
        if sec:
            ax.text(x + 0.012, y + h - 0.01, sec, fontsize=6.2, color=cor, va="top", fontweight="bold", zorder=4)
            ax.text(x + w/2, y + h*0.36, txt, fontsize=6.9, color=TINTA, ha="center", va="center", zorder=4, linespacing=1.15)
        else:
            ax.text(x + w/2, y + h/2, txt, fontsize=6.9, color=TINTA, ha="center", va="center", zorder=4, linespacing=1.15)
    def linha(pts, cor=CINZA, lw=1.0, ls="-"):
        pts = np.asarray(pts, float)
        ax.plot(pts[:-1, 0], pts[:-1, 1], color=cor, lw=lw, ls=ls, zorder=2)
        seta(ax, tuple(pts[-2]), tuple(pts[-1]), cor=cor, lw=lw, ms=7, ls=ls)
    xe, we = [0.03, 0.355, 0.68], 0.29
    ent = ["desenhos das patentes\n(sem cotas)", "curvas publicadas\n(sem unidade ou sem valores)", "membro de referência\nde de Leva (1996)"]
    for x, t in zip(xe, ent):
        bloco(x, 0.9, we, 0.085, None, t, cor=CINZA, fundo="#f4f3ef")
    xc, w, h, passo = 0.04, 0.44, 0.072, 0.0985
    cadeia = [("seção 3.1", "reconstrução geométrica em CAD"), ("seção 3.3", "referenciais e convenções angulares"),
              ("seção 3.4", "circuito vetorial e braço de momento"), ("seção 3.5", "caminho do elemento elástico, lei da mola e torque"),
              ("seção 3.6", "ponto morto e faixa sem torque"), ("seção 3.8", "trabalhos virtuais: conferência do braço de momento"),
              ("seção 3.9", "identificação dos parâmetros não publicados"), ("seções 3.10 e 3.11", "varredura paramétrica e verificações")]
    ys = [0.79 - k*passo for k in range(len(cadeia))]
    for (sec, txt), y in zip(cadeia, ys):
        cor = LARANJA if sec == "seção 3.9" else (VERDE if sec == "seção 3.8" else AZUL)
        bloco(xc, y, w, h, sec, txt, cor=cor)
    for k in range(len(ys) - 1):
        seta(ax, (xc + w/2, ys[k] - 0.004), (xc + w/2, ys[k + 1] + h + 0.006), cor=TINTA_2, lw=1.0, ms=7)
    linha([(xe[0] + we/2, 0.9 - 0.004), (xe[0] + we/2, ys[0] + h + 0.006)])
    # curvas publicadas -> identificação, por um canal à direita da coluna
    xcanal = 0.53
    linha([(xe[1] + we/2, 0.9 - 0.004), (xe[1] + we/2, 0.875), (xcanal, 0.875), (xcanal, ys[6] + h/2), (xc + w + 0.006, ys[6] + h/2)])
    # ramo do peso
    xr, wr = 0.6, 0.36
    bloco(xr, ys[1], wr, h, "seção 3.2", "parâmetros inerciais e transporte ao eixo", cor=AZUL)
    bloco(xr, ys[3], wr, h, "seção 3.7", "torque gravitacional, independente do mecanismo", cor=AZUL)
    linha([(xe[2] + we/2, 0.9 - 0.004), (xe[2] + we/2, ys[1] + h + 0.006)])
    seta(ax, (xr + wr/2, ys[1] - 0.004), (xr + wr/2, ys[3] + h + 0.006), cor=TINTA_2, lw=1.0, ms=7)
    linha([(xc + w + 0.006, ys[0] + h/2), (0.565, ys[0] + h/2), (0.565, ys[1] + h/2), (xr - 0.006, ys[1] + h/2)], cor=CINZA, lw=0.9, ls=(0, (3, 2)))
    ax.text(0.575, ys[0] + h/2 + 0.012, "massas e centros\nde massa do CAD", fontsize=6.0, color=TINTA_2, ha="left", va="bottom")
    # saída
    bloco(xr, ys[6] - 0.02, wr, h + 0.075, "capítulo 4", "torque do mecanismo (forma, ângulos e,\nsob hipótese, N·m) contra o torque\ngravitacional ou a curva publicada", cor=TINTA)
    seta(ax, (xr + wr/2, ys[3] - 0.004), (xr + wr/2, ys[6] + h + 0.061), cor=TINTA_2, lw=1.0, ms=7)
    linha([(xc + w + 0.006, ys[7] + h/2), (xr + wr/2, ys[7] + h/2), (xr + wr/2, ys[6] - 0.026)], cor=TINTA_2)
    ax.text(xr + wr/2 + 0.01, ys[7] - 0.012, "os mesmos passos para os\nexoesqueletos 1, 2 e 3", fontsize=6.4, color=TINTA_2, ha="left", va="top", style="italic")
    salvar(fig, "fig_fluxograma.png")

# ------------------------------------------------------------------ referenciais angulares
def boneco(ax, O, braco_ang, L=1.25, rot_braco=None):
    """Tronco vertical e braço a partir do ombro O, com direção braco_ang (graus, a partir de +x)."""
    ax.plot([O[0], O[0]], [O[1] + 0.55, O[1] - 1.5], color=CINZA, lw=7, alpha=0.3, solid_capstyle="round", zorder=1)
    ax.add_patch(plt.Circle((O[0], O[1] + 0.82), 0.22, color=CINZA, alpha=0.3, zorder=1))
    u = np.array([np.cos(np.radians(braco_ang)), np.sin(np.radians(braco_ang))])
    ax.plot([O[0], O[0] + L*u[0]], [O[1], O[1] + L*u[1]], color=TINTA, lw=3, solid_capstyle="round", zorder=3)
    pivo(ax, O, r=0.06)
    return u

def f_angulos():
    fig = plt.figure(figsize=(LARGURA, 5.6*CM))
    gs = fig.add_gridspec(1, 3, left=0.005, right=0.995, top=0.9, bottom=0.01, wspace=0.03)
    tit = ["(a) exoesqueleto 1", "(b) exoesqueleto 2", "(c) exoesqueleto 3"]
    for k, t in enumerate(tit):
        fig.text(0.01 + k/3, 0.97, t, fontsize=8, color=TINTA, va="top")
    def painel(k):
        ax = fig.add_subplot(gs[0, k]); ax.set_aspect("equal"); ax.set_axis_off(); ax.set_xlim(-0.6, 2.9); ax.set_ylim(-1.55, 1.2); return ax
    O = np.array([0.0, 0.0])
    # (a) elevação anatômica θ_el a partir do braço pendente; φ_pat a partir da horizontal
    ax = painel(0); ang = 30.0
    boneco(ax, O, ang)
    ax.plot([0, 0], [0, -1.35], color=TINTA_2, lw=0.9, ls=(0, (4, 3))); ax.plot([0, 1.55], [0, 0], color=TINTA_2, lw=0.9, ls=(0, (4, 3)))
    ax.add_patch(Arc(O, 1.0, 1.0, theta1=-90, theta2=ang, color=VERDE, lw=1.3)); ax.text(0.5, -0.3, "$\\theta_{el}$", color=VERDE, fontsize=8.5)
    ax.add_patch(Arc(O, 2.0, 2.0, theta1=0, theta2=ang, color=AZUL, lw=1.3)); ax.text(1.08, 0.25, "$\\varphi_{pat}$", color=AZUL, fontsize=8.5)
    ax.text(0.35, -0.75, "elevação anatômica $\\theta_{el}$\n$\\theta_{el} = \\varphi_{pat} + 90°$\n$\\theta^* = \\theta_{off} - \\varphi_{pat}$\nfaixa: 30° a 180,1°", fontsize=6.8, color=TINTA, va="top")
    # (b) anteversão θ_el (0° pendente, 90° horizontal à frente)
    ax = painel(1); ang = 20.0
    boneco(ax, O, ang)
    ax.plot([0, 0], [0, -1.35], color=TINTA_2, lw=0.9, ls=(0, (4, 3)))
    ax.add_patch(Arc(O, 1.0, 1.0, theta1=-90, theta2=ang, color=VERDE, lw=1.3)); ax.text(0.5, -0.3, "$\\theta_{el}$", color=VERDE, fontsize=8.5)
    ax.text(1.35, 0.62, "à frente", fontsize=7, color=TINTA_2, ha="center")
    seta(ax, (1.05, 0.48), (1.65, 0.48), cor=TINTA_2, lw=0.9, ms=7)
    ax.text(0.35, -0.75, "anteversão $\\theta_{el}$\n0°: braço pendente\n90°: horizontal à frente\n$q = \\theta_{el} + 90° + q_0$", fontsize=6.8, color=TINTA, va="top")
    # (c) Θ a partir da horizontal, positivo acima
    ax = painel(2); ang = 20.0
    boneco(ax, O, ang)
    ax.plot([0, 1.55], [0, 0], color=TINTA_2, lw=0.9, ls=(0, (4, 3))); ax.plot([0, 0], [0, -1.35], color=TINTA_2, lw=0.9, ls=(0, (4, 3)))
    ax.add_patch(Arc(O, 1.9, 1.9, theta1=0, theta2=ang, color=AZUL, lw=1.3)); ax.text(1.05, 0.15, "$\\Theta$", color=AZUL, fontsize=8.5)
    ax.text(0.35, -0.75, "ângulo $\\Theta$ com a horizontal\nelevação = $\\Theta$ + 90°\n$\\Theta = -(q + 26{,}741°)$\npose do CAD: $\\Theta$ = −88,465°", fontsize=6.8, color=TINTA, va="top")
    salvar(fig, "fig_angulos.png")

# ------------------------------------------------------------------ faixas angulares comparadas
def f_faixas():
    fig, ax = plt.subplots(figsize=(LARGURA, 9.4*CM)); fig.subplots_adjust(0.205, 0.32, 0.985, 0.97)
    eixos(ax, 0, 0); ax.grid(axis="y", visible=False)
    linhas = {"exoesqueleto 3\n(Θ + 90°)": 0, "exoesqueleto 2\n(anteversão)": 1, "exoesqueleto 1\n(elevação anatômica)": 2}
    hb = 0.30
    def faixa(y, a, b, cor, alfa=0.25, hatch=None, ec=None):
        ax.add_patch(Rectangle((a, y - hb/2), b - a, hb, fc=cor, alpha=alfa, ec=ec or "none", hatch=hatch, lw=0.6, zorder=2))
    def marca(y, x, simb, cor, tam=6.5, fc=None):
        ax.plot([x], [y], simb, color=cor, ms=tam, mfc=fc if fc is not None else cor, mec=cor, zorder=5, mew=1.2)
    # exoesqueleto 1
    y = 2
    faixa(y, 30, 180.1, AZUL, 0.18)
    faixa(y, 0, 30, CINZA, 0.25, hatch="////", ec=CINZA)
    marca(y, 30.485, "|", TINTA, 11)
    marca(y, 97.48, "D", AZUL); marca(y, 89.4, "^", TINTA)
    ax.text(15, y + 0.27, "zona neutra\n(patente)", fontsize=6.4, color=TINTA_2, ha="center", va="bottom")
    ax.text(31.5, y - 0.27, "ponto morto 30,5°", fontsize=6.4, color=TINTA_2, va="top")
    ax.text(99, y + 0.2, "97,5°", fontsize=6.6, color=AZUL, va="bottom"); ax.text(79, y + 0.2, "89,4°", fontsize=6.6, color=TINTA, va="bottom")
    # exoesqueleto 2
    y = 1
    faixa(y, 0, 180, AZUL, 0.18)
    faixa(y, 0, 24.549, CINZA, 0.25, hatch="\\\\\\\\", ec=CINZA)
    ax.add_patch(Rectangle((70, y - hb/2 - 0.04), 50, hb + 0.08, fill=False, ec=VERDE, lw=1.1, ls=(0, (3, 2)), zorder=3))
    marca(y, 14.3, "|", TINTA, 11)
    marca(y + 0.06, 79.1, "D", AZUL); marca(y - 0.06, 89.8, "^", TINTA)
    ax.text(12, y + 0.27, "regime II", fontsize=6.4, color=TINTA_2, ha="center", va="bottom")
    ax.text(13.5, y - 0.27, "razão nula na patente abaixo de cerca de 14°", fontsize=6.4, color=TINTA_2, va="top", ha="left")
    ax.text(100, y + 0.36, "faixa preferida pela patente para a força máxima (70° a 120°)", fontsize=6.4, color=VERDE, va="bottom", ha="center")
    ax.text(79.1, y + 0.2, "79,1°", fontsize=6.6, color=AZUL, va="bottom", ha="center"); ax.text(92, y - 0.06, "89,8°", fontsize=6.6, color=TINTA, va="center", ha="left")
    # exoesqueleto 3
    y = 0
    faixa(y, 15, 120, AZUL, 0.18)
    faixa(y, 112.0, 120, CINZA, 0.35)
    faixa(y, 33.6, 49.7, VERDE, 0.35); faixa(y, 66.2, 94.0, LARANJA, 0.30)
    marca(y + 0.13, 91, "D", AZUL, 5.8); marca(y - 0.13, 85.4, "D", AZUL, 5.8, fc="white"); marca(y, 89.4, "^", TINTA, 5.8)
    marca(y, 1.535, "|", TINTA, 11); marca(y, 11.4, "o", TINTA, 4.5, fc="white")
    ax.text(41.6, y + 0.2, "Z12", fontsize=6.4, color=VERDE, ha="center", va="bottom"); ax.text(80, y + 0.2, "Z11", fontsize=6.4, color=LARANJA, ha="center", va="bottom")
    ax.text(116, y + 0.2, "acima do\nlimite de subida", fontsize=6.2, color=TINTA_2, ha="center", va="bottom")
    ax.text(2.5, y - 0.22, "pose do CAD\n(Figura 14D)", fontsize=6.2, color=TINTA_2, va="top")
    ax.text(12.5, y + 0.2, "repouso\n(modelo)", fontsize=6.2, color=TINTA_2, va="bottom")
    ax.text(94.2, y + 0.13, "91°", fontsize=6.6, color=AZUL, va="center"); ax.text(82.4, y - 0.13, "85,4°", fontsize=6.6, color=AZUL, va="center", ha="right"); ax.text(89.4, y - 0.27, "89,4°", fontsize=6.6, color=TINTA, va="top", ha="center")
    ax.set_yticks(list(linhas.values())); ax.set_yticklabels(list(linhas.keys()), fontsize=7.4, color=TINTA)
    ax.set_xlim(0, 182); ax.set_ylim(-0.6, 2.6); ax.set_xticks(range(0, 181, 15))
    ax.set_xlabel("Ângulo do braço a partir da posição pendente (graus), na convenção de cada modelo")
    h = [Patch(fc=AZUL, alpha=0.18, label="faixa analisada"),
         Line2D([], [], ls="", marker="D", color=AZUL, ms=5.5, label="pico da assistência (modelo nos exoesqueletos 1 e 2; curva da patente no 3)"),
         Line2D([], [], ls="", marker="D", mfc="white", mec=AZUL, ms=5.5, label="pico do modelo (exoesqueleto 3)"),
         Line2D([], [], ls="", marker="^", color=TINTA, ms=5.5, label="pico do torque gravitacional"),
         Patch(fc=CINZA, alpha=0.25, hatch="////", ec=CINZA, label="faixa sem torque ou de regime II")]
    fig.legend(handles=h, loc="lower center", ncol=2, frameon=False, fontsize=6.8, bbox_to_anchor=(0.5, 0.0))
    salvar(fig, "fig_faixas.png")

if __name__ == "__main__":
    f_fluxograma(); f_angulos(); f_faixas()
