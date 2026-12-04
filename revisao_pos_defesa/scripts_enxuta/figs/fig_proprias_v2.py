"""Figuras elaboradas pelo autor: demanda gravitacional, classificação, princípio de funcionamento,
fluxograma, referenciais angulares e faixas angulares comparadas. Valores tirados do TCC."""
import sys
sys.path.insert(0, "/tmp/claude-0/-home-user-tcc/400527cf-3a55-5158-84c1-9355393251e1/scratchpad/visual/figs")
import estilo
estilo.OUT = "/tmp/claude-0/-home-user-tcc/400527cf-3a55-5158-84c1-9355393251e1/scratchpad/enxuto/figs/out/"
from estilo import *
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Arc, Polygon, Rectangle

def seta(ax, p0, p1, cor=TINTA, lw=1.2, estilo="-|>", ms=8, ls="-", z=3, conn=None):
    a = FancyArrowPatch(p0, p1, arrowstyle=estilo, mutation_scale=ms, color=cor, lw=lw, linestyle=ls, zorder=z,
                        shrinkA=0, shrinkB=0, connectionstyle=conn or "arc3")
    ax.add_patch(a); return a

def mola(ax, p0, p1, n=7, amp=0.06, cor=LARANJA, lw=1.3, z=3):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    v = p1 - p0; L = np.hypot(*v); t = v/L; nrm = np.array([-t[1], t[0]])
    xs = [p0, p0 + t*L*0.12]
    for k in range(2*n):
        s = 0.12 + 0.76*(k + 0.5)/(2*n)
        xs.append(p0 + t*L*s + nrm*amp*(1 if k % 2 == 0 else -1))
    xs += [p0 + t*L*0.88, p1]
    xs = np.array(xs); ax.plot(xs[:, 0], xs[:, 1], color=cor, lw=lw, zorder=z, solid_joinstyle="miter")

def pivo(ax, p, r=0.05, z=6):
    ax.add_patch(Circle(p, r, facecolor="white", edgecolor=TINTA, lw=1.2, zorder=z))
    ax.add_patch(Circle(p, r*0.35, facecolor=TINTA, edgecolor=TINTA, lw=0, zorder=z + 1))

