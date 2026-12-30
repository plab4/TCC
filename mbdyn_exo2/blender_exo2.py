"""Monta no Blender o movimento do exo 2 calculado pelo MBDyn.

Uso: Blender > aba Scripting > Open (este arquivo) > Run Script.
Ou, no terminal: blender --python blender_exo2.py

Precisa do .mov, do .log e do .out da mesma simulacao, na mesma pasta. Sem
nada escrito em ARQUIVO, procura exo_2_completo.mov ao lado deste script.

O que vem do MBDyn: posicao e angulo de cada corpo, em todos os quadros, e os
comprimentos dos segmentos, a alavanca, a ancoragem A, o pino P e o elemento 78.
O que e so desenho: espessuras, tronco, cabeca, bracadeira, prolongamento da
barra 18 e o afastamento lateral do exo (no modelo, tudo esta no mesmo plano).

Para trocar o desenho por uma peca do CAD: importar o STL e torna-lo filho do
corpo (corpo_EXO, corpo_BRACO, ...). A origem de cada um e o centro de massa.
"""
import math
import re
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

ARQUIVO = ""           # ex.: r"\\wsl.localhost\Ubuntu\home\USUARIO\modelos\exo_2_completo.mov"
FPS = 25
AFASTAMENTO = 0.075    # m, so visual: exo ao lado do braco
CENA = "Exo 2 MBDyn"

NOS = {"BRACO": 2, "ANTEBRACO": 3, "MAO": 4, "EXO": 5}
NO_A, NO_P, NO_78 = 11, 12, 13
CORES = {"pele": (0.80, 0.58, 0.45), "tronco": (0.62, 0.65, 0.70),
         "exo": (0.03, 0.19, 0.65), "barra": (0.20, 0.22, 0.25),
         "elastico": (0.85, 0.14, 0.03), "escuro": (0.02, 0.02, 0.02)}


# ---------------------------------------------------------------- leitura
def achar_mov():
    if ARQUIVO:
        candidatos = [Path(ARQUIVO)]
    else:
        pastas = [Path(bpy.path.abspath(t.filepath)).parent
                  for t in bpy.data.texts if t.filepath]
        pastas += [Path(__file__).parent] if "__file__" in globals() else []
        candidatos = [p/"exo_2_completo.mov" for p in pastas]
    for c in candidatos:
        if c.is_file():
            return c
    raise RuntimeError("Nao achei o .mov em: " + "; ".join(map(str, candidatos))
                     + ". Escreva o caminho completo em ARQUIVO.")


def ler(mov):
    """Constantes do .log, passo de saida [s] e linhas do .mov por no."""
    log = mov.with_suffix(".log").read_text(errors="replace")
    p = {n: float(x) for n, x in re.findall(
        r"const real (\w+) = ([-+\d.eE]+)", log)}
    nos = {}
    with open(mov) as arq:
        for linha in arq:
            c = linha.split()
            nos.setdefault(int(c[0]), []).append(tuple(map(float, c[1:7])))
    fim = 0.0
    with open(mov.with_suffix(".out")) as arq:
        for linha in arq:
            if linha.startswith("Step "):
                fim = float(linha.split()[2])
    n = len(nos[NOS["BRACO"]])
    if n < 2 or fim <= 0:
        raise RuntimeError("A simulacao nao tem passos suficientes.")
    return p, fim/(n - 1), nos


def em(linhas, i):
    """Pose no passo fracionario i, por interpolacao linear."""
    k = min(int(i), len(linhas) - 2)
    f = i - k
    return [a + f*(b - a) for a, b in zip(linhas[k], linhas[k + 1])]


