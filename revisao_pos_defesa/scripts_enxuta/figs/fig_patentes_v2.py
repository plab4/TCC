"""Figuras montadas com desenhos originais das patentes e chave de leitura em português."""
import sys
sys.path.insert(0, "/tmp/claude-0/-home-user-tcc/400527cf-3a55-5158-84c1-9355393251e1/scratchpad/visual/figs")
import estilo
estilo.OUT = "/tmp/claude-0/-home-user-tcc/400527cf-3a55-5158-84c1-9355393251e1/scratchpad/enxuto/figs/out/"
from estilo import *
import numpy as np
from PIL import Image
from matplotlib.patches import Circle

CAT = {"F": ("origem da força", LARANJA), "T": ("transmissão", AZUL), "E": ("eixo de rotação", TINTA),
       "U": ("ligação ao usuário", VERDE), "G": ("grandeza indicada", CINZA)}

def img(ax, nome, titulo=None, letra=None):
    a = np.asarray(Image.open(CROPS + nome + ".png").convert("L"))
    ax.imshow(a, cmap="gray", vmin=0, vmax=255, interpolation="lanczos")
    ax.set_axis_off()
    if letra or titulo:
        ax.set_title(f"({letra}) {titulo}" if letra else titulo, loc="left", fontsize=8.5, color=TINTA, pad=3)

def chave(ax, itens, colunas=2, fonte=7.2, entrelinha=1.0, titulo_cat=True, larg_num=None):
    """itens: lista de (cat, numeral, texto). Desenha uma chave numeral -> nome, com marcador por categoria."""
    ax.set_axis_off(); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    fig = ax.figure
    larg_ax = ax.get_position().width*fig.get_size_inches()[0]   # polegadas
    pol = lambda d: d/larg_ax                                      # polegadas -> fração do eixo
    n = len(itens); por_col = int(np.ceil(n/colunas))
    dy = 1.0/(por_col + (1.3 if titulo_cat else 0.3))
    y0 = 1 - dy*0.6
    larg_col = {}
    for k, (cat, num, txt) in enumerate(itens):
        c = k//por_col
        larg_col[c] = max(larg_col.get(c, 0), len(num)*0.060*fonte/7 + 0.07)
    for k, (cat, num, txt) in enumerate(itens):
        c, r = divmod(k, por_col)
        x = c/colunas
        y = y0 - r*dy*entrelinha
        ln = larg_num if larg_num is not None else larg_col[c]
        ax.plot([x + pol(0.04)], [y], "o", ms=3.2, color=CAT[cat][1], transform=ax.transAxes, clip_on=False)
        ax.text(x + pol(0.09), y, num, fontsize=fonte, fontweight="bold", color=TINTA, va="center", transform=ax.transAxes)
        ax.text(x + pol(0.09 + ln), y, txt, fontsize=fonte, color=TINTA_2, va="center", transform=ax.transAxes)
    if titulo_cat:
        cats = []
        for cat, _, _ in itens:
            if cat not in cats: cats.append(cat)
        xx, yy = 0.0, 0.03 + (dy*0.55 if larg_ax < 4.5 else 0)
        for cat in cats:
            passo = pol(0.09 + 0.052*len(CAT[cat][0])*fonte/7 + 0.16)
            if xx + passo > 1.0:
                xx, yy = 0.0, yy - dy*0.55
            ax.plot([xx + pol(0.04)], [yy], "o", ms=3.2, color=CAT[cat][1], transform=ax.transAxes, clip_on=False)
            ax.text(xx + pol(0.09), yy, CAT[cat][0], fontsize=fonte - 0.4, color=TINTA_2, va="center", transform=ax.transAxes)
            xx += passo

