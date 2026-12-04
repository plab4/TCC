"""Reestruturação visual do TCC: insere figuras e tabelas, condensa trechos repetidos e renumera.

Lê a cópia de trabalho em work/ (DOCX original descompactado, com runs fundidos sem mudar o texto)
e grava o resultado em saida/. O DOCX original não é tocado.
"""
import copy
import json
import re
import shutil
import sys
from pathlib import Path

from lxml import etree
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from docx_lib import (E, S, q, texto, estilo, runs, paragrafo, reescrever, trocar, Ids, legenda, figura,
                      fonte_nota, tabela, NOVOS, XML)

BASE = Path(__file__).parent
WORK, SAIDA, FIGS = BASE / "work", BASE / "saida", BASE / "figs" / "out"
if SAIDA.exists():
    shutil.rmtree(SAIDA)
shutil.copytree(WORK, SAIDA)

doc_path = SAIDA / "word" / "document.xml"
rels_path = SAIDA / "word" / "_rels" / "document.xml.rels"
arvore = etree.parse(str(doc_path))
raiz = arvore.getroot()
corpo = raiz.find(q("w:body"))
rels_arv = etree.parse(str(rels_path))
rels = rels_arv.getroot()
ids = Ids(raiz, list(rels))
log = {"edicoes": [], "insercoes": [], "renumeracao": [], "patente": []}


def achar(ancora):
    ps = [p for p in corpo if p.tag == q("w:p") and ancora in texto(p)
          and not (estilo(p) or "").startswith(("ndicedeilustraes", "Sumrio"))]
    if len(ps) != 1:
        raise ValueError(f"âncora {ancora!r}: {len(ps)} parágrafos")
    return ps[0]


def editar_trecho(ancora, velho, novo, motivo):
    p = achar(ancora)
    antes = texto(p)
    trocar(p, velho, novo)
    log["edicoes"].append({"tipo": "inserção pontual", "antes": antes, "depois": texto(p), "motivo": motivo})
    return p


def reescrever_par(ancora, marcacao, motivo):
    p = achar(ancora)
    antes = reescrever(p, marcacao)
    log["edicoes"].append({"tipo": "reescrita", "antes": antes, "depois": texto(p), "motivo": motivo})
    return p


# ---------------------------------------------------------------- modelos copiados do próprio documento
cap1 = achar("Circuito vetorial do gerador de torque sobreposto à Figura 42 da US 9.889.554 B2")
modelo_run = cap1.getnext().find(q("w:r"))             # run com o w:drawing da Figura 1 original
assert modelo_run.find(".//" + q("wp:inline")) is not None
modelo_tblpr = achar("Grandezas geométricas do exoesqueleto 1 na pose do CAD").getnext().find(q("w:tblPr"))

