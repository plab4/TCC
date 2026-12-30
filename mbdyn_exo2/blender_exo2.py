"""Monta no Blender o movimento do exo 2 calculado pelo MBDyn.

Uso: Blender > aba Scripting > Open (este arquivo) > Run Script.
Ou, no terminal: blender --python blender_exo2.py

Precisa do .mov, do .log e do .out da mesma simulacao, na mesma pasta. Sem
nada escrito em ARQUIVO, procura exo_2_completo.mov ao lado deste script.

O que vem do MBDyn: posicao e angulo de cada corpo, em todos os quadros, e os
comprimentos dos segmentos, a alavanca, a ancoragem A, o pino P e o elemento 78.
O que e so desenho: espessuras, boneco, cinto, bracadeira e articulacao 22.

Posicao no corpo, por indicacao do autor: os bracos sobem no plano das costas
(abducao), a barra 18 fica rente as costas e a articulacao 20 fica atras do
ombro, com o eixo passando pelo centro dele. O modelo do MBDyn e plano e
vertical, com um braco so; o lado esquerdo e o espelho do direito.

Pecas do CAD: se houver uma pasta pecas_cad ao lado do .mov com barra_18.stl,
barra_ancoragem.stl, elemento_8.stl, capa_a.stl e capa_b.stl (em mm, na posicao
em que estao no Fusion), elas entram no lugar do exo esquematico. O elastico, o
pino P e o elemento 78 nao estao no CAD e continuam desenhados pelo script. As
capas acompanham o elastico; o MBDyn nao tem a massa delas.
"""
import math
import re
import struct
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

ARQUIVO = ""           # ex.: r"\\wsl.localhost\Ubuntu\home\USUARIO\modelos\exo_2_completo.mov"
FPS = 25
COSTAS = 0.070         # m, do centro do ombro a superficie das costas (desenho)
AFASTAMENTO = 0.088    # m, do centro do ombro ao plano medio do exo (desenho)
MEIA_LARGURA = 0.20    # m, da coluna ao centro do ombro, pela Figura 18 da EP
OPACIDADE_CAD = {"elemento_8": 0.45}    # 1 = solido; as demais sao solidas
CENA = "Exo 2 MBDyn"

# pose do CAD, dos mesmos parametros do TCC (torque_model_ottobock.py)
O_CAD = (31.023, 123.596)     # mm, eixo da articulacao 20 no Fusion
Z_CAD = 4.2                   # mm, plano medio das pecas
BRACO_CAD = 7.962             # graus, braco acima da horizontal no Fusion
FIXAS = ("barra_18", "barra_ancoragem")
CAPAS = ("capa_a", "capa_b")   # giram em torno de A, alinhadas ao elastico
COR_CAD = {"barra_18": "barra", "barra_ancoragem": "barra",
           "elemento_8": "exo", "capa_a": "capa", "capa_b": "capa"}

