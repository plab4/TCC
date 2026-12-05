"""Terceira revisão (versão superenxuta): redução do texto corrido dos capítulos 1 a 5.

Lê base/ (a versão enxuta descompactada), aplica as edições em três etapas (primeira redação, aperto e segundo aperto), insere a tabela de convenções da seção 3.3,
renumera as tabelas, recompõe as listas e grava saida/ e log_superenxuto.json.
As remissões no texto novo usam a numeração antiga das tabelas; a renumeração (+1) vale para todo o corpo.
A remissão à tabela nova é escrita como "Tabela ⟦conv⟧" e trocada por "Tabela 1" depois da renumeração.
"""
import json
import shutil
import sys
from pathlib import Path

from lxml import etree

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE))
import editar3_base as eb  # noqa: E402
from editar3_base import ed, q, texto, estilo  # noqa: E402

ed_c1 = __import__("editar3_cap1e2")
ed_c3 = __import__("editar3_cap3")
ed_c4 = __import__("editar3_cap4e5")
ed_ap = __import__("editar3_aperto")
ed_ap2 = __import__("editar3_aperto2")


def tabela_convencoes(corpo, ids):
    """Insere a tabela de convenções depois da fonte da Figura 10."""
    ancora = [p for p in corpo if p.tag == q("w:p")
              and texto(p).startswith("Fonte: elaborada pelo autor, com as Equações (3) a (7).")]
    assert len(ancora) == 1
    ancora = ancora[0]
    modelo = [t for t in corpo if t.tag == q("w:tbl") and texto(t).startswith("ItemExoesqueleto 1Exoesqueleto 2")]
    tblpr = modelo[0].find(q("w:tblPr"))
    cols = [("Item", 1871), ("Exoesqueleto 1", 2400), ("Exoesqueleto 2", 2400), ("Exoesqueleto 3", 2400)]
    linhas = [
        ["Origem O", "pivô 151", "eixo da articulação 20", "eixo do pivô 584"],
        ["Referencial", "o do desenho; a vertical do peso exige o giro de −22,589° da Equação (48)",
         "x anterior, y para cima",
         "o do CAD, igual ao das Figuras 14C e 14D da patente girado de 180°"],
        ["Variável q", "ângulo interno θ* entre os elos, Equação (2)",
         "direção da alavanca OP, Equações (5) e (6)",
         "ângulo de C⟨sub⟩2⟨/sub⟩ com a horizontal; cresce quando o braço desce, Equação (7)"],
        ["Abscissa da curva da patente", "φ⟨sub⟩pat⟨/sub⟩, a partir da horizontal, Equação (3)",
         "anteversão θ⟨sub⟩el⟨/sub⟩: 0° com o braço pendente, 90° com o braço horizontal à frente",
         "Θ, ângulo do eixo maior do apoio de braço com a horizontal, positivo acima dela"],
        ["Elevação a partir do braço pendente", "θ⟨sub⟩el⟨/sub⟩, Equação (4); cresce quando θ* decresce",
         "θ⟨sub⟩el⟨/sub⟩ (anteversão), sem conversão", "Θ + 90°"],
        ["Pose do CAD", "θ*⟨sub⟩pose⟨/sub⟩ = 115,017°",
         "q⟨sub⟩pose⟨/sub⟩ = 160,487°; θ⟨sub⟩el,pose⟨/sub⟩ = 97,962°; θ⟨sub⟩b,pose⟨/sub⟩ = 7,962°",
         "q = 61,724°; Θ = −88,465°"],
        ["Faixa analisada",
         "φ⟨sub⟩pat⟨/sub⟩ de −60° a +90,1°; θ* de 42,917° a 193,017°; elevação de 30° a 180,1°",
         "θ⟨sub⟩el⟨/sub⟩ de 0° a 180°", "Θ de −75° a 30°, na curva da patente"],
        ["Torque τ positivo", "anti-horário (θ* crescente); compara-se −τ à curva da patente",
         "anti-horário (θ⟨sub⟩el⟨/sub⟩ crescente); τ > 0 assiste a subida",
         "anti-horário (Θ crescente); τ > 0 assiste a subida"],
        ["Hipótese de giro do braço", "o conjunto braço-exoesqueleto gira com o elo em torno de O",
         "eixo da articulação 20 no centro do ombro e barra 18 fixa em relação ao tronco",
         "braço alinhado ao eixo maior e centro do ombro no pivô 584"],
    ]
    leg = eb.legenda(ids, "Tabela", "conv", "Convenções angulares e de sinal dos três modelos", tabela=True)
    tbl = eb.tabela(tblpr, cols, linhas, quebra_livre=True)
    fonte = eb.fonte_nota("Fonte: elaborada pelo autor.")
    ancora.addnext(leg)
    leg.addnext(tbl)
    tbl.addnext(fonte)


