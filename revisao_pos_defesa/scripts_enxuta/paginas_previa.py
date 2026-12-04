"""Páginas da versão enxuta renderizada que contêm o início de um parágrafo editado ou as Figuras 6 e 7.

Uso: python paginas_previa.py <pdf renderizado> [prévia.pdf]
Grava paginas_previa.json; com o segundo argumento, copia essas páginas para a prévia com pypdf,
que mantém fontes e imagens compartilhadas entre as páginas (pdfseparate e pdfunite as repetem em cada página).
"""
import json, re, subprocess, sys
pdf = sys.argv[1] if len(sys.argv) > 1 else "pdf_enx5/enx5.pdf"
n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
norm = lambda s: re.sub(r"\s+", " ", s.replace("-\n", "")).strip()
pags = [norm(subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), pdf, "-"], capture_output=True, text=True).stdout) for i in range(1, n + 1)]
log = json.load(open("log_enxuto.json", encoding="utf-8"))["edicoes"]
achadas, faltam = set(), []
for r in log:
    if r["tipo"] == "excluir":
        continue
    t = re.sub(r"⟨/?(?:i|b|sub|sup)⟩", "", r["depois"])
    chave = " ".join(t.split()[:7])
    hits = [i + 1 for i, p in enumerate(pags) if chave in p and i > 10]
    if hits: achadas.add(hits[0])
    else: faltam.append((r["id"], chave))
for leg in ("Figura 6 – Componentes do exoesqueleto 3", "Figura 7 – Caminho da força"):
    achadas.add(next(i + 1 for i, p in enumerate(pags) if leg in p and i > 10))
print(sorted(achadas)); print("não localizadas:", faltam)
json.dump(sorted(achadas), open("paginas_previa.json", "w"))

if len(sys.argv) > 2:
    from pypdf import PdfReader, PdfWriter
    r, w = PdfReader(pdf), PdfWriter()
    for k in sorted(achadas):
        w.add_page(r.pages[k - 1])
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    w.write(sys.argv[2])