NOS = {"BRACO": 2, "ANTEBRACO": 3, "MAO": 4, "EXO": 5}
NO_A, NO_P, NO_78 = 11, 12, 13
CORES = {"pele": (0.80, 0.58, 0.45), "tronco": (0.62, 0.65, 0.70),
         "exo": (0.03, 0.19, 0.65), "barra": (0.20, 0.22, 0.25),
         "elastico": (0.85, 0.14, 0.03), "escuro": (0.02, 0.02, 0.02),
         "capa": (0.035, 0.045, 0.065), "cinto": (0.10, 0.11, 0.13)}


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

    def material(self, nome, opacidade=1.0):
        chave = nome, opacidade
        if chave not in self.materiais:
            m = bpy.data.materials.new(f"exo2_{nome}")
            if m.node_tree is None:
                m.use_nodes = True
            cor = (*CORES[nome], 1)
            m.diffuse_color = (*CORES[nome], opacidade)
            if opacidade < 1 and hasattr(m, "surface_render_method"):
                m.surface_render_method = "BLENDED"      # EEVEE
            for no in m.node_tree.nodes:
                if no.type == "BSDF_PRINCIPLED":
                    no.inputs["Base Color"].default_value = cor
                    no.inputs["Roughness"].default_value = 0.55
                    no.inputs["Alpha"].default_value = opacidade
            self.materiais[chave] = m
        return self.materiais[chave]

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

    def secoes(self, nome, cor, pai, niveis, n=48):
        """Volume por secoes horizontais (y, meia largura, frente, costas).

        A metade de tras tem expoente 5, quase plana, e a da frente 2,5.
        """
        def criar(bm):
            aneis = []
            for y, a, frente, costas in niveis:
                b, zc, anel = (costas + frente)/2, (costas - frente)/2, []
                for k in range(n):
                    g = 2*math.pi*k/n
                    c, s = math.cos(g), math.sin(g)
                    e = 2/(5.0 if s > 0 else 2.5)
                    anel.append(bm.verts.new((
                        a*math.copysign(abs(c)**e, c), y,
                        zc + b*math.copysign(abs(s)**e, s))))
                aneis.append(anel)
            for u, v in zip(aneis, aneis[1:]):
                for k in range(n):
                    bm.faces.new((u[k], u[(k + 1) % n], v[(k + 1) % n], v[k]))
            bm.faces.new(aneis[0])
            bm.faces.new(aneis[-1][::-1])
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return self.malha(nome, cor, pai, (0, 0, 0), criar)

    def esfera(self, nome, cor, pai, pos, r, escala=(1, 1, 1)):
        o = self.malha(nome, cor, pai, pos, lambda bm: bmesh.ops.create_uvsphere(
            bm, u_segments=40, v_segments=24, radius=r))
        o.scale = escala
        return o


def ler_stl(caminho):
    """Vertices unicos [mm] e triangulos de um STL binario."""
    b = caminho.read_bytes()
    n = struct.unpack("<I", b[80:84])[0]
    if len(b) != 84 + 50*n:
        raise RuntimeError(f"{caminho.name}: nao e um STL binario.")
    indice, faces = {}, []
    for k in range(n):
        c = struct.unpack_from("<9f", b, 96 + 50*k)
        f = [indice.setdefault(c[j:j + 3], len(indice)) for j in (0, 3, 6)]
        if len(set(f)) == 3:
            faces.append(f)
    return list(indice), faces


def pecas_cad(pasta):
    """{nome: caminho} das cinco pecas, ou {} para usar o exo esquematico."""
    pecas = {n: pasta/f"{n}.stl" for n in COR_CAD}
    faltam = [n for n, c in pecas.items() if not c.is_file()]
    if faltam and len(faltam) < len(pecas):
        raise RuntimeError("Faltam pecas em " + str(pasta) + ": "
                           + ", ".join(faltam))
    return {} if faltam else pecas


def montar_cad(d, p, raiz, corpo_exo, pecas):
    """Poe cada peca no referencial em que ela se move e devolve as capas.

    As capas ficam num corpo proprio, com origem na ancoragem A, que gira com o
    trecho do elastico que sai de A. Na pose do CAD esse giro e nulo.
    """
    giro = math.radians(-BRACO_CAD)       # leva o eixo do braco do CAD a +x
    c, s = math.cos(giro), math.sin(giro)
    q = math.radians(BRACO_CAD)
    ap = Vector((math.cos(q)*p["X_P"] - math.sin(q)*p["Y_P"] - p["X_A"],
                 math.sin(q)*p["X_P"] + math.cos(q)*p["Y_P"] - p["Y_A"]))
    capas = d.objeto("corpo_CAPAS", None, raiz, (p["X_A"], p["Y_A"], 0))
    capas.empty_display_size = 0.05
    capas["direcao_no_cad"] = math.atan2(ap.y, ap.x)
    for nome, caminho in pecas.items():
        verts, faces = ler_stl(caminho)
        pts = [((x - O_CAD[0])/1e3, (y - O_CAD[1])/1e3,
                (zz - Z_CAD)/1e3 + AFASTAMENTO) for x, y, zz in verts]
        if nome in CAPAS:
            pts = [(x - p["X_A"], y - p["Y_A"], zz) for x, y, zz in pts]
        elif nome not in FIXAS:
            pts = [(c*x - s*y - p["XG_EXO"], s*x + c*y - p["YG_EXO"], zz)
                   for x, y, zz in pts]
        me = bpy.data.meshes.new(f"cad_{nome}")
        me.from_pydata(pts, [], faces)
        for f in me.polygons:
            f.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(30))
        me.materials.append(d.material(COR_CAD[nome],
                                       OPACIDADE_CAD.get(nome, 1.0)))
        d.objeto(f"cad_{nome}", me, raiz if nome in FIXAS else
                 capas if nome in CAPAS else corpo_exo)
    return capas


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


