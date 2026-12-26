"""Elevacao do braco no MBDyn: torque exigido do ombro com e sem o exo 2.

    python elevacao.py --mbdyn CAMINHO [--theta 90] [--duracoes 1 2 4]

Movimento imposto (hipotese): sobe de 0 a --theta em T, espera 1 s e desce em
T. Roda no MBDyn os dois casos para cada T e confere cada instante, do inicio
ao fim do movimento, com
tau_ombro = I*theta'' - tau_elastico - tau_peso, calculado a parte com
torque_model_ottobock.py e as derivadas analiticas do movimento.

Sinal: positivo quando o ombro precisa levantar o braco; negativo quando
precisa empurra-lo para baixo.
"""
import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

import gerar_parametros as gp
import validar as v
from gerar_parametros import m

AQUI = Path(__file__).resolve().parent
PASSO = 2.5e-4                # s, igual ao time step dos .mbd
ESPERA = 1.0                # s
PARTIDA = 0.2               # s, braco parado; igual a T_PARTIDA
CASOS = {"sem": "elevacao_sem_exo", "com": "elevacao_com_exo"}
# criterios fixados antes de rodar
TOL_TORQUE = 0.01           # N.m, cerca de 0,1 % do pico do peso
TOL_THETA = 1e-6            # graus
TOL_TRABALHO = 0.01         # J


def movimento(t, alvo, dur):
    """theta, omega e aceleracao [rad] do perfil imposto."""
    def perfil(tau):
        s = np.clip(tau/dur, 0, 1)
        return (s**3*(10 - 15*s + 6*s**2), 30*s**2*(1 - s)**2/dur,
                60*s*(1 - s)*(1 - 2*s)/dur**2)
    sobe, desce = perfil(t), perfil(t - dur - ESPERA)
    return [np.radians(alvo)*(a - b) for a, b in zip(sobe, desce)]


def torque_ombro_python(theta, acel, caso, p):
    """I*theta'' - tau_el - tau_g pelo modelo estatico e pelo conjunto."""
    conj, graus = gp.conjunto(), np.degrees(theta)
    c = conj["total" if caso == "com" else "humano"]
    peso = m.torque_peso(graus, c["massa_kg"], c["cg_raio_mm"],
                         c["cg_angulo_braco_grau"])
    tau = c["izz_o_kgm2"]*acel - peso
    return tau - v.referencia(graus, p)[0]["tau"] if caso == "com" else tau


def energia(theta, caso, p):
    """Energia potencial [J] do peso e, com o exo, do elastico."""
    conj = gp.conjunto()
    c = conj["total" if caso == "com" else "humano"]
    direcao = m.direcao_braco(np.degrees(theta))
    altura = c["cg_raio_mm"]/1e3*np.sin(
        direcao + np.radians(c["cg_angulo_braco_grau"]))
    e = c["massa_kg"]*m.GRAVIDADE*altura
    if caso == "com":
        x = v.referencia(np.degrees(theta), p)[0]["x"]/1e3
        e = e + 0.5*p["K_EL"]*x**2
    return e


def rodar(mbdyn, caso, alvo, dur, saida):
    nome = f"{CASOS[caso]}_T{dur:g}"
    ambiente = dict(os.environ, MBDYNVARS=(
        f"const real THETA_ALVO = {alvo!r}; const real T_MOV = {dur!r}; "
        f"const real T_ESPERA = {ESPERA!r};"))
    r = subprocess.run([mbdyn, "-f", f"{CASOS[caso]}.mbd", "-o",
                        str(saida/nome)], cwd=AQUI, env=ambiente,
                       capture_output=True, text=True, timeout=600)
    (saida/f"{nome}.txt").write_text(r.stdout + r.stderr)
    if r.returncode:
        raise SystemExit(f"MBDyn falhou em {nome}; ver {saida/nome}.txt")
    junta = v.ler_linhas(saida/f"{nome}.jnt", v.JT_OMBRO)
    # t = 0 no inicio do movimento; o trecho parado de partida, onde as
    # reacoes tem um transitorio numerico, fica fora da analise
    n0 = round(PARTIDA/PASSO)
    t = (np.arange(len(junta)) - n0)*PASSO
    if abs(t[-1] - (2*dur + ESPERA)) > 1.5*PASSO:
        raise SystemExit(f"{nome}: termina em {t[-1]:g} s")
    return t[n0:], junta[n0:, 18] + np.pi/2, -junta[n0:, 12]


def analisar(t, theta, tau, caso, alvo, dur, p):
    ref_th, om, ac = movimento(t, alvo, dur)
    ref = torque_ombro_python(ref_th, ac, caso, p)
    subida = t <= dur + PASSO/2
    pot = tau*om
    trab = float(np.trapezoid(pot[subida], t[subida]))
    de = energia(np.radians([0.0, float(alvo)]), caso, p)
    parado = (t > dur + 0.1) & (t < dur + ESPERA - 0.1)
    i = np.abs(tau).argmax()
    return {
        "dif_max_theta_graus": float(np.degrees(np.abs(theta - ref_th)).max()),
        "dif_max_torque_Nm": float(np.abs(tau - ref).max()),
        "torque_pico_Nm": float(tau[i]),
        "theta_no_pico_graus": float(np.degrees(theta[i])),
        "torque_sustentando_Nm": float(tau[parado].mean()),
        "torque_medio_absoluto_Nm": float(np.abs(tau).mean()),
        "torque_minimo_Nm": float(tau.min()),
        "theta_no_minimo_graus": float(np.degrees(theta[tau.argmin()])),
        "torque_braco_parado_0_graus_Nm": float(tau[0]),
        "trabalho_na_subida_J": trab,
        "trabalho_pela_energia_J": float(de[1] - de[0]),
    }