# ---------------------------------------------------------------- desenho
class Desenho:
    def __init__(self, cena):
        self.cena = cena
        self.materiais = {}

    def material(self, nome):
        if nome not in self.materiais:
            m = bpy.data.materials.new(f"exo2_{nome}")
            if m.node_tree is None:
                m.use_nodes = True
            cor = (*CORES[nome], 1)
            m.diffuse_color = cor
            for no in m.node_tree.nodes:
                if no.type == "BSDF_PRINCIPLED":
                    no.inputs["Base Color"].default_value = cor
                    no.inputs["Roughness"].default_value = 0.55
            self.materiais[nome] = m
        return self.materiais[nome]

    def objeto(self, nome, dado, pai=None, pos=(0, 0, 0)):
        o = bpy.data.objects.new(nome, dado)
        self.cena.collection.objects.link(o)
        o.parent, o.location = pai, pos
        return o

    def malha(self, nome, cor, pai, pos, criar):
        bm, me = bmesh.new(), bpy.data.meshes.new(nome)
        criar(bm)
        for f in bm.faces:
            f.smooth = len(f.verts) < 5      # tampas planas, lateral lisa
        bm.to_mesh(me)
        bm.free()
        me.materials.append(self.material(cor))
        return self.objeto(nome, me, pai, pos)

    def tubo(self, nome, cor, pai, a, b, r1, r2=None):
        """Cilindro ou cone de a ate b."""
        a, b = Vector(a), Vector(b)
        o = self.malha(nome, cor, pai, (a + b)/2, lambda bm: bmesh.ops.create_cone(
            bm, cap_ends=True, segments=40, radius1=r1,
            radius2=r1 if r2 is None else r2, depth=(b - a).length))
        o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
        return o

    def esfera(self, nome, cor, pai, pos, r, escala=(1, 1, 1)):
        o = self.malha(nome, cor, pai, pos, lambda bm: bmesh.ops.create_uvsphere(
            bm, u_segments=40, v_segments=24, radius=r))
        o.scale = escala
        return o


def limpar():
    """Apaga so o que uma execucao anterior deste script criou."""
    velha = bpy.data.scenes.get(CENA)
    if velha is None:
        return
    if len(bpy.data.scenes) == 1:
        bpy.data.scenes.new("Scene")
    for o in list(velha.collection.all_objects):
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.scenes.remove(velha)