def main():
    if (BASE / "saida").exists():
        shutil.rmtree(BASE / "saida")
    shutil.copytree(BASE / "base", BASE / "saida")
    doc = BASE / "saida" / "word" / "document.xml"
    arv = etree.parse(str(doc))
    raiz = arv.getroot()
    corpo = raiz.find(q("w:body"))
    rels = etree.parse(str(BASE / "saida" / "word" / "_rels" / "document.xml.rels")).getroot()
    ids = eb.Ids(raiz, rels)

    for modulo in (ed_c1, ed_c3, ed_c4):
        modulo.registrar()
    log, marcas = [], {}
    eb.aplicar(corpo, eb.E_, log, marcas)

    tabela_convencoes(corpo, ids)
    log_ren = []
    eb.renumerar_tabelas(corpo, log_ren)
    n_conv = 0
    for t in corpo.iter(q("w:t")):
        if t.text and "⟦conv⟧" in t.text:
            n_conv += t.text.count("⟦conv⟧")
            t.text = t.text.replace("⟦conv⟧", "1")
    # segunda etapa (aperto): edições sobre o texto da primeira, já com a numeração final das tabelas
    eb.E_.clear()
    ed_ap.registrar()
    log2 = []
    eb.aplicar(corpo, eb.E_, log2, marcas)
    # terceira etapa (aperto2): valores repetidos de tabelas, narração de curvas e fusões no capítulo 4
    eb.E_.clear()
    ed_ap2.registrar()
    log3 = []
    eb.aplicar(corpo, eb.E_, log3, marcas)
    cont = eb.recontar_seq(corpo)
    n_fig = eb.reconstruir_lista(corpo, "Figura")
    n_tab = eb.reconstruir_lista(corpo, "Tabela")
    restos = [t.text for t in corpo.iter(q("w:t")) if t.text and ("⟦" in t.text or "{T:" in t.text)]
    assert not restos, restos

    arv.write(str(doc), xml_declaration=True, encoding="UTF-8", standalone=True)
    (BASE / "log_superenxuto.json").write_text(json.dumps(
        {"edicoes": log, "edicoes_aperto": log2, "edicoes_aperto2": log3, "renumeracao_tabelas": log_ren, "remissoes_tabela_nova": n_conv,
         "seq": cont, "lista_figuras": n_fig, "lista_tabelas": n_tab, "classes": eb.CLASSES},
        ensure_ascii=False, indent=1), encoding="utf-8")
    tipos = {}
    for r in log:
        tipos[r["tipo"]] = tipos.get(r["tipo"], 0) + 1
    print("edições:", len(log), tipos)
    tipos2 = {}
    for r in log2:
        tipos2[r["tipo"]] = tipos2.get(r["tipo"], 0) + 1
    print("edições da segunda etapa:", len(log2), tipos2)
    tipos3 = {}
    for r in log3:
        tipos3[r["tipo"]] = tipos3.get(r["tipo"], 0) + 1
    print("edições da terceira etapa:", len(log3), tipos3)
    print("remissões renumeradas:", sum(1 for r in log_ren if r["de"]), "| de patente ignoradas:",
          sum(1 for r in log_ren if not r["de"]))
    print("remissões à tabela nova:", n_conv, "| SEQ:", cont, "| listas:", n_fig, n_tab)


if __name__ == "__main__":
    main()
