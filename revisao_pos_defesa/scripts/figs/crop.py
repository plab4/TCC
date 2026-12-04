"""Recortes dos desenhos das patentes (sem cabeçalho da folha), com rotação para leitura."""
import sys
import numpy as np
from PIL import Image, ImageOps
P = "/tmp/claude-0/-home-user-tcc/400527cf-3a55-5158-84c1-9355393251e1/scratchpad/visual/downloads/patentes/"
L = "/home/user/tcc/patentes/"
O = "/tmp/claude-0/-home-user-tcc/400527cf-3a55-5158-84c1-9355393251e1/scratchpad/visual/figs/crops/"

def carrega(arq, pagina_pdf=None, dpi=300):
    if pagina_pdf:
        import subprocess, tempfile, os
        tmp = tempfile.mkdtemp()
        subprocess.run(["pdftoppm", "-r", str(dpi), "-gray", "-f", str(pagina_pdf), "-l", str(pagina_pdf), "-png", arq, tmp + "/p"], check=True)
        f = [x for x in os.listdir(tmp) if x.endswith(".png")][0]
        return Image.open(tmp + "/" + f).convert("L")
    return Image.open(arq).convert("L")

def recorta(im, caixa=None, topo=0.0, base=1.0, esq=0.0, dir=1.0, rot=0, pad=20, limiar=200):
    w, h = im.size
    im = im.crop((int(esq*w), int(topo*h), int(dir*w), int(base*h)))
    if rot:
        im = im.rotate(rot, expand=True, fillcolor=255)
    a = np.asarray(im)
    ys, xs = np.where(a < limiar)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    im = im.crop((max(x0 - pad, 0), max(y0 - pad, 0), min(x1 + pad, im.size[0]), min(y1 + pad, im.size[1])))
    return im

jobs = {
 "us554_fig1":  (P + "img554/p-002.png", None, dict(topo=0.09)),
 "us554_fig4":  (P + "img554/p-005.png", None, dict(topo=0.09)),
 "us554_fig42": (P + "img554/p-043.png", None, dict(topo=0.09, rot=-90)),
 "us554_fig43": (P + "img554/p-044.png", None, dict(topo=0.09, rot=-90)),
 "us554_fig56": (P + "img554/p-057.png", None, dict(topo=0.09, rot=-90)),
 "us374_fig13b": (P + "img374/p-020.png", None, dict(topo=0.09, base=0.50, rot=-90)),
 "us374_fig14cd": (L + "US9737374B2_fig14cd.png", None, dict(dir=0.88)),
 "us374_fig15": (L + "US9737374B2_fig15.png", None, dict(dir=0.92)),
 "us374_fig16": (L + "US9737374B2_fig16.png", None, dict(dir=0.80)),
 "ep_fig1":  (P + "EP3504033B1.pdf", 22, dict(topo=0.075, base=0.93)),
 "ep_fig18": (P + "EP3504033B1.pdf", 33, dict(topo=0.075, base=0.93)),
 "ep_fig22": (P + "EP3504033B1.pdf", 37, dict(topo=0.075, base=0.93, rot=-90)),
 "ep_fig16": (P + "EP3504033B1.pdf", 31, dict(topo=0.075, base=0.93, rot=-90)),
 "ep_fig3":  (P + "EP3504033B1.pdf", 23, dict(topo=0.075, base=0.93)),
 "ep_fig45": (P + "EP3504033B1.pdf", 24, dict(topo=0.075, base=0.93)),
}
for nome, (arq, pag, kw) in jobs.items():
    im = carrega(arq, pag)
    im = recorta(im, **kw)
    im.save(O + nome + ".png")
    print(nome, im.size)