# ------------------------------------------------------------------ F1: usuários
def f_usuarios():
    fig = plt.figure(figsize=(LARGURA, 10.4*CM))
    gs = fig.add_gridspec(2, 3, height_ratios=[7.0, 2.6], width_ratios=[0.687, 0.670, 0.835],
                          left=0.01, right=0.99, top=0.94, bottom=0.01, wspace=0.08, hspace=0.04)
    paineis = [("us554_fig1", "a", "US 9.889.554 B2, Figura 1",
                [("U", "100", "exoesqueleto"), ("U", "102", "base de ombro"), ("U", "104", "mecanismo do elo do braço"),
                 ("U", "106", "acoplamento do braço"), ("F", "108", "gerador de torque"), ("E", "151", "junta"),
                 ("G", "208", "linha da gravidade"), ("G", "280", "torque de apoio")]),
               ("ep_fig1", "b", "EP 3 504 033 B1, Figura 1",
                [("U", "2", "usuário"), ("U", "6", "elemento de apoio do braço"), ("U", "10", "concha do braço"),
                 ("T", "18", "barra de transmissão de força"), ("E", "20", "articulação"), ("F", "26", "atuador passivo"),
                 ("U", "16", "elemento de contra-apoio"), ("T", "28", "elemento de alavanca")]),
               ("us374_fig13b", "c", "US 9.737.374 B2, Figura 13B",
                [("U", "U", "usuário"), ("U", "500", "sistema de apoio"), ("U", "505", "conjunto de apoio do braço"),
                 ("U", "510", "arnês"), ("E", "552", "pivô vertical do ombro"), ("E", "584", "pivô horizontal do ombro")])]
    for k, (nome, letra, titulo, itens) in enumerate(paineis):
        img(fig.add_subplot(gs[0, k]), nome, titulo, letra)
        chave(fig.add_subplot(gs[1, k]), itens, colunas=1, fonte=6.6, titulo_cat=False)
    salvar(fig, "fig_usuarios.png")

# ------------------------------------------------------------------ F4: exoesqueleto 1
def f_exo1():
    fig = plt.figure(figsize=(LARGURA, 9.4*CM))
    gs = fig.add_gridspec(2, 2, height_ratios=[5.6, 3.1], width_ratios=[0.85, 2.17],
                          left=0.01, right=0.99, top=0.94, bottom=0.01, wspace=0.05, hspace=0.06)
    img(fig.add_subplot(gs[0, 0]), "us554_fig4", "Figura 4: braço apoiado", "a")
    img(fig.add_subplot(gs[0, 1]), "us554_fig42", "Figura 42: gerador de torque em corte", "b")
    itens = [("F", "180", "mola helicoidal de tração"), ("F", "178", "gerador de força de tração"),
             ("T", "182", "cabo"), ("T", "183", "polia (tambor) no elo distal"),
             ("T", "176", "fixação do cabo no elo proximal"), ("T", "179", "junção da mola com o cabo"),
             ("E", "151", "junta (pivô O do modelo)"), ("U", "150", "elo proximal, ligado à base de ombro"),
             ("U", "152", "elo distal, paralelo ao braço"), ("U", "106", "acoplamento do braço"),
             ("G", "193", "primeiro ângulo, entre os elos"), ("G", "195", "ângulo de transição"),
             ("G", "280", "torque de apoio"), ("G", "208", "linha da gravidade")]
    chave(fig.add_subplot(gs[1, :]), itens, colunas=3, fonte=6.8)
    salvar(fig, "fig_painel_exo1.png")

# ------------------------------------------------------------------ F5: exoesqueleto 2
def f_exo2():
    fig = plt.figure(figsize=(LARGURA, 11.4*CM))
    gs = fig.add_gridspec(2, 2, height_ratios=[7.0, 2.9], width_ratios=[0.89, 1.28],
                          left=0.01, right=0.99, top=0.95, bottom=0.01, wspace=0.05, hspace=0.05)
    img(fig.add_subplot(gs[0, 0]), "ep_fig18", "Figura 18: vista frontal", "a")
    img(fig.add_subplot(gs[0, 1]), "ep_fig22", "Figura 22: braço elevado e baixado", "b")
    itens = [("F", "26", "atuador passivo (elástico)"), ("T", "78", "elemento de encosto"),
             ("T", "80, 84", "saliências"), ("E", "20", "articulação"),
             ("T", "18", "barra de transmissão de força"), ("U", "16", "elemento de contra-apoio"),
             ("U", "8", "elemento distanciador"), ("U", "10", "concha do braço"),
             ("U", "6", "elemento de apoio do braço"), ("U", "30", "alça de ombro"),
             ("U", "2, 4", "usuário e braço"), ("G", "50", "sentido de movimento")]
    chave(fig.add_subplot(gs[1, :]), itens, colunas=3, fonte=6.8)
    salvar(fig, "fig_painel_exo2.png")