def montar(d, p):
    # no MBDyn, y e a vertical; no Blender, z. A raiz faz a conversao.
    raiz = d.objeto("exo2_raiz", None)
    raiz.rotation_euler = (math.pi/2, 0, 0)
    z = AFASTAMENTO
    corpos = {}
    for nome in NOS:
        corpos[nome] = c = d.objeto(f"corpo_{nome}", None, raiz)
        c.empty_display_size = 0.05
        # euler123 do MBDyn = Rx Ry Rz, que no Blender e a ordem ZYX
        c.rotation_mode = "ZYX"

    # membro: cada segmento desenhado no referencial do seu centro de massa
    inicio = 0.0
    raios = {"BRACO": (0.046, 0.037), "ANTEBRACO": (0.037, 0.025)}
    for nome, (r1, r2) in raios.items():
        x0, x1 = inicio - p[f"XG_{nome}"], inicio + p[f"L_{nome}"] - p[f"XG_{nome}"]
        d.tubo(nome.lower(), "pele", corpos[nome], (x0, 0, 0), (x1, 0, 0), r1, r2)
        d.esfera(f"junta_{nome.lower()}", "pele", corpos[nome], (x0, 0, 0),
                 r1)
        inicio += p[f"L_{nome}"]
    meio = p["L_MAO"]/2
    d.esfera("mao", "pele", corpos["MAO"], (inicio + meio - p["XG_MAO"], 0, 0),
             meio, (1, 0.75, 0.42))
    d.esfera("junta_mao", "pele", corpos["MAO"], (inicio - p["XG_MAO"], 0, 0),
             0.026)

    # exo: pontos do modelo, no referencial do centro de massa do braco do exo
    def no_exo(x, y, dz=0.0):
        return (x - p["XG_EXO"], y - p["YG_EXO"], z + dz)
    e = corpos["EXO"]
    pino, el78 = (p["X_P"], p["Y_P"]), (p["X_C"], p["Y_C"])
    d.tubo("alavanca", "exo", e, no_exo(0, 0), no_exo(*pino), 0.006)
    d.tubo("pino_P", "exo", e, no_exo(*pino, -0.008), no_exo(*pino, 0.02), 0.004)
    d.tubo("elemento_78", "escuro", e, no_exo(*el78, 0), no_exo(*el78, 0.022),
           0.0035)
    d.tubo("elemento_8", "exo", e, no_exo(0, 0), no_exo(0.17, 0), 0.008)
    d.tubo("bracadeira_12", "exo", e, (0.145 - p["XG_EXO"], -p["YG_EXO"], 0),
           (0.185 - p["XG_EXO"], -p["YG_EXO"], 0), 0.049, 0.048)
    d.tubo("bracadeira_ligacao", "exo", e, no_exo(0.165, 0, -z + 0.03),
           no_exo(0.165, 0), 0.008)
    d.tubo("articulacao_20", "exo", e, no_exo(0, 0, -0.012), no_exo(0, 0, 0.010),
           0.013)

    # barra 18 fixa no tronco: passa por O e pela ancoragem A
    a = Vector((p["X_A"], p["Y_A"], z))
    o = Vector((0, 0, z))
    d.tubo("barra_18", "barra", raiz, o - Vector((0, 0, 0.012)),
           o + 1.25*(a - o) - Vector((0, 0, 0.012)), 0.007)
    d.tubo("ancoragem_A", "barra", raiz, a - Vector((0, 0, 0.016)),
           a + Vector((0, 0, 0.018)), 0.006)
    d.esfera("tronco", "tronco", raiz, (-0.02, -0.26, -0.20), 0.30,
             (0.40, 1.05, 0.56))
    d.tubo("pescoco", "tronco", raiz, (-0.01, 0.0, -0.20), (0.0, 0.14, -0.20),
           0.052)
    d.esfera("cabeca", "tronco", raiz, (0.015, 0.22, -0.20), 0.115,
             (0.90, 1.10, 0.78))

    # elastico: dois trechos de comprimento unitario, esticados a cada quadro
    trechos = []
    for k in (1, 2):
        t = d.malha(f"elastico_{k}", "elastico", raiz, (0, 0, 0),
                    lambda bm: bmesh.ops.create_cone(
                        bm, cap_ends=True, segments=20, radius1=0.0035,
                        radius2=0.0035, depth=1.0))
        for v in t.data.vertices:            # eixo z -> eixo x, de 0 a 1
            x, y, zz = v.co
            v.co = (zz + 0.5, y, -x)
        trechos.append(t)
    return corpos, trechos


def animar(cena, p, dt, nos, corpos, trechos):
    ultimo = math.floor((len(nos[NOS["BRACO"]]) - 1)*dt*FPS + 1e-6)
    cena.render.fps, cena.render.fps_base = FPS, 1.0
    cena.frame_start, cena.frame_end = 0, ultimo
    zf = AFASTAMENTO + 0.014
    contato_em = []
    for q in range(ultimo + 1):
        i = q/FPS/dt
        for nome, c in corpos.items():
            x, y, zz, a1, a2, a3 = em(nos[NOS[nome]], i)
            c.location = (x, y, zz)
            c.rotation_euler = tuple(map(math.radians, (a1, a2, a3)))
            c.keyframe_insert("location", frame=q)
            c.keyframe_insert("rotation_euler", frame=q)
        pa, pp, pc = (Vector(em(nos[n], i)[:2]) for n in (NO_A, NO_P, NO_78))
        ap, ac = pp - pa, pc - pa
        contato = ap.x*ac.y - ap.y*ac.x >= 0         # mesma regra do modelo
        # sem contato, o ponto medio fica sobre a reta A-P: nada salta na troca
        m = pc if contato else pa + ap*(1 - p["D_78P"]/ap.length)
        for t, (u, v) in zip(trechos, ((pa, m), (m, pp))):
            t.location = (u.x, u.y, zf)
            t.rotation_euler = (0, 0, math.atan2(v.y - u.y, v.x - u.x))
            t.scale = ((v - u).length, 1, 1)
            for canal in ("location", "rotation_euler", "scale"):
                t.keyframe_insert(canal, frame=q)
        contato_em.append(contato)
    return ultimo, contato_em


