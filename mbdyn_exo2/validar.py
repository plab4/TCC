"""Validacao do exo 2 em MBDyn contra o modelo estatico em Python.

    python validar.py --so-entrada          nao precisa do MBDyn
    python validar.py [--mbdyn CAMINHO]     roda os tres casos e compara

Etapa 1 (entrada). Le parametros.set e recalcula o torque so com o que esta
nos arquivos .mbd (coordenadas de A, P e 78 e a lei do elastico), em SI. O
resultado precisa coincidir com torque_model_ottobock.py. Confere os dados,
nao a sintaxe nem o MBDyn.
Etapa 2 (varreduras). Torque da junta JT_OMBRO no MBDyn contra o modelo, para
cada angulo, sem e com gravidade; comprimento e forca do elastico; regime.
Etapa 3 (dinamica). Trajetoria do braco solto contra a integracao
independente de I*theta'' = tau_el + tau_g e conservacao da energia.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

import numpy as np

import gerar_parametros as gp
from gerar_parametros import m

AQUI = Path(__file__).resolve().parent
CASOS = ("varredura_elastico", "varredura_total", "dinamica_livre")
JT_OMBRO, EL_I, EL_II, NO_BRACO = 10, 31, 32, 2
PASSO_DIN = 5e-4            # s, igual ao time step de dinamica_livre.mbd
THETA0_DIN = 60.0           # graus, igual a THETA_INICIAL de dinamica_livre.mbd
# criterios de aceitacao, fixados antes de rodar o MBDyn
TOL_ENTRADA = 1e-9          # N.m
TOL_TORQUE = 1e-5           # N.m
TOL_L = 1e-8                # m
TOL_THETA = 0.05            # graus
TOL_ENERGIA = 1e-3          # fracao da amplitude da energia potencial


def ler_parametros():
    texto = (AQUI/"parametros.set").read_text(encoding="ascii")
    return {n: float(v) for n, v in
            re.findall(r"^set: const real (\w+) = (\S+);", texto, re.M)}


class ModeloEntrada:
    """O que os arquivos .mbd descrevem, escrito so com parametros.set."""

    def __init__(self, p):
        self.p = p
        self.a = np.array([p["X_A"], p["Y_A"]])
        nomes = ("BRACO", "ANTEBRACO", "MAO", "EXO")
        self.massas = [(p[f"M_{n}"], np.array([p[f"XG_{n}"], p[f"YG_{n}"]]),
                        p[f"J_{n}"]) for n in nomes]
        self.inercia = sum(j + mm*(r @ r) for mm, r, j in self.massas)

    @staticmethod
    def girar(v, theta):
        a = theta - np.pi/2
        return np.array([v[0]*np.cos(a) - v[1]*np.sin(a),
                         v[0]*np.sin(a) + v[1]*np.cos(a)])

    def elastico(self, theta):
        """(contato, l total, forca, torque) no angulo theta [rad]."""
        p = self.p
        rp = self.girar(np.array([p["X_P"], p["Y_P"]]), theta)
        rc = self.girar(np.array([p["X_C"], p["Y_C"]]), theta)
        ap, ac = (rp.T - self.a).T, (rc.T - self.a).T
        contato = ap[0]*ac[1] - ap[1]*ac[0] >= 0
        l1, l2 = np.hypot(*ap), np.hypot(*ac)
        l01, l02 = p["L_LIVRE"], p["L_LIVRE"] - p["D_78P"]
        f1 = np.maximum(p["K_EL"]*l01*(l1/l01 - 1), 0)
        f2 = np.maximum(p["K_EL"]*l02*(l2/l02 - 1), 0)
        t1 = -f1*(rp[0]*ap[1] - rp[1]*ap[0])/l1
        t2 = -f2*(rc[0]*ac[1] - rc[1]*ac[0])/l2
        return (contato, np.where(contato, l2 + p["D_78P"], l1),
                np.where(contato, f2, f1), np.where(contato, t2, t1))

    def peso(self, theta):
        return sum(-mm*self.p["G_ACEL"]*self.girar(r, theta)[0]
                   for mm, r, _ in self.massas)

    def energia(self, theta, omega):
        _, l, _, _ = self.elastico(theta)
        v = sum(mm*self.p["G_ACEL"]*self.girar(r, theta)[1]
                for mm, r, _ in self.massas)
        v = v + 0.5*self.p["K_EL"]*np.maximum(l - self.p["L_LIVRE"], 0)**2
        return 0.5*self.inercia*omega**2 + v, v

    def trajetoria(self, tempos):
        from scipy.integrate import solve_ivp
        sol = solve_ivp(
            lambda t, y: (y[1], float(self.elastico(y[0])[3] + self.peso(y[0]))
                          / self.inercia),
            (0, tempos[-1]), (np.radians(THETA0_DIN), 0.0), method="DOP853",
            t_eval=tempos, rtol=1e-11, atol=1e-12, max_step=5e-3)
        return sol.y


def referencia(theta_graus, p):
    """Torques do modelo estatico, com o mesmo s0 e K da entrada."""
    geo = gp.geometria()
    s0 = m.definir_s0("a", s0_fixo=p["L_LIVRE"]*1e3)
    r = m.calculate_torque_curve(p["K_EL"]/1e3, m.E_CAD, geo, s0, theta_graus)
    return r, m.torque_peso(theta_graus, *m.argumentos_peso(gp.conjunto()))


def etapa_entrada(mod):
    th = np.linspace(0, 180, 1801)
    ref, peso = referencia(th, mod.p)
    contato, l, f, t = mod.elastico(np.radians(th))
    total = gp.conjunto()["total"]
    return {
        "dif_max_torque_elastico_Nm": float(np.abs(t - ref["tau"]).max()),
        "dif_max_torque_peso_Nm":
            float(np.abs(mod.peso(np.radians(th)) - peso).max()),
        "dif_max_forca_N": float(np.abs(f - ref["force"]).max()),
        "dif_max_comprimento_mm": float(np.abs(l*1e3 - ref["s"]).max()),
        "angulos_com_regime_diferente": int((contato != ref["contato"]).sum()),
        "dif_inercia_kgm2": float(abs(mod.inercia - total["izz_o_kgm2"])),
    }


@lru_cache(maxsize=None)
def ler_tabelas(caminho):
    """Todas as linhas de um .jnt ou .mov, separadas pelo rotulo."""
    grupos = {}
    with open(caminho) as arq:
        for linha in arq:
            rotulo, _, resto = linha.strip().partition(" ")
            grupos.setdefault(rotulo, []).append(resto)
    return {r: np.hstack([np.full((len(x), 1), float(r)),
                          np.loadtxt(x, ndmin=2)]) for r, x in grupos.items()}


def ler_linhas(caminho, rotulo):
    """Linhas de um .jnt ou .mov com o rotulo dado, uma por passo."""
    # elemento que nunca ficou ativo: tabela vazia, larga o bastante para as
    # colunas usadas
    return ler_tabelas(caminho).get(str(rotulo), np.empty((0, 25)))


def rodar(mbdyn, caso, saida):
    r = subprocess.run([mbdyn, "-f", f"{caso}.mbd", "-o", str(saida/caso)],
                       cwd=AQUI, capture_output=True, text=True, timeout=600)
    (saida/f"{caso}.txt").write_text(r.stdout + r.stderr)
    if r.returncode:
        raise SystemExit(f"MBDyn falhou em {caso} (codigo {r.returncode}); "
                         f"ver {saida/caso}.txt")


def etapa_varredura(saida, caso, p, com_peso):
    junta = ler_linhas(saida/f"{caso}.jnt", JT_OMBRO)
    if len(junta) < 1801:
        raise SystemExit(f"{caso}: {len(junta)} passos lidos, esperados 1801")
    th = np.degrees(junta[:, 18]) + 90
    ref, peso = referencia(th, p)
    alvo = ref["tau"] + (peso if com_peso else 0)
    tau = junta[:, 12]
    r1, r2 = (ler_linhas(saida/f"{caso}.jnt", el) for el in (EL_I, EL_II))
    if len(r1) + len(r2) != len(junta):
        raise SystemExit(f"{caso}: os dois regimes nao cobrem todos os passos")
    # o elastico so escreve quando esta ativo: II abaixo de theta_t, I acima
    f = np.concatenate([r2[:, 1], r1[:, 1]])
    l = np.concatenate([r2[:, 13] + p["D_78P"], r1[:, 13]])
    return th, tau, alvo, {
        "passos": len(junta),
        "dif_max_torque_Nm": float(np.abs(tau - alvo).max()),
        "theta_dif_max_graus": float(th[np.abs(tau - alvo).argmax()]),
        "torque_max_mbdyn_Nm": float(tau.max()),
        "dif_max_forca_N": float(np.abs(f - ref["force"]).max()),
        "dif_max_comprimento_m": float(np.abs(l*1e3 - ref["s"]).max()/1e3),
        "passos_regime_II_mbdyn": len(r2),
        "passos_regime_II_modelo": int(ref["contato"].sum()),
    }


def etapa_dinamica(saida, mod):
    no = ler_linhas(saida/"dinamica_livre.mov", NO_BRACO)
    t = np.arange(len(no))*PASSO_DIN
    if abs(t[-1] - 5.0) > PASSO_DIN:
        raise SystemExit(f"dinamica: ultimo instante {t[-1]:g} s, esperado 5 s")
    th, om = np.radians(no[:, 6]) + np.pi/2, no[:, 12]
    ref = mod.trajetoria(t)
    e, v = mod.energia(th, om)
    return t, th, ref[0], {
        "passos": len(no),
        "dif_max_theta_graus": float(np.degrees(np.abs(th - ref[0]).max())),
        "desvio_max_energia_J": float(np.abs(e - e[0]).max()),
        "desvio_relativo_energia": float(np.abs(e - e[0]).max()/np.ptp(v)),
        "theta_min_graus": float(np.degrees(th.min())),
        "theta_max_graus": float(np.degrees(th.max())),
    }


def figura(varreduras, din, caminho):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, eixos = plt.subplots(1, 2, figsize=(11, 4.2), constrained_layout=True)
    for (th, tau, alvo), cor, nome in zip(varreduras, ("#2a78d6", "#eb6834"),
                                          ("elástico", "elástico + peso")):
        eixos[0].plot(th, alvo, color=cor, lw=1.2, label=f"Python, {nome}")
        eixos[0].plot(th[::75], tau[::75], "o", mfc="none", color=cor, ms=5,
                      label=f"MBDyn, {nome}")
    eixos[0].axhline(0, color="0.6", lw=0.6)
    eixos[0].set(xlabel="θ (graus)", ylabel="torque no ombro (N·m)",
                 title="Varredura estática", xlim=(0, 180), ylim=(-7.5, 7))
    t, th, ref = din
    eixos[1].plot(t, np.degrees(ref), color="#2a78d6", lw=1.2, label="Python")
    eixos[1].plot(t[::200], np.degrees(th[::200]), "o", mfc="none", ms=4,
                  color="#eb6834", label="MBDyn")
    eixos[1].set(xlabel="tempo (s)", ylabel="θ (graus)",
                 title="Braço solto em θ = 60°", xlim=(0, t[-1]))
    eixos[0].legend(frameon=False, fontsize=8, ncol=2, loc="upper center")
    eixos[1].set_ylim(-45, 80)
    eixos[1].legend(frameon=False, fontsize=8, ncol=2, loc="upper center")
    fig.savefig(caminho, dpi=200)


def main():
    leitor = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    leitor.add_argument("--so-entrada", action="store_true")
    leitor.add_argument("--mbdyn", default=shutil.which("mbdyn"))
    leitor.add_argument("--saida", type=Path, default=AQUI/"saida")
    a = leitor.parse_args()

    p = ler_parametros()
    mod = ModeloEntrada(p)
    ent = etapa_entrada(mod)
    ok = {"entrada": ent["dif_max_torque_elastico_Nm"] < TOL_ENTRADA
          and ent["dif_max_torque_peso_Nm"] < TOL_ENTRADA
          and ent["angulos_com_regime_diferente"] == 0
          and ent["dif_inercia_kgm2"] < 1e-12}
    rel = {"entrada": ent}
    if not a.so_entrada:
        if not a.mbdyn:
            raise SystemExit("mbdyn nao encontrado: use --mbdyn CAMINHO, ou "
                             "--so-entrada para conferir so os dados")
        a.saida = a.saida.resolve()
        a.saida.mkdir(parents=True, exist_ok=True)
        with ThreadPoolExecutor(3) as ex:
            list(ex.map(lambda c: rodar(a.mbdyn, c, a.saida), CASOS))
        curvas = []
        for caso, com_peso in (("varredura_elastico", False),
                               ("varredura_total", True)):
            *c, r = etapa_varredura(a.saida, caso, p, com_peso)
            curvas.append(c)
            rel[caso] = r
            ok[caso] = (r["dif_max_torque_Nm"] < TOL_TORQUE
                        and r["dif_max_comprimento_m"] < TOL_L
                        and r["passos_regime_II_mbdyn"]
                        == r["passos_regime_II_modelo"])
        *din, r = etapa_dinamica(a.saida, mod)
        rel["dinamica_livre"] = r
        ok["dinamica_livre"] = (r["dif_max_theta_graus"] < TOL_THETA
                                and r["desvio_relativo_energia"] < TOL_ENERGIA)
        figura(curvas, din, a.saida/"validacao.png")
        rel["aprovado"] = ok
        (a.saida/"validacao.json").write_text(json.dumps(rel, indent=1))
    print(json.dumps(rel, indent=1, ensure_ascii=False))
    for nome, passou in ok.items():
        print(f"{nome}: {'APROVADO' if passou else 'REPROVADO'}")
    return 0 if all(ok.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