# ------------------------------------------------------------------ F6: exoesqueleto 3
def f_exo3():
    fig = plt.figure(figsize=(LARGURA, 15.6*CM))
    gs = fig.add_gridspec(2, 2, height_ratios=[10.0, 5.0], width_ratios=[0.66, 1.79],
                          left=0.01, right=0.99, top=0.965, bottom=0.01, wspace=0.04, hspace=0.06)
    img(fig.add_subplot(gs[0, :]), "us374_fig14cd", "Figuras 14C e 14D: braço elevado e baixado", "a")
    img(fig.add_subplot(gs[1, 0]), "us374_fig15b", "Figura 15B: came 570 em corte", "b")
    itens = [("F", "636", "mola, presa ao chassi"), ("T", "634", "cabo da mola"),
             ("T", "630", "polia de reversão (pino 632)"), ("T", "573", "fixação do cabo 634 no came"),
             ("T", "570", "polia secundária (came)"), ("T", "564", "polia primária, solidária ao came"),
             ("T", "561", "fixação do cabo 560 na primária"), ("T", "560", "cabo de ancoragem"),
             ("T", "562", "ponto de ancoragem, no suporte"), ("E", "572", "pino das polias, no chassi"),
             ("E", "584", "pivô horizontal do ombro"), ("U", "580", "chassi do apoio de braço"),
             ("U", "600", "apoio de braço"), ("G", "Z10 a Z12", "zonas do canal do came"),
             ("G", "R20 a R25", "raios cotados do came")]
    chave(fig.add_subplot(gs[1, 1]), itens, colunas=2, fonte=6.6)
    salvar(fig, "fig_painel_exo3.png")

# ------------------------------------------------------------------ F8: curvas publicadas
def f_curvas():
    fig = plt.figure(figsize=(LARGURA, 11.2*CM))
    gs = fig.add_gridspec(2, 2, left=0.01, right=0.99, top=0.95, bottom=0.01, wspace=0.05, hspace=0.12)
    img(fig.add_subplot(gs[0, 0]), "us554_fig62", "US 9.889.554 B2, Figura 62", "a")
    img(fig.add_subplot(gs[0, 1]), "ep_fig16", "EP 3 504 033 B1, Figura 16", "b")
    img(fig.add_subplot(gs[1, 0]), "us374_fig16", "US 9.737.374 B2, Figura 16", "c")
    ax = fig.add_subplot(gs[1, 1]); ax.set_axis_off(); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    linhas = [("(a)", "ordenada “Torque”, com valores e sem unidade;", "linha cheia 280: perfil de torque de apoio;", "tracejada 198: perfil do torque do peso do braço;", "abscissa: ângulo do elo distal com a horizontal."),
              ("(b)", "ordenada sem rótulo nem valores, só a grade;", "três curvas do mesmo atuador, com", "pré-tensões diferentes; abscissa: anteversão.", ""),
              ("(c)", "ordenada “Moment”, sem unidade;", "AASM: momento de elevação do dispositivo;", "AWM: momento do peso do braço;", "RM = AASM + AWM; abscissa: ângulo Θ.")]
    y = 0.95
    for letra, *txt in linhas:
        ax.text(0.02, y, letra, fontsize=7.4, fontweight="bold", color=TINTA, va="top")
        for t in txt:
            if t:
                ax.text(0.10, y, t, fontsize=7.4, color=TINTA_2, va="top"); y -= 0.075
        y -= 0.045
    salvar(fig, "fig_curvas_patentes.png")

if __name__ == "__main__":
    f_exo3()