def boneco(d, raiz):
    """Tronco, cabeca e cinto: so ilustracao, com as costas planas."""
    c = COSTAS
    d.secoes("tronco", "tronco", raiz, (
        (-0.52, 0.100, 0.060, c - 0.030), (-0.50, 0.140, 0.095, c - 0.008),
        (-0.44, 0.170, 0.115, c), (-0.36, 0.175, 0.112, c),
        (-0.27, 0.180, 0.110, c), (-0.14, 0.184, 0.125, c),
        (-0.05, 0.180, 0.118, c), (0.00, 0.168, 0.100, c - 0.003),
        (0.045, 0.128, 0.075, c - 0.012), (0.080, 0.078, 0.058, c - 0.022),
        (0.105, 0.052, 0.050, c - 0.028), (0.19, 0.048, 0.052, c - 0.030)))
    d.secoes("cinto_16", "cinto", raiz, (
        (-0.440, 0.177, 0.121, c + 0.005), (-0.385, 0.181, 0.118, c + 0.005)))
    d.esfera("cabeca", "tronco", raiz, (0, 0.265, -0.015), 0.115,
             (0.80, 1.08, 0.95))


def montar(d, p, pecas, lado):
    """Um braco com o exo. x do modelo: para fora do corpo; z: para tras."""
    raiz = d.objeto(f"exo2_raiz_{lado}", None)
    # no MBDyn, y e a vertical; no Blender, z. A raiz faz a conversao.
    raiz.rotation_euler = (math.pi/2, 0, 0)
    raiz.location = (MEIA_LARGURA if lado == "D" else -MEIA_LARGURA, 0, 0)
    raiz.scale = (1 if lado == "D" else -1, 1, 1)
    z = AFASTAMENTO
    corpos = {}
    for nome in NOS:
        corpos[nome] = c = d.objeto(f"corpo_{nome}_{lado}", None, raiz)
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
    capas = None
    if pecas:
        capas = montar_cad(d, p, raiz, e, pecas)
        d.tubo("pino_P", "escuro", e, no_exo(*pino, -0.019),
               no_exo(*pino, 0.019), 0.002)
        d.tubo("elemento_78", "escuro", e, no_exo(*el78, -0.019),
               no_exo(*el78, 0.019), 0.0025)
    else:
        esquema(d, p, raiz, e, no_exo, pino, el78)

    # so desenho: bracadeira no braco, ligacao com o elemento 8, articulacao 22
    d.tubo("bracadeira_12", "cinto", e, no_exo(0.145, 0, -z), no_exo(0.195, 0, -z),
           0.0455, 0.0435)
    d.tubo("bracadeira_ligacao", "cinto", e, no_exo(0.17, 0.022, -z + 0.035),
           no_exo(0.17, 0.030, -0.012), 0.012)
    d.esfera("articulacao_22", "barra", raiz, (-0.060, -0.398, z), 0.012)

    # elastico: dois trechos de comprimento unitario, esticados a cada quadro
    trechos = []
    for k in (1, 2):
        t = d.malha(f"elastico_{k}_{lado}", "elastico", raiz, (0, 0, 0),
                    lambda bm: bmesh.ops.create_cone(
                        bm, cap_ends=True, segments=20, radius1=0.0035,
                        radius2=0.0035, depth=1.0))
        for v in t.data.vertices:            # eixo z -> eixo x, de 0 a 1
            x, y, zz = v.co
            v.co = (zz + 0.5, y, -x)
        trechos.append(t)
    return corpos, trechos, capas