# ---------------------------------------------------------------- figuras novas
FIG = {
    "usuarios": dict(
        arq="fig_usuarios.png",
        titulo="Os três mecanismos vestidos pelo usuário, nos desenhos originais das patentes: (a) exoesqueleto 1, (b) exoesqueleto 2 e (c) exoesqueleto 3",
        fonte="Fonte: Figura 1 da US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), Figura 1 da EP 3 504 033 B1 (Mizera et al., 2023) e Figura 13B da US 9.737.374 B2 (Doyle, 2017); recorte e chaves de leitura em português elaborados pelo autor.",
        nota="Nota: os numerais são os das patentes, e as chaves traduzem os nomes dados no texto de cada documento. Os desenhos são das patentes, e não fotografias de produtos comerciais (seção 2.6).",
        descr="Três desenhos de patente lado a lado, cada um com um usuário vestindo o dispositivo e uma chave de numerais em português abaixo."),
    "gravidade": dict(
        arq="fig_gravidade.png",
        titulo="Torque do peso do membro superior em função da elevação: (a) braço estendido como alavanca e (b) curva do membro de referência",
        fonte="Fonte: elaborada pelo autor, com os parâmetros de de Leva (1996).",
        nota="Nota: M é a massa do membro, d a distância do centro de massa ao centro do ombro e θ a elevação a partir do braço pendente. Em (b), M g d = 10,55 N·m, amplitude calculada para o membro de referência (seção 4.1); a faixa sombreada corresponde às mãos acima da linha do ombro.",
        descr="À esquerda, braço estendido inclinado de θ a partir da posição pendente, com o peso Mg no centro de massa e o braço de alavanca d sin θ; à direita, curva senoidal do torque do peso do membro de referência, com máximo de 10,55 N·m em 90°."),
    "classificacao": dict(
        arq="fig_classificacao.png",
        titulo="Classes de exoesqueletos de membro superior quanto à fonte de energia",
        fonte="Fonte: elaborada pelo autor, com base em Perry, Rosen e Burns (2007), Rahman et al. (2015) e Grazi et al. (2020).",
        nota=None,
        descr="Três colunas, ativo, passivo e semipassivo, com a fonte de energia, o meio de geração do torque e o modo de definição do torque; a coluna dos passivos está marcada como objeto deste trabalho."),
    "exo1": dict(
        arq="fig_painel_exo1.png",
        titulo="Componentes do exoesqueleto 1 nos desenhos da US 9.889.554 B2: (a) braço apoiado e (b) gerador de torque em corte",
        fonte="Fonte: Figuras 4 e 42 da US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018); recorte e chave de leitura em português elaborados pelo autor.",
        nota="Nota: a Figura 42 da patente foi girada para a orientação de leitura. A cor de cada numeral na chave indica sua função: origem da força, transmissão, eixo de rotação, ligação ao usuário ou grandeza indicada. O circuito do modelo sobre a Figura 42 da patente está na Figura {F:o1}.",
        descr="À esquerda, braço apoiado no acoplamento do exoesqueleto; à direita, corte do gerador de torque com mola, cabo, tambor e junta numerados; abaixo, chave de numerais."),
    "exo2": dict(
        arq="fig_painel_exo2.png",
        titulo="Componentes do exoesqueleto 2 nos desenhos da EP 3 504 033 B1: (a) vista frontal e (b) articulação com o braço elevado e baixado",
        fonte="Fonte: Figuras 18 e 22 da EP 3 504 033 B1 (Mizera et al., 2023); recorte e chave de leitura em português elaborados pelo autor.",
        nota="Nota: a Figura 22 da patente foi girada para a orientação de leitura. O elemento de apoio do braço, 6, é formado pelo elemento distanciador 8 e pela concha 10; a barra 18 liga-se a ele pela articulação 20, na extremidade superior, e apoia-se no elemento de contra-apoio 16, um cinto pélvico, na inferior. O atuador passivo 26 é uma mola de tração na Figura 1 da patente e um cabo ou fio elástico na Figura 18 da patente. Os circuitos do modelo sobre a Figura 22 da patente estão na Figura {F:o2}.",
        descr="À esquerda, vista frontal do usuário com o dispositivo; à direita, detalhe da articulação com o elástico e o elemento de encosto, com o braço elevado e baixado; abaixo, chave de numerais."),
    "exo3": dict(
        arq="fig_painel_exo3.png",
        titulo="Componentes do exoesqueleto 3 nos desenhos da US 9.737.374 B2: (a) apoio de braço elevado e baixado e (b) came em corte",
        fonte="Fonte: Figuras 14C, 14D e 15B da US 9.737.374 B2 (Doyle, 2017); recorte e chave de leitura em português elaborados pelo autor.",
        nota="Nota: o funcionamento e o caminho dos cabos estão descritos na seção 3.1. O circuito do cabo de ancoragem e o contorno do came sobre a Figura 14D da patente estão na Figura {F:o3}, e o fundo do canal do came, na Figura {F:o4}.",
        descr="Acima, apoio de braço com polias, came, cabos e mola, com o braço elevado e baixado; abaixo, corte do came com as zonas do canal e chave de numerais."),
    "principio": dict(
        arq="fig_principio.png",
        titulo="Caminho da força nos três mecanismos, do elemento elástico ao torque no ombro: (a) exoesqueleto 1, (b) exoesqueleto 2 e (c) exoesqueleto 3",
        fonte="Fonte: elaborada pelo autor, com as Equações (33), (39), (40) e (43).",
        nota="Nota: esquemas sem escala, com a topologia dos modelos da seção 3.4. As setas verdes indicam o sentido em que o torque eleva o braço; no exoesqueleto 1, esse torque é −τ, na convenção da seção 3.3. No exoesqueleto 2, abaixo de 24,55° de anteversão, o elástico apoia-se no elemento 78 (regime II).",
        descr="Três esquemas do caminho da força, um por mecanismo, cada um seguido de quatro caixas: origem da força, transmissão, braço de momento e torque no ombro."),
    "curvas": dict(
        arq="fig_curvas_patentes.png",
        titulo="Curvas publicadas nas patentes, sem escala física na ordenada: (a) exoesqueleto 1, (b) exoesqueleto 2 e (c) exoesqueleto 3",
        fonte="Fonte: Figura 62 da US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), Figura 16 da EP 3 504 033 B1 (Mizera et al., 2023) e Figura 16 da US 9.737.374 B2 (Doyle, 2017); recorte e chave de leitura elaborados pelo autor.",
        nota="Nota: a Figura 16 da EP 3 504 033 B1 foi girada para a orientação de leitura. O quarto quadro traduz os rótulos e identifica as curvas de cada gráfico.",
        descr="Três gráficos de patente com curvas de torque em função do ângulo, sem unidade física na ordenada, e um quadro com a tradução dos rótulos."),
    "fluxo": dict(
        arq="fig_fluxograma.png",
        titulo="Etapas do procedimento e seções do capítulo 3 que as descrevem",
        fonte="Fonte: elaborada pelo autor.",
        nota=None,
        descr="Fluxograma das etapas do procedimento, da reconstrução em CAD à comparação com o torque gravitacional, com a seção correspondente a cada etapa."),
    "angulos": dict(
        arq="fig_angulos.png",
        titulo="Ângulo do braço adotado em cada mecanismo e relações com as variáveis dos modelos: (a) exoesqueleto 1, (b) exoesqueleto 2 e (c) exoesqueleto 3",
        fonte="Fonte: elaborada pelo autor, com as Equações (3) a (7).",
        nota=None,
        descr="Três esquemas do braço em relação ao tronco, com o ângulo usado em cada mecanismo e as relações com as variáveis do modelo."),
    "faixas": dict(
        arq="fig_faixas.png",
        titulo="Faixas angulares analisadas e posições dos picos da assistência e do torque do peso nos três mecanismos",
        fonte="Fonte: elaborada pelo autor, com os resultados do capítulo 4.",
        nota="Nota: cada linha usa a convenção angular do seu modelo, com 0° no braço pendente (Figura {F:angulos}); no exoesqueleto 3, o ângulo é Θ + 90°, e as faixas Z12 e Z11 são as marcas das zonas na Figura 16 da US 9.737.374 B2. A figura compara ângulos, e não magnitudes.",
        descr="Três faixas horizontais, uma por mecanismo, com a faixa angular analisada, as zonas sem torque e as posições dos picos da assistência e do torque do peso."),
}