def figura(curvas, alvo, caminho):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter
    virgula = FuncFormatter(lambda x, _: f"{x:g}".replace(".", ",")
                            .replace("-", "\u2212"))
    tinta, tinta2, grade = "#191919", "#666666", "#e7e7e7"
    cor = {"sem": "#eb6834", "com": "#2a78d6"}
    nome = {"sem": "sem o exo", "com": "com o exo 2"}
    durs = sorted({d for _, d in curvas})
    fig, ax = plt.subplots(2, len(durs), figsize=(4.0*len(durs), 5.4),
                           sharey="row", sharex="col", squeeze=False,
                           height_ratios=(1, 2.4), constrained_layout=True)
    for j, d in enumerate(durs):
        t, th, _ = curvas["com", d]
        ax[0, j].plot(t, np.degrees(th), color=tinta2, lw=2)
        ax[0, j].set_title(f"subida em {d:g} s".replace(".", ","),
                           color=tinta, fontsize=11)
        for caso in ("sem", "com"):
            t, th, tau = curvas[caso, d]
            ax[1, j].plot(t, tau, color=cor[caso], lw=2, label=nome[caso],
                          solid_capstyle="round")
            # rotulo no meio do trecho em que o braco fica parado no alvo
            i = round((d + ESPERA/2)/PASSO)
            ax[1, j].annotate(f"{tau[i]:.2f}".replace(".", ","),
                              (t[i], tau[i]), xytext=(0, 6), ha="center",
                              textcoords="offset points", color=tinta,
                              fontsize=9)
        ax[1, j].axhline(0, color=tinta2, lw=0.8, zorder=1)
        ax[1, j].set_xlabel("tempo (s)", color=tinta2)
        ax[1, j].set_xlim(0, t[-1])
    ax[0, 0].set_ylabel("θ (graus)", color=tinta2)
    ax[0, 0].set_yticks(np.linspace(0, alvo, 4))
    ax[1, 0].set_ylabel("torque do ombro (N·m)", color=tinta2)
    topo = max(c[2].max() for c in curvas.values())
    ax[1, 0].set_ylim(top=topo*1.14)
    for a in ax.flat:
        a.grid(color=grade, lw=0.8)
        a.set_axisbelow(True)
        a.spines[["top", "right"]].set_visible(False)
        a.spines[["left", "bottom"]].set_color(grade)
        a.tick_params(colors=tinta2, length=0)
        a.xaxis.set_major_formatter(virgula)
        a.yaxis.set_major_formatter(virgula)
    alcas, rotulos = ax[1, 0].get_legend_handles_labels()
    fig.legend(alcas, rotulos, loc="outside upper center", ncol=2,
               frameon=False, labelcolor=tinta2)
    fig.savefig(caminho, dpi=200, facecolor="white")


def main():
    leitor = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    leitor.add_argument("--mbdyn", default=shutil.which("mbdyn"))
    leitor.add_argument("--theta", type=float, default=90.0, help="graus")
    leitor.add_argument("--duracoes", type=float, nargs="+",
                        default=[1.0, 2.0, 4.0], help="s")
    leitor.add_argument("--saida", type=Path, default=AQUI/"saida")
    a = leitor.parse_args()
    if not a.mbdyn:
        raise SystemExit("mbdyn nao encontrado: use --mbdyn CAMINHO")
    saida = a.saida.resolve()
    saida.mkdir(parents=True, exist_ok=True)
    p = v.ler_parametros()
    chaves = [(c, d) for d in a.duracoes for c in ("sem", "com")]
    with ThreadPoolExecutor(4) as ex:
        curvas = dict(zip(chaves, ex.map(
            lambda k: rodar(a.mbdyn, k[0], a.theta, k[1], saida), chaves)))
    linhas, ok = [], True
    for (caso, d), (t, th, tau) in curvas.items():
        r = analisar(t, th, tau, caso, a.theta, d, p)
        r["aprovado"] = (r["dif_max_torque_Nm"] < TOL_TORQUE
                         and r["dif_max_theta_graus"] < TOL_THETA
                         and abs(r["trabalho_na_subida_J"]
                                 - r["trabalho_pela_energia_J"]) < TOL_TRABALHO)
        ok &= r["aprovado"]
        linhas.append({"exo": caso, "duracao_s": d, "theta_alvo_graus": a.theta,
                       **r})
    figura(curvas, a.theta, saida/"elevacao.png")
    (saida/"elevacao.json").write_text(json.dumps(linhas, indent=1))
    with open(saida/"elevacao.csv", "w", newline="") as arq:
        w = csv.DictWriter(arq, linhas[0].keys())
        w.writeheader()
        w.writerows(linhas)
    for x in linhas:
        print(json.dumps(x, indent=1))
    print("APROVADO" if ok else "REPROVADO")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