def filmagem(cena, mov):
    # para gravar o detalhe: selecionar a camera e View > Cameras > Set Active
    for nome, onde, alvo, lente in (
            ("exo2_camera_detalhe", (0.10, -0.95, 0.06), (-0.005, 0, -0.01), 105),
            ("exo2_camera", (0.95, -2.85, 0.40), (0.16, 0, 0.01), 70)):
        cam = bpy.data.objects.new(nome, bpy.data.cameras.new(nome))
        cena.collection.objects.link(cam)
        cam.location, alvo = onde, Vector(alvo)
        cam.rotation_euler = (alvo - Vector(onde)).to_track_quat(
            "-Z", "Y").to_euler()
        cam.data.lens, cam.data.clip_start = lente, 0.01
        cena.camera = cam
    for nome, forca, giro in (("sol", 2.2, (0.9, 0.1, 0.5)),
                              ("contraluz", 0.6, (1.1, 0.0, -1.1))):
        luz = bpy.data.lights.new(f"exo2_{nome}", "SUN")
        luz.energy, luz.angle = forca, 0.2
        o = bpy.data.objects.new(f"exo2_{nome}", luz)
        o.rotation_euler = giro
        cena.collection.objects.link(o)
    mundo = bpy.data.worlds.new("exo2_mundo")
    if mundo.node_tree is None:
        mundo.use_nodes = True
    for no in mundo.node_tree.nodes:
        if no.type == "BACKGROUND":
            no.inputs["Color"].default_value = (0.86, 0.89, 0.93, 1)
            no.inputs["Strength"].default_value = 0.55
    cena.world = mundo
    r = cena.render
    r.resolution_x = r.resolution_y = 1080
    motores = r.bl_rna.properties["engine"].enum_items.keys()
    for motor in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        if motor in motores:
            r.engine = motor
            break
    cena.view_settings.view_transform = "Standard"
    if hasattr(r.image_settings, "media_type"):      # Blender 5
        r.image_settings.media_type = "VIDEO"
    r.image_settings.file_format = "FFMPEG"
    r.ffmpeg.format, r.ffmpeg.codec = "MPEG4", "H264"
    r.ffmpeg.constant_rate_factor = "HIGH"
    r.filepath = str(mov.with_name(mov.stem + "_blender.mp4"))


def main():
    mov = achar_mov()
    p, dt, nos = ler(mov)
    limpar()
    cena = bpy.data.scenes.new(CENA)
    corpos, trechos = montar(Desenho(cena), p)
    ultimo, contato = animar(cena, p, dt, nos, corpos, trechos)
    filmagem(cena, mov)
    if bpy.context.window:                           # com a janela aberta
        bpy.context.window.scene = cena
        for area in bpy.context.window.screen.areas:
            if area.type == "VIEW_3D":
                area.spaces[0].region_3d.view_perspective = "CAMERA"
                area.spaces[0].shading.type = "MATERIAL"
    cena.view_layers[0].update()       # sem janela, o 4.2 so anima depois disto
    cena.frame_set(0)
    print(f"Exo 2: {mov.name}, {ultimo + 1} quadros a {FPS} por segundo "
          f"({ultimo/FPS:.2f} s); elastico encostado no 78 em "
          f"{sum(contato)} quadros.")
    return cena


if __name__ == "__main__":
    main()