def torque(ax, c, r, a0, a1, cor=VERDE, rotulo=None, lw=1.6, pos=None):
    th = np.radians(np.linspace(a0, a1, 40))
    xs, ys = c[0] + r*np.cos(th), c[1] + r*np.sin(th)
    ax.plot(xs[:-3], ys[:-3], color=cor, lw=lw, zorder=7)
    seta(ax, (xs[-4], ys[-4]), (xs[-1], ys[-1]), cor=cor, lw=lw, ms=9, z=7)
    if rotulo:
        p = pos if pos else (c[0] + r*1.25*np.cos(th[len(th)//2]), c[1] + r*1.25*np.sin(th[len(th)//2]))
        ax.text(*p, rotulo, color=cor, fontsize=7.5, ha="center", va="center", zorder=8)

def perp(ax, O, A, B, cor=TINTA_2, rot="m"):
    """Segmento perpendicular de O à reta AB (braço de momento)."""
    O, A, B = map(lambda x: np.asarray(x, float), (O, A, B))
    t = (B - A)/np.hypot(*(B - A)); H = A + t*np.dot(O - A, t)
    ax.plot([O[0], H[0]], [O[1], H[1]], color=cor, lw=1.0, ls=(0, (3, 2)), zorder=4)
    return H

# ------------------------------------------------------------------ demanda gravitacional
def f_gravidade():
    fig = plt.figure(figsize=(LARGURA, 6.6*CM))
    gs = fig.add_gridspec(1, 2, width_ratios=[0.85, 1.25], left=0.02, right=0.98, top=0.9, bottom=0.17, wspace=0.18)
    ax = fig.add_subplot(gs[0, 0]); ax.set_aspect("equal"); ax.set_axis_off()
    th = 60.0; d = 1.6; L = 2.6
    O = np.array([0.0, 0.0]); u = np.array([np.sin(np.radians(th)), -np.cos(np.radians(th))])
    ax.plot([0, 0], [0.9, -0.2], color=CINZA, lw=6, solid_capstyle="round", alpha=0.35, zorder=1)   # tronco
    ax.plot([0, 0], [0, -2.5], color=CINZA, lw=0.9, ls=(0, (4, 3)), zorder=2)                     # braço pendente
    ax.text(0.06, -2.45, "braço pendente", fontsize=7, color=TINTA_2, va="bottom")
    ax.plot([O[0], O[0] + L*u[0]], [O[1], O[1] + L*u[1]], color=TINTA, lw=3.2, solid_capstyle="round", zorder=3)
    G = O + d*u
    ax.add_patch(Circle(G, 0.08, facecolor=AZUL, edgecolor="white", lw=1, zorder=6))
    seta(ax, G, G + np.array([0, -0.85]), cor=AZUL, lw=1.4)
    ax.text(G[0] + 0.08, G[1] - 0.62, "$Mg$", color=AZUL, fontsize=8.5)
    ax.plot([0, G[0]], [G[1], G[1]], color=LARANJA, lw=1.1, ls=(0, (3, 2)), zorder=4)
    ax.text(G[0]/2 + 0.1, G[1] - 0.1, "$x_g = d\\,\\sin\\theta$", color=LARANJA, fontsize=8, ha="center", va="top")
    ax.text(O[0] + 0.55*u[0] + 0.1, O[1] + 0.55*u[1] + 0.12, "$d$", fontsize=8.5, color=TINTA)
    ax.add_patch(Arc(O, 0.55, 0.55, theta1=-90, theta2=-90 + th, color=VERDE, lw=1.2, zorder=5))
    ax.text(0.12, -0.38, "$\\theta$", color=VERDE, fontsize=9)
    pivo(ax, O, r=0.09)
    ax.text(-0.14, 0.05, "ombro", fontsize=7.5, color=TINTA, ha="right")
    ax.text(G[0] - 0.05, -2.95, "$\\tau_g = M g\\, d\\, \\sin\\theta$", fontsize=9, color=TINTA, ha="center")
    ax.set_xlim(-1.0, 2.6); ax.set_ylim(-3.2, 1.0)
    ax.set_title("(a) braço estendido como alavanca", loc="left", fontsize=8.5, color=TINTA)
    # curva do membro de referência
    ax2 = fig.add_subplot(gs[0, 1]); eixos(ax2, 0, 0)
    t = np.linspace(0, 180, 361); Mgd = 10.55
    ax2.axvspan(90, 180, color=GRADE, alpha=0.55, lw=0)
    ax2.text(135, 1.0, "mãos acima da\nlinha do ombro", fontsize=7, color=TINTA_2, ha="center")
    ax2.plot(t, Mgd*np.sin(np.radians(t)), color=AZUL, lw=1.8)
    ax2.plot([90], [Mgd], "o", color=AZUL, ms=4)
    ax2.text(96, 11.15, "10,55 N·m em 90°", fontsize=7.5, color=TINTA)
    ax2.set_xlim(0, 180); ax2.set_ylim(0, 12); ax2.set_xticks(range(0, 181, 30))
    ax2.set_xlabel("Elevação do braço, θ (graus)"); ax2.set_ylabel("Torque do peso (N·m)")
    ax2.set_title("(b) membro superior de referência", loc="left", fontsize=8.5, color=TINTA)
    salvar(fig, "fig_gravidade.png")

# ------------------------------------------------------------------ classificação
def caixa(ax, xy, w, h, texto, cor=TINTA_2, fundo="white", fs=7.4, peso="normal", ec=None):
    b = FancyBboxPatch(xy, w, h, boxstyle="round,pad=0.012,rounding_size=0.02", fc=fundo, ec=ec or cor, lw=1.0, zorder=3)
    ax.add_patch(b)
    ax.text(xy[0] + w/2, xy[1] + h/2, texto, ha="center", va="center", fontsize=fs, color=TINTA, fontweight=peso, zorder=4, linespacing=1.25)

def f_classificacao():
    fig, ax = plt.subplots(figsize=(LARGURA, 6.4*CM)); fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_axis_off()
    cols = [("Ativo", AZUL, ["fonte externa\nde energia", "atuadores, sensores\ne malha de controle", "torque comandado\npelo controle"]),
            ("Passivo", LARANJA, ["elemento elástico:\narmazena e restitui energia", "mecanismo: cabo, polia,\ncame ou alavanca", "torque τ(θ) fixado\nno projeto"]),
            ("Semipassivo", VERDE, ["elemento elástico", "regulação mecânica\ndo nível de assistência,\nsem injetar energia", "torque τ(θ) com\nnível ajustável"])]
    w, h = 0.27, 0.19
    for k, (nome, cor, etapas) in enumerate(cols):
        x = 0.035 + k*0.33
        ax.text(x + w/2, 0.93, nome, ha="center", fontsize=9, fontweight="bold", color=cor)
        ys = [0.64, 0.37, 0.10]
        for j, (y, txt) in enumerate(zip(ys, etapas)):
            caixa(ax, (x, y), w, h, txt, cor=cor, fundo="white" if j < 2 else "#f4f3ef")
            if j < 2:
                seta(ax, (x + w/2, y - 0.005), (x + w/2, ys[j + 1] + h + 0.01), cor=cor, lw=1.1)
    ax.text(0.035 + 0.33 + w/2, 0.865, "objeto deste trabalho", ha="center", fontsize=7, color=TINTA_2, style="italic")
    salvar(fig, "fig_classificacao.png")

# ------------------------------------------------------------------ princípio de funcionamento
def tangente(C, R, Pt, lado=+1):
    """Ponto de tangência no círculo (C, R) da reta que passa por Pt; lado escolhe o ramo."""
    C, Pt = np.asarray(C, float), np.asarray(Pt, float)
    v = Pt - C; d = np.hypot(*v); a0 = np.arctan2(v[1], v[0]); b = np.arccos(R/d)
    return C + R*np.array([np.cos(a0 + lado*b), np.sin(a0 + lado*b)])

def f_principio():
    fig = plt.figure(figsize=(LARGURA, 12.4*CM))
    gs = fig.add_gridspec(2, 3, height_ratios=[0.86, 1.0], left=0.005, right=0.995, top=0.95, bottom=0.005, wspace=0.03, hspace=0.04)
    caixa_xy = dict(xlim=(-1.1, 3.0), ylim=(-1.95, 1.3))
    titulos = ["(a) exoesqueleto 1", "(b) exoesqueleto 2", "(c) exoesqueleto 3"]
    for k, t in enumerate(titulos):
        fig.text(0.01 + k/3, 0.975, t, fontsize=8.5, color=TINTA, va="top")
    def painel(k):
        ax = fig.add_subplot(gs[0, k]); ax.set_axis_off(); ax.set_aspect("equal", adjustable="box")
        ax.set_xlim(*caixa_xy["xlim"]); ax.set_ylim(*caixa_xy["ylim"]); return ax
    fs = 6.8
    # ---------- (a) exoesqueleto 1: mola, cabo e tambor
    ax = painel(0)
    O = np.array([0.0, 0.0]); D = np.array([2.45, -0.13]); R = 0.22
    A = np.array([-0.32, 0.62])
    ax.plot([0, -0.52], [0, 1.0], color=TINTA, lw=3.0, solid_capstyle="round", zorder=2)
    ax.add_patch(Rectangle((-0.12, -0.38), 2.86, 0.48, fc="#f1f0ec", ec=TINTA, lw=1.0, zorder=1))
    ax.add_patch(Circle(D, R, fc="white", ec=TINTA, lw=1.1, zorder=3)); ax.add_patch(Circle(D, 0.035, color=TINTA, zorder=4))
    T = tangente(D, R, A, lado=-1)
    ax.plot([A[0], T[0]], [A[1], T[1]], color=AZUL, lw=1.5, zorder=3)
    a_ini = np.degrees(np.arctan2(T[1] - D[1], T[0] - D[0])); arco = np.radians(np.linspace(a_ini, 270, 40))
    ax.plot(D[0] + R*np.cos(arco), D[1] + R*np.sin(arco), color=AZUL, lw=1.5, zorder=3)
    yb = D[1] - R
    ax.plot([D[0], 1.85], [yb, yb], color=AZUL, lw=1.5, zorder=3)
    mola(ax, (1.85, yb), (0.55, yb), n=8, amp=0.05)
    ax.plot([0.55, 0.42], [yb, yb], color=TINTA, lw=1.3); ax.plot([0.42, 0.42], [yb - 0.06, yb + 0.06], color=TINTA, lw=1.8)
    H = perp(ax, O, A, T)
    seta(ax, T, T + 0.6*(A - T)/np.hypot(*(A - T)), cor=LARANJA, lw=1.8, ms=10, z=8)
    ax.text(T[0] - 0.55, T[1] + 0.13, "$F$", color=LARANJA, fontsize=9)
    ax.text(H[0] + 0.07, (O[1] + H[1])/2, "$m$", color=TINTA_2, fontsize=8.5)
    pivo(ax, O, r=0.06); ax.add_patch(Circle(A, 0.04, color=AZUL, zorder=6))
    ax.text(A[0] - 0.08, A[1] + 0.02, "A", fontsize=7.5, ha="right", color=TINTA)
    ax.text(0.1, -0.24, "O", fontsize=7.5, ha="left", color=TINTA)
    ax.text(T[0] + 0.02, T[1] + 0.12, "T", fontsize=7.5, color=TINTA)
    ax.text(D[0], D[1] - 0.48, "tambor (183)", fontsize=fs, ha="center", color=TINTA)
    ax.text(1.2, yb - 0.32, "mola (180)", fontsize=fs, ha="center", color=LARANJA)
    ax.text(1.15, 0.58, "cabo (182)", fontsize=fs, ha="center", color=AZUL)
    ax.text(-0.45, 1.12, "elo proximal (150)", fontsize=fs, ha="left", color=TINTA)
    ax.text(1.3, -0.98, "elo distal (152), paralelo ao braço", fontsize=fs, ha="center", color=TINTA_2)
    torque(ax, O, 0.42, 135, 235, rotulo="−τ", pos=(-0.66, -0.05))
    # ---------- (b) exoesqueleto 2: elástico e alavanca
    ax = painel(1)
    O = np.array([0.45, 0.8]); P = O + np.array([-0.62, 0.32]); A = O + np.array([-0.55, -2.0]); C78 = O + np.array([0.0, -0.16])
    ax.plot([O[0], O[0] - 0.68], [O[1], O[1] - 2.35], color=TINTA, lw=3.0, solid_capstyle="round", zorder=2)
    ax.add_patch(Rectangle((O[0] - 1.05, O[1] - 2.52), 0.75, 0.15, fc="#f1f0ec", ec=TINTA, lw=1.0, zorder=1))
    ax.plot([O[0], 2.95], [O[1], O[1]], color=TINTA, lw=3.2, solid_capstyle="round", zorder=2)
    ax.plot([O[0], P[0]], [O[1], P[1]], color=TINTA, lw=2.2, solid_capstyle="round", zorder=3)
    mola(ax, A, P, n=10, amp=0.055)
    H = perp(ax, O, A, P)
    seta(ax, P, P + 0.6*(A - P)/np.hypot(*(A - P)), cor=LARANJA, lw=1.8, ms=10, z=8)
    ax.text(P[0] - 0.28, P[1] - 0.62, "$F$", color=LARANJA, fontsize=9)
    ax.add_patch(Circle(C78, 0.055, fc=AZUL, ec="white", lw=0.8, zorder=7))
    pivo(ax, O, r=0.06); ax.add_patch(Circle(P, 0.04, color=TINTA, zorder=6)); ax.add_patch(Circle(A, 0.04, color=AZUL, zorder=6))
    ax.text(P[0] - 0.08, P[1] + 0.06, "P", fontsize=7.5, ha="right", color=TINTA)
    ax.text(A[0] + 0.1, A[1], "A", fontsize=7.5, color=TINTA, va="center")
    ax.text(O[0] + 0.1, O[1] + 0.1, "O", fontsize=7.5, color=TINTA)
    ax.text(C78[0] + 0.1, C78[1] - 0.12, "78", fontsize=fs, color=AZUL)
    ax.text((O[0] + H[0])/2, H[1] - 0.24, "$m$", color=TINTA_2, fontsize=8.5, ha="center")
    ax.text(P[0] - 0.12, -0.35, "elástico\n(26)", fontsize=fs, color=LARANJA, ha="right")
    ax.text(O[0] - 0.15, -0.6, "barra (18)", fontsize=fs, color=TINTA, ha="left")
    ax.text(O[0] - 0.67, O[1] - 2.72, "cinto pélvico (16)", fontsize=fs, ha="center", color=TINTA_2)
    ax.text(1.85, O[1] - 0.25, "elemento\ndistanciador (8)", fontsize=fs, ha="center", color=TINTA_2, va="top")
    torque(ax, O, 0.5, 10, 80, rotulo="τ", pos=(O[0] + 0.62, O[1] + 0.48))
    # ---------- (c) exoesqueleto 3: mola, came e cabo de ancoragem (posições do modelo em Θ = 0)
    ax = painel(2)
    s = 1/42.0; O = np.array([-0.5, -0.85])
    A = O + np.array([34.0, 62.0])*s; D = O + np.array([80.9, 40.8])*s; R = 26.443*s; rc = 32.08*s
    P632 = D + 1.3*np.array([np.cos(np.radians(5.2)), np.sin(np.radians(5.2))]); r630 = 0.09
    ax.add_patch(Rectangle((O[0] - 0.08, O[1] - 0.09), 3.5, 0.16, fc="#f1f0ec", ec=TINTA, lw=1.0, zorder=1))
    ax.plot([O[0], D[0]], [O[1], D[1]], color=TINTA, lw=2.0, zorder=2)
    ax.plot([A[0] - 0.16, A[0] + 0.16], [A[1] + 0.05, A[1] + 0.05], color=TINTA, lw=2.2)
    ax.add_patch(Circle(D, rc, fc="#fdf1ea", ec=LARANJA, lw=1.0, ls=(0, (3, 2)), zorder=2))
    ax.add_patch(Circle(D, R, fc="white", ec=TINTA, lw=1.1, zorder=3)); ax.add_patch(Circle(D, 0.035, color=TINTA, zorder=4))
    T = tangente(D, R, A, lado=+1)
    ax.plot([A[0], T[0]], [A[1], T[1]], color=AZUL, lw=1.5, zorder=4)
    H = perp(ax, O, A, T)
    seta(ax, T, T + 0.5*(A - T)/np.hypot(*(A - T)), cor=AZUL, lw=1.8, ms=10, z=8)
    ax.text(T[0] - 0.57, T[1] + 0.22, "$F_a$", color=AZUL, fontsize=8.5)
    Tc = D + rc*np.array([0.0, -1.0]); Pb = P632 + np.array([0, -r630]); Pt = P632 + np.array([0, r630])
    ax.plot([Tc[0], Pb[0]], [Tc[1], Pb[1]], color=LARANJA, lw=1.1, zorder=3)
    ax.add_patch(Circle(P632, r630, fc="white", ec=TINTA, lw=1.0, zorder=4))
    mola(ax, Pt, (D[0] + 0.55, Pt[1] + 0.02), n=7, amp=0.045)
    ax.plot([D[0] + 0.55, D[0] + 0.45], [Pt[1] + 0.02, Pt[1] + 0.02], color=TINTA, lw=1.3)
    ax.plot([D[0] + 0.45, D[0] + 0.45], [Pt[1] - 0.04, Pt[1] + 0.08], color=TINTA, lw=1.8)
    seta(ax, Tc + np.array([0.05, 0.0]), Tc + np.array([0.48, 0.02]), cor=LARANJA, lw=1.5, ms=8, z=8)
    ax.text(Tc[0] + 0.52, Tc[1] + 0.05, "$F_s$", color=LARANJA, fontsize=8.5)
    pivo(ax, O, r=0.06); ax.add_patch(Circle(A, 0.04, color=AZUL, zorder=6))
    ax.text(A[0] - 0.2, A[1] + 0.1, "A", fontsize=7.5, ha="right", color=TINTA)
    ax.text(O[0] + 0.02, O[1] - 0.25, "O", fontsize=7.5, ha="center", color=TINTA, va="center")
    ax.text(D[0] + 0.05, D[1] - 0.12, "D", fontsize=7.5, color=TINTA)
    ax.text(D[0] - 0.42, D[1] + rc + 0.06, "came (570)", fontsize=fs, ha="center", color=LARANJA)
    ax.text(P632[0], P632[1] - 0.3, "630", fontsize=fs, ha="center", color=TINTA)
    ax.text(P632[0] - 0.14, Pt[1] + 0.2, "mola (636)", fontsize=fs, ha="center", color=LARANJA)
    ax.text(A[0] - 0.1, A[1] - 0.42, "cabo\n560", fontsize=fs, ha="right", color=AZUL)
    ax.text((O[0] + H[0])/2 - 0.3, (O[1] + H[1])/2 + 0.05, "$m_a$", color=TINTA_2, fontsize=8.5)
    ax.text(1.35, O[1] - 0.3, "chassi (580) e apoio de braço (600)", fontsize=fs, ha="center", color=TINTA_2)
    torque(ax, O, 0.36, 110, 215, rotulo="τ", pos=(O[0] - 0.5, O[1] + 0.3))
    ax.text(D[0], D[1] - 0.37, "primária\n(564)", fontsize=fs - 0.6, ha="center", va="center", color=TINTA_2, zorder=6, linespacing=1.0)
    ax.text(2.98, -0.36, "cabo 634", fontsize=fs, ha="right", color=LARANJA)
    ang = np.radians(np.linspace(80, 38, 40)); rg = rc + 0.17
    xs, ys = D[0] + rg*np.cos(ang), D[1] + rg*np.sin(ang)
    ax.plot(xs[:-3], ys[:-3], color=TINTA_2, lw=1.1, zorder=7)
    seta(ax, (xs[-4], ys[-4]), (xs[-1], ys[-1]), cor=TINTA_2, lw=1.1, ms=7, z=7)
    ax.text(D[0] + (rg + 0.14)*np.cos(np.radians(70)), D[1] + (rg + 0.14)*np.sin(np.radians(70)), "braço desce",
            fontsize=fs - 0.4, ha="left", va="center", color=TINTA_2)
    # ---------- cadeias de transmissão
    cad = [[("origem da força", "mola (180), $F = K\\delta$", LARANJA),
            ("transmissão", "cabo (182) sobre o tambor (183)", AZUL),
            ("braço de momento", "$m$, limitado a $|OA|$ = 22,919 mm", TINTA),
            ("torque no ombro", "$-\\tau = Fm/1000$, no elo distal", VERDE)],
           [("origem da força", "elástico (26), $F = K\\delta$", LARANJA),
            ("transmissão", "trecho de A a P; abaixo de 24,55°,\napoiado no elemento 78", AZUL),
            ("braço de momento", "$m_I = e\\,\\sin(q-\\psi)$, até $e$ = 34,785 mm", TINTA),
            ("torque no ombro", "$\\tau = Fm/1000$, na alavanca", VERDE)],
           [("origem da força", "mola (636), $F_s = k(x_0 + \\Delta x)$", LARANJA),
            ("transmissão", "came ($r$) e polia primária ($R$):\n$F_a = F_s\\, r/R$", AZUL),
            ("braço de momento", "$m_a = C_1\\sin(\\gamma-\\theta)$, até $C_1$ = 70,711 mm", TINTA),
            ("torque no ombro", "$\\tau = F_a m_a/1000$, no chassi (580)", VERDE)]]
    for k, etapas in enumerate(cad):
        ax = fig.add_subplot(gs[1, k]); ax.set_axis_off(); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
        n = len(etapas); hb = 0.205; gap = (1 - n*hb)/(n + 0.3)
        for j, (rot, txt, cor) in enumerate(etapas):
            y = 1 - (j + 1)*(hb + gap) + gap*0.5
            ax.add_patch(FancyBboxPatch((0.03, y), 0.94, hb, boxstyle="round,pad=0.008,rounding_size=0.025", fc="white", ec=cor, lw=1.0))
            ax.text(0.06, y + hb - 0.028, rot, fontsize=6.0, color=cor, va="top", fontweight="bold")
            ax.text(0.5, y + hb*0.36, txt, fontsize=6.6, color=TINTA, ha="center", va="center", linespacing=1.15)
            if j < n - 1:
                seta(ax, (0.5, y - 0.004), (0.5, y - gap + 0.008), cor=TINTA_2, lw=1.0, ms=7)
    salvar(fig, "fig_principio.png")

if __name__ == "__main__":
    f_principio()