def esquema(d, p, raiz, e, no_exo, pino, el78):
    """Exo so com os pontos do modelo, sem pecas do CAD."""
    z = AFASTAMENTO
    d.tubo("alavanca", "exo", e, no_exo(0, 0), no_exo(*pino), 0.006)
    d.tubo("pino_P", "exo", e, no_exo(*pino, -0.008), no_exo(*pino, 0.02), 0.004)
    d.tubo("elemento_78", "escuro", e, no_exo(*el78, 0), no_exo(*el78, 0.022),
           0.0035)
    d.tubo("elemento_8", "exo", e, no_exo(0, 0), no_exo(0.17, 0.030), 0.008)
    d.tubo("articulacao_20", "exo", e, no_exo(0, 0, -0.012), no_exo(0, 0, 0.010),
           0.013)

    # barra 18 fixa no tronco: passa por O e pela ancoragem A
    a = Vector((p["X_A"], p["Y_A"], z))
    o = Vector((0, 0, z))
    d.tubo("barra_18", "barra", raiz, o - Vector((0, 0, 0.012)),
           o + 1.18*(a - o) - Vector((0, 0, 0.012)), 0.007)
    d.tubo("ancoragem_A", "barra", raiz, a - Vector((0, 0, 0.016)),
           a + Vector((0, 0, 0.018)), 0.006)


def animar(cena, p, dt, nos, corpos, trechos, capas, dz):
    ultimo = math.floor((len(nos[NOS["BRACO"]]) - 1)*dt*FPS + 1e-6)
    cena.render.fps, cena.render.fps_base = FPS, 1.0
    cena.frame_start, cena.frame_end = 0, ultimo
    zf = AFASTAMENTO + dz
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
        if capas:
            capas.rotation_euler = (0, 0, math.atan2(m.y - pa.y, m.x - pa.x)
                                    - capas["direcao_no_cad"])
            capas.keyframe_insert("rotation_euler", frame=q)
        contato_em.append(contato)
    return ultimo, contato_em


def filmagem(cena, mov):
    # para gravar outra vista: selecionar a camera e View > Cameras > Set Active
    m = MEIA_LARGURA
    for nome, onde, alvo, lente in (
            ("exo2_camera_lado", (4.0, 0.0, -0.05), (0, 0.0, -0.05), None),
            ("exo2_camera_detalhe", (m + 0.08, -1.15, 0.02),
             (m - 0.010, -0.08, -0.075), 82),
            ("exo2_camera", (0.60, -3.65, 0.40), (0, 0, 0.03), 68)):
        cam = bpy.data.objects.new(nome, bpy.data.cameras.new(nome))
        cena.collection.objects.link(cam)
        cam.location, alvo = onde, Vector(alvo)
        cam.rotation_euler = (alvo - Vector(onde)).to_track_quat(
            "-Z", "Y").to_euler()
        cam.data.clip_start = 0.01
        if lente:
            cam.data.lens = lente
        else:                                    # perfil, sem perspectiva
            cam.data.type, cam.data.ortho_scale = "ORTHO", 1.3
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
    pecas = pecas_cad(mov.parent/"pecas_cad")
    d = Desenho(cena)
    corpo = d.objeto("exo2_corpo", None)
    corpo.rotation_euler = (math.pi/2, 0, 0)
    boneco(d, corpo)
    for lado in "DE":
        corpos, trechos, capas = montar(d, p, pecas, lado)
        # no CAD o elastico corre no plano medio; no esquema, atras da barra
        ultimo, contato = animar(cena, p, dt, nos, corpos, trechos, capas,
                                 0.0 if pecas else 0.014)
    filmagem(cena, mov)
    if bpy.context.window:                           # com a janela aberta
        bpy.context.window.scene = cena
        for area in bpy.context.window.screen.areas:
            if area.type == "VIEW_3D":
                area.spaces[0].region_3d.view_perspective = "CAMERA"
                area.spaces[0].shading.type = "MATERIAL"
    cena.view_layers[0].update()       # sem janela, o 4.2 so anima depois disto
    cena.frame_set(0)
    print(f"Exo 2 ({'pecas do CAD' if pecas else 'esquematico'}): {mov.name}, {ultimo + 1} quadros a {FPS} por segundo "
          f"({ultimo/FPS:.2f} s); elastico encostado no 78 em "
          f"{sum(contato)} quadros.")
    return cena


if __name__ == "__main__":
    main()