# ---------------------------------------------------------------- tabelas novas
LARG = [1871, 2400, 2400, 2400]
TAB = {
    "ident": dict(
        titulo="Curvas publicadas, dados extraídos e parâmetros identificados em cada mecanismo",
        colunas=["Item", "Exoesqueleto 1", "Exoesqueleto 2", "Exoesqueleto 3"],
        linhas=[
            ["Curva de referência", "Figura 62 da US 9.889.554 B2", "Figura 16 da EP 3 504 033 B1", "Figura 16 da US 9.737.374 B2"],
            ["Ordenada publicada", "torque, com valores e sem unidade (u.p.)", "sem rótulo nem valores; lida como razão entre o torque do dispositivo e o do peso", "momento, sem unidade; curvas AASM, AWM e RM"],
            ["Dados extraídos", "29 pontos, em θ*", "pontos das três curvas, de pré-tensões diferentes", "um ponto por grau de Θ = −75° a 30° e 27 marcadores por curva"],
            ["Parâmetros identificados", "θ⟨sub⟩off⟨/sub⟩, h, X⟨sub⟩pose⟨/sub⟩ e K", "s⟨sub⟩0⟨/sub⟩ de cada curva", "k e x⟨sub⟩0⟨/sub⟩ da mola linear"],
            ["Procedimento", "mínimos quadrados; K em forma fechada, Equação (58)", "espaçamento entre as curvas, Equação (61), com 234 equações", "mínimos quadrados, Equação (64)"],
            ["Escala do torque", "sem conversão para N·m", "N·m só com K = K⟨sub⟩40⟨/sub⟩, hipótese de projeto, Equação (63)", "N·m pela AWM, igualada ao torque do peso do membro de referência"],
        ],
        fonte="Fonte: elaborada pelo autor.",
        nota="Nota: θ⟨sub⟩off⟨/sub⟩ e H⟨sub⟩CAL⟨/sub⟩, valor adotado de h, têm origem não reconstituída (seção 4.4); a curva do exoesqueleto 2 não separa K de σ, e a do exoesqueleto 3 fixa o nível da força da mola, mas não k e x⟨sub⟩0⟨/sub⟩ separados.",
        livre=False),
    "varredura": dict(
        titulo="Parâmetro varrido, faixa, grandezas congeladas e critérios de validade em cada mecanismo",
        colunas=["Item", "Exoesqueleto 1", "Exoesqueleto 2", "Exoesqueleto 3"],
        linhas=[
            ["Parâmetro varrido", "posição da ancoragem, h", "trecho da alavanca, e⟨sub⟩c⟨/sub⟩", "giro do came em relação à polia primária"],
            ["Faixa e passo", "8 a 60 mm, passo de 0,005 mm, com H⟨sub⟩CAL⟨/sub⟩ e H⟨sub⟩CAD⟨/sub⟩: 10.402 valores", "20 a 50 mm, passo de 0,05 mm, com o valor do CAD: 602 valores", "−120° a +40° em relação à Figura 14D da patente, de grau em grau; montagens nos furos, com j de −4 a +4"],
            ["Grandezas congeladas", "K = 174,68; s⟨sub⟩0⟨/sub⟩(h) recalculado para manter X⟨sub⟩pose⟨/sub⟩ = 37,383 mm", "s⟨sub⟩0⟨/sub⟩ = 300,750 mm, K = 2,55 N/mm e demais grandezas da Tabela {T:o3}", "grandezas da Tabela {T:o5}; k e x⟨sub⟩0⟨/sub⟩ reajustados em cada giro; nas montagens, mesma mola ou mola reajustada"],
            ["Critérios", "tração, fechamento (ρ > R) e trabalho virtual; RMSE contra os 29 pontos", "fechamento dos dois regimes, extensão não negativa do elástico e trabalho virtual", "saída do cabo da mola no canal em toda a faixa do ajuste; marcas das zonas da Figura 16 da patente só como conferência"],
        ],
        fonte="Fonte: elaborada pelo autor.",
        nota=None,
        livre=False),
    "comparacao": dict(
        titulo="Síntese comparativa dos três mecanismos",
        colunas=["Aspecto", "Exoesqueleto 1 (US 9.889.554 B2)", "Exoesqueleto 2 (EP 3 504 033 B1)", "Exoesqueleto 3 (US 9.737.374 B2)"],
        linhas=[
            ["Origem da força", "mola (180)", "atuador passivo (26): mola de tração ou cabo elástico", "mola (636)"],
            ["Transmissão", "cabo (182) enrolado no tambor (183)", "elástico direto sobre a alavanca; no regime II, apoiado no elemento 78", "cabo da mola (634) no came (570) e cabo de ancoragem (560) na polia primária (564)"],
            ["Braço de momento em torno de O", "m, limitado a |OA| = 22,919 mm", "m⟨sub⟩I⟨/sub⟩ = e sin(q − ψ) no regime I, com e = e⟨sub⟩c⟨/sub⟩ = 34,785 mm", "m⟨sub⟩a⟨/sub⟩ = C⟨sub⟩1⟨/sub⟩ sin(γ − θ), com C⟨sub⟩1⟨/sub⟩ = 70,711 mm, e transmissão r/R no came"],
            ["Parâmetro de pré-configuração varrido", "posição da ancoragem, h", "trecho da alavanca, e⟨sub⟩c⟨/sub⟩", "giro do came"],
            ["Faixa angular analisada", "elevação de 30° a 180,1°", "anteversão de 0° a 180°; identificação de 20° a 165°", "Θ de −75° a 30°, isto é, de 15° a 120° a partir do braço pendente"],
            ["Faixa sem torque com o braço baixado", "protuberância junto à junta; ponto morto em 30,5°", "elemento de encosto 78; transição no CAD em 24,55°; na patente, razão nula abaixo de cerca de 14°", "não há no curso analisado"],
            ["Pico da assistência", "97,5°, 8,0° acima do pico do peso", "79,1°, 10,7° abaixo do pico do peso", "curva da patente em 91° (Θ = 1°); modelo em Θ = −4,6°"],
            ["Pico do torque do peso", "89,4°; 11,16 N·m no conjunto", "89,8°", "89,4° (Θ = −0,6°); 11,45 N·m no conjunto"],
            ["Base da magnitude", "nenhuma: ordenada sem unidade; só forma e ângulos", "hipótese K = K⟨sub⟩40⟨/sub⟩ = 2,55 N/mm", "AWM da patente, igualada ao peso do membro de referência"],
            ["O que a curva publicada permite identificar", "a forma, com R⟨sup⟩2⟨/sup⟩ = 0,998 nos mesmos 29 pontos usados no ajuste", "s⟨sub⟩0⟨/sub⟩ das três curvas, 311,15, 300,75 e 291,96 mm; K não é identificável", "o nível da força da mola, com R⟨sup⟩2⟨/sup⟩ = 0,901; k e x⟨sub⟩0⟨/sub⟩ não se separam"],
        ],
        fonte="Fonte: elaborada pelo autor, com os resultados do capítulo 4.",
        nota="Nota: ângulos a partir do braço pendente, na convenção de cada modelo (Figura {F:angulos}). Valores em N·m apoiados em bases diferentes não são equivalentes entre as colunas.",
        livre=True),
}


