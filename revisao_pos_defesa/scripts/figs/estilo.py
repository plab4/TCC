"""Estilo comum das figuras novas, igual ao das figuras já existentes no TCC."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.ticker import FuncFormatter
import glob
for f in glob.glob("/usr/share/fonts/opentype/inter/Inter-*.otf"):
    fm.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": "Inter", "font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
    "axes.unicode_minus": True, "mathtext.fontset": "custom",
    "mathtext.rm": "Inter", "mathtext.it": "Inter:italic", "mathtext.bf": "Inter:bold",
})
SUPERFICIE, TINTA, TINTA_2, GRADE = "#fcfcfb", "#0b0b0b", "#52514e", "#e6e5e1"
AZUL, LARANJA, VERDE, CINZA = "#2a78d6", "#eb6834", "#1baf7a", "#8a8984"
CM = 1/2.54
LARGURA = 16*CM          # largura útil da página (16 cm)
DPI = 300
OUT = "/tmp/claude-0/-home-user-tcc/400527cf-3a55-5158-84c1-9355393251e1/scratchpad/visual/figs/out/"
CROPS = "/tmp/claude-0/-home-user-tcc/400527cf-3a55-5158-84c1-9355393251e1/scratchpad/visual/figs/crops/"

def virgula(casas=0):
    return FuncFormatter(lambda x, pos: f"{x:.{casas}f}".replace(".", ",").replace("-", "−"))

def eixos(ax, casas_x=0, casas_y=0):
    ax.set_facecolor(SUPERFICIE)
    ax.grid(color=GRADE, linewidth=0.7)
    ax.set_axisbelow(True)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color(TINTA_2)
    ax.tick_params(colors=TINTA_2)
    ax.xaxis.set_major_formatter(virgula(casas_x))
    ax.yaxis.set_major_formatter(virgula(casas_y))

def salvar(fig, nome):
    fig.savefig(OUT + nome, dpi=DPI, facecolor=SUPERFICIE)
    plt.close(fig)
    print("salvo", nome)