def bloco_figura(chave):
    f = FIG[chave]
    src = FIGS / f["arq"]
    w, h = Image.open(src).size
    cx = 5760000
    cy = round(cx*h/w)
    n_media = 22 + list(FIG).index(chave)
    destino = f"image{n_media}.png"
    shutil.copy(src, SAIDA / "word" / "media" / destino)
    rid = ids.rel()
    rel = etree.SubElement(rels, "{http://schemas.openxmlformats.org/package/2006/relationships}Relationship")
    rel.set("Id", rid)
    rel.set("Type", "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
    rel.set("Target", "media/" + destino)
    els = [legenda(ids, "Figura", chave, f["titulo"]),
           figura(ids, modelo_run, rid, cx, cy, f["descr"]),
           fonte_nota(f["fonte"], keepnext=bool(f["nota"]))]
    if f["nota"]:
        els.append(fonte_nota(f["nota"]))
    log["insercoes"].append({"tipo": "figura", "chave": chave, "arquivo": destino, "largura_cm": 16.0,
                             "altura_cm": round(16.0*h/w, 2), "titulo": f["titulo"]})
    return els


def bloco_tabela(chave):
    t = TAB[chave]
    cols = list(zip(t["colunas"], LARG))
    els = [legenda(ids, "Tabela", chave, t["titulo"], tabela=True),
           tabela(modelo_tblpr, cols, t["linhas"], quebra_livre=t["livre"]),
           fonte_nota(t["fonte"], keepnext=bool(t["nota"]))]
    if t["nota"]:
        els.append(fonte_nota(t["nota"]))
    log["insercoes"].append({"tipo": "tabela", "chave": chave, "titulo": t["titulo"]})
    return els


def inserir_depois(ref, elementos):
    for el in reversed(elementos):
        ref.addnext(el)
    return elementos[-1]


# ================================================================= 1. Introdução
p = editar_trecho("O procedimento foi aplicado a três mecanismos",
                  "chamados no restante do texto de exoesqueletos 1, 2 e 3:",
                  "chamados no restante do texto de exoesqueletos 1, 2 e 3 (Figura {F:usuarios}):",
                  "remissão à figura de abertura com os três mecanismos em uso")
inserir_depois(p, bloco_figura("usuarios"))

# ================================================================= 2.1
p = editar_trecho("O torque exigido do ombro depende do ângulo de elevação",
                  "depende do ângulo de elevação (θ).", "depende do ângulo de elevação, θ (Figura {F:gravidade}).",
                  "remissão à figura da demanda gravitacional")
inserir_depois(p, bloco_figura("gravidade"))

# ================================================================= 2.2
editar_trecho("Quanto à fonte de energia, esses dispositivos", "Quanto à fonte de energia, esses",
              "Quanto à fonte de energia (Figura {F:classificacao}), esses", "remissão à figura de classificação")
p = achar("Nos dispositivos ativos, o desempenho depende também da instrumentação")
inserir_depois(p, bloco_figura("classificacao"))

# ================================================================= 2.3
editar_trecho("descreve um arranjo desse tipo:", "descreve um arranjo desse tipo:",
              "descreve um arranjo desse tipo (Figura {F:exo1}, seção 2.6):", "remissão ao painel da patente")
editar_trecho("trata o mesmo problema por outro caminho:", "trata o mesmo problema por outro caminho:",
              "trata o mesmo problema por outro caminho (Figura {F:exo2}, seção 2.6):", "remissão ao painel da patente")
editar_trecho("Nenhum dos dois documentos, contudo, permite quantificar o torque", "as curvas publicadas têm",
              "as curvas publicadas (Figura {F:curvas}) têm", "remissão às curvas publicadas")

# ================================================================= 2.4: figura citada
editar_trecho("e a extraída aqui da Figura 56 dessa patente", "Figura 56 dessa patente", "Figura 62 dessa patente",
              "correção: os 29 pontos são da Figura 62 da US 9.889.554 B2 (ver Pendências)")

# ================================================================= 2.6: três arquiteturas com os painéis
p169 = reescrever_par(
    "Três arquiteturas comerciais consolidaram soluções distintas para esse problema.",
    "Três arquiteturas comerciais consolidaram soluções distintas para esse problema. As patentes não citam os nomes "
    "comerciais, e a associação de cada produto à sua patente não pôde ser conferida (seção 3.1); as Figuras {F:exo1} "
    "a {F:exo3} reproduzem os desenhos das patentes, e não os produtos. O shoulderX, desenvolvido na Universidade da "
    "Califórnia em Berkeley, usa o gerador de mola, cabo e polia da US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), "
    "mecanismo do exoesqueleto 1 (Figura {F:exo1}).",
    "parágrafo dividido por mecanismo; ressalva sobre produtos e patentes movida para o início da seção")
p170 = achar("O Airframe, da Levitate Technologies, adota um sistema adaptativo de apoio")
ppr170 = p170.find(q("w:pPr"))
antes170 = texto(p170)
p170a = paragrafo(
    "O Paexo, da Ottobock, emprega um elemento elástico sobre um braço de alavanca ajustável, com suporte máximo perto "
    "da horizontal e nulo com o braço junto ao corpo (Mizera et al., 2023). O IX Shoulder Air, comercializado pela "
    "suitX, unidade da Ottobock, é o sucessor do Paexo (Exoskeleton Report, [202-]). O mecanismo da EP 3 504 033 B1, "
    "exoesqueleto 2 neste trabalho, está na Figura {F:exo2}.", ppr=ppr170)
p170b = paragrafo(
    "O Airframe, da Levitate Technologies, adota um sistema adaptativo de apoio, em que o elemento elástico é engajado "
    "progressivamente à medida que o braço se eleva, e a carga é transferida ao tronco e à cintura pélvica (Doyle, "
    "2017). O mecanismo da US 9.737.374 B2, exoesqueleto 3 neste trabalho, está na Figura {F:exo3}.", ppr=ppr170)
p170c = paragrafo(
    "As três soluções buscam o mesmo objetivo funcional: sintetizar, com a geometria e um único elemento elástico, um "
    "perfil de torque que acompanhe o momento gravitacional do membro superior ao longo da elevação. A Figura "
    "{F:principio} compara, nos três mecanismos, o caminho da força, da origem no elemento elástico ao torque no "
    "ombro.", ppr=ppr170)
inserir_depois(p169, bloco_figura("exo1") + [p170a] + bloco_figura("exo2") + [p170b] + bloco_figura("exo3")
               + [p170c] + bloco_figura("principio"))
corpo.remove(p170)
log["edicoes"].append({"tipo": "reorganização", "antes": antes170,
                       "depois": " | ".join(texto(x) for x in (p170a, p170b, p170c)),
                       "motivo": "frases do parágrafo reordenadas por mecanismo (exoesqueletos 2 e 3), cada uma seguida do painel; ressalva movida para o parágrafo anterior"})

# ================================================================= 2.7 e 2.9
editar_trecho("ambos dependentes da configuração de forma não linear.",
              "ambos dependentes da configuração de forma não linear.",
              "ambos dependentes da configuração de forma não linear (Figura {F:principio}).", "remissão ao esquema de princípio")
editar_trecho("de torque nulo ou reduzido, na faixa de braço baixado.", "na faixa de braço baixado.",
              "na faixa de braço baixado (Figura {F:principio}b).", "remissão ao esquema de princípio")
p = editar_trecho("As curvas de torque dessas fontes são, em geral, qualitativas:",
                  "são, em geral, qualitativas:", "são, em geral, qualitativas (Figura {F:curvas}):",
                  "remissão às curvas publicadas")
inserir_depois(p, bloco_figura("curvas"))

# ================================================================= capítulo 3
editar_trecho("Cada seção deste capítulo é uma etapa do procedimento",
              "Cada seção deste capítulo é uma etapa do procedimento e trata",
              "Cada seção deste capítulo é uma etapa do procedimento (Figura {F:fluxo}) e trata", "remissão ao fluxograma")
p = achar("O membro superior é o mesmo nos três modelos")
inserir_depois(p, bloco_figura("fluxo"))

editar_trecho("em especial a vista em corte do gerador de torque", "em especial a vista em corte do gerador de torque,",
              "em especial a vista em corte do gerador de torque (Figura 42 da patente, reproduzida na Figura {F:exo1}b),",
              "remissão ao painel")
reescrever_par(
    "No exoesqueleto 2, a EP 3 504 033 B1 (Mizera et al., 2023), da Ottobock, descreve um dispositivo",
    "No exoesqueleto 2, os componentes da EP 3 504 033 B1 (Mizera et al., 2023), da Ottobock, estão identificados na "
    "Figura {F:exo2}: o elemento de apoio do braço liga-se pela articulação 20 à barra 18, elemento de transmissão de "
    "força apoiado num cinto pélvico. O atuador passivo, uma mola de tração na Figura 1 da patente e um cabo ou fio "
    "elástico na Figura 18 da patente, tem uma extremidade presa à barra 18, e a outra atua sobre um elemento de "
    "alavanca do elemento distanciador 8, de modo que a força é aplicada excentricamente em relação ao eixo da "
    "articulação 20.",
    "descrição estrutural condensada: composição do elemento de apoio (8 e concha 10) e extremidades da barra 18 passaram à Nota do painel")
editar_trecho("encosta no elemento elástico a partir de um ângulo predeterminado", "(Figura 22 da patente)",
              "(Figura 22 da patente, reproduzida na Figura {F:exo2}b)", "remissão ao painel")
editar_trecho("No exoesqueleto 3, nas Figuras 14C e 14D da US 9.737.374 B2 (Doyle, 2017), da Levitate,",
              "(Doyle, 2017), da Levitate,", "(Doyle, 2017), da Levitate, reproduzidas na Figura {F:exo3}a,",
              "remissão ao painel")
editar_trecho("A secundária 570 é o came.", "A secundária 570 é o came.", "A secundária 570 é o came (Figura {F:exo3}b).",
              "remissão ao painel")
editar_trecho("A secundária 570 é o came", "sem unidade na ordenada.", "sem unidade na ordenada (Figura {F:curvas}c).",
              "remissão às curvas publicadas")

p = editar_trecho("Os três mecanismos são tratados como planos, com origem O no eixo de rotação do braço.",
                  "com uma única conversão para radianos dentro das contas.",
                  "com uma única conversão para radianos dentro das contas. A Figura {F:angulos} resume as convenções "
                  "angulares de cada mecanismo, detalhadas a seguir.", "remissão à figura de convenções")
inserir_depois(p, bloco_figura("angulos"))

p = editar_trecho("No exoesqueleto 1, a referência de comparação é a curva torque × ângulo do gerador de torque",
                  "Figura 56 da US 9.889.554 B2, da qual foram extraídos 29 pontos, registrados em θ*.",
                  "Figura 62 da US 9.889.554 B2 (Figura {F:curvas}a), da qual foram extraídos 29 pontos, registrados em "
                  "θ*. A Tabela {T:ident} resume, para os três mecanismos, a curva usada, os dados extraídos e os "
                  "parâmetros identificados.", "correção da figura citada (ver Pendências) e remissão à tabela-síntese")
inserir_depois(p, bloco_tabela("ident"))

p = editar_trecho("Em cada mecanismo, o parâmetro geométrico que pode ser pré-configurado durante o uso foi varrido",
                  "que não usam a curva da patente.",
                  "que não usam a curva da patente. A Tabela {T:varredura} resume o parâmetro varrido, a faixa, as "
                  "grandezas congeladas e os critérios de cada mecanismo.", "remissão à tabela-síntese")
inserir_depois(p, bloco_tabela("varredura"))

# ================================================================= 4.8 e conclusão
p618 = achar("O compromisso apontado por Nasr, Ferguson e McPhee (2022) aparece aqui como escolha de forma")
p618b = paragrafo(
    "A Figura {F:faixas} e a Tabela {T:comparacao} reúnem os três confrontos. Os ângulos dos picos e a forma "
    "normalizada podem ser comparados entre os mecanismos, mas a magnitude não: no exoesqueleto 1, a ordenada da "
    "patente não tem unidade; no exoesqueleto 2, o torque em N·m depende da hipótese K = K⟨sub⟩40⟨/sub⟩; e, no "
    "exoesqueleto 3, da escala fixada pela AWM da própria patente.", ppr=p618.find(q("w:pPr")))
inserir_depois(p618, [p618b] + bloco_figura("faixas") + bloco_tabela("comparacao"))
log["edicoes"].append({"tipo": "parágrafo novo", "antes": "", "depois": texto(p618b),
                       "motivo": "síntese comparativa; repete a distinção entre forma, ângulo e magnitude do início da seção 4.8"})
editar_trecho("Comparados os três, o pico de assistência fica", "Comparados os três, o pico",
              "Comparados os três (Figura {F:faixas} e Tabela {T:comparacao}), o pico", "remissão à síntese visual")

# ================================================================= numeração das legendas
seq = {"Figura": [], "Tabela": []}
for p in corpo.iter(q("w:p")):
    if estilo(p) != "Legenda":
        continue
    fs = p.find(q("w:fldSimple"))
    tipo = "Figura" if "SEQ Figura" in fs.get(q("w:instr")) else "Tabela"
    t = fs.find(".//" + q("w:t"))
    seq[tipo].append((t, t.text))
mapa = {"F": {}, "T": {}}
novos = {"F": {}, "T": {}}
for tipo, itens in seq.items():
    k = tipo[0]
    for n, (t, valor) in enumerate(itens, start=1):
        m = re.fullmatch(r"\{[FT]:(\w+)\}", valor)
        if m:
            novos[k][m.group(1)] = n
        else:
            mapa[k][int(valor)] = n
        t.text = str(n)
print("figuras:", len(seq["Figura"]), "tabelas:", len(seq["Tabela"]))
print("mapa de figuras originais:", mapa["F"])
print("mapa de tabelas originais:", mapa["T"])
print("novas:", novos)

# ================================================================= renumeração das remissões do texto original
REF = re.compile(r"\b(Figuras?|Tabelas?)\s+(\d+[A-Za-z]?(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+[A-Za-z]?)*)")
PAT_DEPOIS = re.compile(r"\s*(?:,\s*p\.\s*\d+|(?:,\s*)?(?:da|dessa|desta|na|de|do)\s+(?:própria\s+)?(?:patente|US\b|EP\b|documento))")


def eh_patente(grupo, depois):
    if re.search(r"\d+[A-Z]\b", grupo):
        return True
    return bool(PAT_DEPOIS.match(depois))


def renumerar_grupo(tipo, grupo):
    k = tipo[0]

    def sub(m):
        n = int(m.group(1))
        if n not in mapa[k]:
            raise ValueError(f"{tipo} {n} sem correspondente")
        return str(mapa[k][n]) + m.group(2)
    return re.sub(r"(\d+)([a-z]?)", sub, grupo)


for p in corpo.iter(q("w:p")):
    if p.getparent().tag == q("w:fldSimple"):
        continue
    ts = [t for t in p.iter(q("w:t")) if t.getparent().getparent().tag != q("w:fldSimple")]
    if not ts:
        continue
    completo = "".join(t.text or "" for t in ts)
    # posição de cada w:t no texto do parágrafo
    pos, ini = [], 0
    for t in ts:
        pos.append((ini, ini + len(t.text or ""), t)); ini += len(t.text or "")
    trocas = []
    for m in REF.finditer(completo):
        tipo, grupo = m.group(1), m.group(2)
        depois = completo[m.end(): m.end() + 40]
        contexto = completo[max(0, m.start() - 60): m.end() + 40]
        dono = [x for x in pos if x[0] <= m.start(2) and m.end(2) <= x[1]]
        novo_t = dono[0][2] if dono else None
        if novo_t is not None and novo_t in NOVOS:
            continue                                     # texto novo já escrito com marcadores
        if eh_patente(grupo, depois):
            log["patente"].append(contexto)
            continue
        if not dono:
            raise ValueError("remissão partida entre runs: " + contexto)
        novo = renumerar_grupo(tipo, grupo)
        log["renumeracao"].append({"contexto": contexto, "de": f"{tipo} {grupo}", "para": f"{tipo} {novo}"})
        trocas.append((dono[0], m.start(2) - dono[0][0], m.end(2) - dono[0][0], novo))
    for (a, b, t), i0, i1, novo in sorted(trocas, key=lambda x: -x[1]):
        t.text = t.text[:i0] + novo + t.text[i1:]

# ================================================================= marcadores {F:...} e {T:...}
PH = re.compile(r"\{([FT]):(o?)(\w+)\}")


def resolver(m):
    k, orig, chave = m.group(1), m.group(2), m.group(3)
    if orig:
        return str(mapa[k][int(chave)])
    return str(novos[k][chave])


for t in corpo.iter(q("w:t")):
    if t.text and "{" in t.text:
        t.text = PH.sub(resolver, t.text)
resto = [t.text for t in corpo.iter(q("w:t")) if t.text and PH.search(t.text)]
assert not resto, resto

# ================================================================= listas de figuras e de tabelas
def legendas(tipo):
    saida = []
    for p in corpo.iter(q("w:p")):
        if estilo(p) == "Legenda" and f"SEQ {tipo}" in (p.find(q("w:fldSimple")).get(q("w:instr"))):
            saida.append(p)
    return saida


def runs_da_legenda(p):
    """Copia o texto da legenda (com subscritos) para o índice, no formato de hiperlink."""
    saida = []
    for el in p:
        if el.tag == q("w:r"):
            t = el.find(q("w:t"))
            if t is None:
                continue
            rp = el.find(q("w:rPr"))
            sub_ = rp is not None and rp.find(q("w:vertAlign")) is not None
            va = rp.find(q("w:vertAlign")).get(q("w:val")) if sub_ else None
            r = E("r"); rpr = S(r, "rPr"); S(rpr, "rStyle", val="Hyperlink"); S(rpr, "noProof")
            if va:
                S(rpr, "vertAlign", val=va)
            tt = S(r, "t"); tt.text = t.text; tt.set(XML + "space", "preserve")
            saida.append(r)
        elif el.tag == q("w:fldSimple"):
            r = E("r"); rpr = S(r, "rPr"); S(rpr, "rStyle", val="Hyperlink"); S(rpr, "noProof")
            tt = S(r, "t"); tt.text = texto(el); saida.append(r)
    return saida


def run_wh(filho_tag=None, **attrs):
    r = E("r"); rpr = S(r, "rPr"); S(rpr, "noProof"); S(rpr, "webHidden")
    if filho_tag:
        S(r, filho_tag, **attrs)
    return r


def entrada(p_leg, ppr):
    p = E("p"); p.append(copy.deepcopy(ppr))
    nome = p_leg.find(q("w:bookmarkStart")).get(q("w:name"))
    h = S(p, "hyperlink", anchor=nome, history="1")
    for r in runs_da_legenda(p_leg):
        h.append(r)
    h.append(run_wh("tab"))
    h.append(run_wh("fldChar", fldCharType="begin"))
    r = run_wh(); it = S(r, "instrText"); it.text = f" PAGEREF {nome} \\h "; it.set(XML + "space", "preserve"); h.append(r)
    h.append(run_wh())
    h.append(run_wh("fldChar", fldCharType="separate"))
    r = run_wh(); tt = S(r, "t"); tt.text = "0"; h.append(r)
    h.append(run_wh("fldChar", fldCharType="end"))
    return p


def reconstruir_lista(tipo):
    instr = f'TOC \\h \\z \\c "{tipo}"'
    primeiro = [p for p in corpo if p.tag == q("w:p") and any(instr in (it.text or "") for it in p.iter(q("w:instrText")))]
    assert len(primeiro) == 1, tipo
    primeiro = primeiro[0]
    ppr = primeiro.find(q("w:pPr"))
    # parágrafos da lista: do primeiro até o que fecha o campo
    lista = [primeiro]
    el = primeiro.getnext()
    while True:
        lista.append(el)
        if any(fc.get(q("w:fldCharType")) == "end" for fc in el.iter(q("w:fldChar"))) and el.find(q("w:hyperlink")) is None:
            break
        el = el.getnext()
    fim = lista[-1]
    novos_p = [entrada(p, ppr) for p in legendas(tipo)]
    # o primeiro parágrafo abre o campo antes do primeiro hiperlink
    abre = []
    r = E("r"); S(r, "fldChar", fldCharType="begin"); abre.append(r)
    r = E("r"); it = S(r, "instrText"); it.text = f" {instr} "; it.set(XML + "space", "preserve"); abre.append(r)
    r = E("r"); S(r, "fldChar", fldCharType="separate"); abre.append(r)
    pos = novos_p[0].find(q("w:pPr"))
    for r in reversed(abre):
        pos.addnext(r)
    for p in lista[:-1]:
        corpo.remove(p)
    for p in novos_p:
        fim.addprevious(p)
    return len(novos_p)


print("entradas na lista de figuras:", reconstruir_lista("Figura"))
print("entradas na lista de tabelas:", reconstruir_lista("Tabela"))

# ================================================================= gravação
arvore.write(str(doc_path), xml_declaration=True, encoding="UTF-8", standalone=True)
rels_arv.write(str(rels_path), xml_declaration=True, encoding="UTF-8", standalone=True)
st_path = SAIDA / "word" / "settings.xml"
st = st_path.read_text(encoding="utf-8")
if "<w:updateFields" not in st:
    st_arv = etree.parse(str(st_path)); st_raiz = st_arv.getroot()
    depois_de = ["hdrShapeDefaults", "footnotePr", "endnotePr", "compat", "docVars", "rsids", "mathPr",
                 "attachedSchema", "themeFontLang", "clrSchemeMapping", "doNotIncludeSubdocsInStats",
                 "doNotAutoCompressPictures", "forceUpgrade", "captions", "readModeInkLockDown", "smartTagType",
                 "schemaLibrary", "shapeDefaults", "doNotEmbedSmartTags", "decimalSymbol", "listSeparator"]
    alvo = next(el for el in st_raiz if etree.QName(el).localname in depois_de)
    alvo.addprevious(E("updateFields", val="true"))
    st_arv.write(str(st_path), xml_declaration=True, encoding="UTF-8", standalone=True)
json.dump({"mapa": mapa, "novos": novos, **log}, open(BASE / "log_edicao.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("edições:", len(log["edicoes"]), "renumerações:", len(log["renumeracao"]), "remissões a patentes:", len(log["patente"]))
