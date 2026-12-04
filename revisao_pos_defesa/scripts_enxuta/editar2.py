"""Segunda revisão editorial: redução do texto descritivo redundante dos capítulos 2 e 3.

Parte da versão visual (base/, cópia intocada do pacote) e grava a versão enxuta em saida/.
Cada edição localiza o parágrafo por um prefixo único do texto, confere o texto antigo e registra
o antes e o depois em log_enxuto.json, com a classificação de cada mudança.

Uso: python editar2.py
"""
import copy
import json
import shutil
import sys
from collections import Counter
from pathlib import Path

from lxml import etree

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE))
from docx_lib import q, texto, estilo, reescrever  # noqa: E402

# ------------------------------------------------------------------ texto marcado de um parágrafo
PROIBIDOS = [q("w:bookmarkStart"), q("w:fldSimple"), q("w:fldChar"), q("w:hyperlink"), q("w:drawing"),
             q("m:oMath"), q("w:footnoteReference")]
RPR_OK = {"i", "iCs", "b", "bCs", "vertAlign", "noProof", "lang"}


def marcar(p):
    """Texto com ⟨i⟩, ⟨b⟩, ⟨sub⟩ e ⟨sup⟩; devolve também propriedades de run fora do padrão."""
    out, extras = [], Counter()
    for r in p.iter(q("w:r")):
        rp = r.find(q("w:rPr"))
        fl = {"i": False, "b": False, "sub": False, "sup": False}
        if rp is not None:
            for c in rp:
                n = etree.QName(c).localname
                if n in ("i", "iCs") and c.get(q("w:val")) not in ("0", "false"):
                    fl["i"] = True
                elif n in ("b", "bCs") and c.get(q("w:val")) not in ("0", "false"):
                    fl["b"] = True
                elif n == "vertAlign":
                    fl["sub"] = c.get(q("w:val")) == "subscript"
                    fl["sup"] = c.get(q("w:val")) == "superscript"
                if n not in RPR_OK:
                    extras[n] += 1
        for c in r:
            n = etree.QName(c).localname
            if n == "t":
                s = c.text or ""
                for k in ("b", "i", "sub", "sup"):
                    if fl[k]:
                        s = f"⟨{k}⟩{s}⟨/{k}⟩"
                out.append(s)
            elif n not in ("rPr", "lastRenderedPageBreak"):
                extras["el=" + n] += 1
    s = "".join(out)
    for k in ("b", "i", "sub", "sup"):
        s = s.replace(f"⟨/{k}⟩⟨{k}⟩", "")
    return s, extras


# ------------------------------------------------------------------ classes de mudança pedidas pelo autor
CLASSES = {
    "R": "descrição redundante eliminada",
    "F": "descrição transferida para figura ou legenda",
    "T": "explicação técnica preservada e sintetizada",
    "M": "conteúdo matemático preservado",
    "N": "conteúdo que não pôde ser reduzido por ser necessário à reprodução do modelo",
}

# ------------------------------------------------------------------ edições
# tipo: "reescrever" (novo texto inteiro), "trocar" (pares velho -> novo no texto marcado),
#       "excluir" (parágrafo inteiro sai) e "estilo" (troca o pStyle).
# notas: (classe, o que mudou e onde a informação ficou preservada)
E = []


def ed(id_, secao, tipo, prefixo, novo=None, trocas=None, notas=(), estilo_=None):
    E.append(dict(id=id_, secao=secao, tipo=tipo, prefixo=prefixo, novo=novo, trocas=trocas or [],
                  notas=list(notas), estilo=estilo_))


# ============================ capítulo 2
ed("E1", "2.1", "reescrever", "O torque exigido do ombro depende do ângulo de elevação",
   "Em condição estática ou semiestática, o momento gravitacional sobre o conjunto braço-antebraço é proporcional ao "
   "seno da elevação θ (Figura 2) e atinge o pico a 90°, com o segmento perpendicular à gravidade (Grazi et al., 2020; "
   "Palazzi et al., 2022).",
   notas=[("T", "A dependência do torque com θ, a proporcionalidade ao seno e o pico a 90° ficam numa frase, com as mesmas citações."),
          ("R", "Saem a frase de abertura, que antecipava o que a Figura 2 mostra, e a de fecho (“É esse perfil que qualquer dispositivo de apoio precisa acompanhar”), retomada como requisito de projeto na seção 2.6 (curva τ(θ))."),])

ed("E2", "2.2", "reescrever", "Quanto à fonte de energia (Figura 3)",
   "Quanto à fonte de energia, os exoesqueletos são ativos (Perry; Rosen; Burns, 2007; Rahman et al., 2015), passivos ou "
   "semipassivos (Grazi et al., 2020), classes caracterizadas na Figura 3. No apoio ao ombro em contexto ocupacional, "
   "predominam os passivos, cujo estado da arte é sistematizado por Reyes et al. (2023).",
   notas=[("F", "A caracterização de cada classe (atuadores, sensores e malha de controle; elemento elástico que armazena e restitui energia; regulação mecânica sem injetar energia) está nos três quadros da Figura 3."),
          ("T", "As citações continuam ligadas às mesmas classes.")])

ed("E3", "2.3", "reescrever", "A US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018) descreve",
   "Na US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), o torque de apoio vem de um gerador de força de tração, uma mola "
   "que traciona um cabo sobre uma polia do elo que acompanha o braço (Figura 4, seção 2.6). Abaixo de um ângulo de "
   "transição (⟨i⟩toggle angle⟨/i⟩), uma protuberância junto à junta restringe o gerador de força, e o torque cai a um "
   "valor residual, o que devolve ao braço a liberdade de movimento.",
   notas=[("F", "A ligação do elo proximal à base do tronco e a articulação com o elo distal estão na chave da Figura 4 (150, 151, 152) e no esquema da Figura 7a."),
          ("T", "Ficam o princípio (mola, cabo e polia no elo do braço) e o mecanismo do ângulo de transição, com a queda do torque a um valor residual.")])

ed("E4", "2.3", "reescrever", "A EP 3 504 033 B1 (Mizera et al., 2023) trata o mesmo problema",
   "Na EP 3 504 033 B1 (Mizera et al., 2023), o elemento elástico liga uma barra apoiada na pelve diretamente a uma "
   "alavanca solidária ao braço, sem cabo nem polia (Figura 5, seção 2.6). A faixa sem torque com o braço baixado vem de "
   "um elemento de encosto junto à articulação, no qual o elástico se apoia a partir de um ângulo ajustável: na posição "
   "preferida pela patente, com esse elemento sobre o eixo de rotação, as forças dos dois trechos do elástico passam pelo "
   "eixo e não produzem torque, embora o elástico continue tracionado.",
   notas=[("R", "Sai “trata o mesmo problema por outro caminho” e a descrição do elemento rígido como transmissor, que repetia “barra apoiada na pelve”."),
          ("T", "Entra aqui “na posição preferida pela patente”, informação que estava no parágrafo do elemento 78 da seção 3.1, removido."),
          ("T", "A explicação física do torque nulo (forças dos dois trechos pelo eixo, elástico ainda tracionado) fica inteira.")])

ed("E5", "2.3", "reescrever", "Nenhum dos dois documentos, contudo, permite quantificar o torque:",
   "Nenhum dos dois documentos, contudo, permite quantificar o torque (seção 2.9), o que motiva a reconstrução geométrica "
   "adotada neste trabalho.",
   notas=[("R", "A descrição dos eixos das curvas publicadas repetia a seção 2.9 e a Figura 8."),
          ("T", "Abscissa em graus, ordenada sem unidade e, na EP, sem valores: passou para a seção 2.9, que agora cobre as três patentes.")])

ed("E6", "2.6", "trocar", "Três arquiteturas comerciais consolidaram",
   trocas=[("usa o gerador de mola, cabo e polia da US 9.889.554 B2", "usa o gerador de torque da US 9.889.554 B2")],
   notas=[("R", "“de mola, cabo e polia” repetia a seção 2.3 e a chave da Figura 4.")])

ed("E7", "2.6", "reescrever", "Nota: o funcionamento e o caminho dos cabos estão descritos na seção 3.1.",
   "Nota: na chave, os numerais de 636 a 562 seguem o caminho da força, da mola ao suporte do tronco; ao baixar o braço, "
   "o cabo 560 desenrola-se da polia primária, o par de polias gira, e o cabo 634 enrola-se no came, estendendo a mola. "
   "O esquema da transmissão está na Figura 7c; o circuito do cabo de ancoragem e o contorno do came sobre a Figura 14D "
   "da patente, na Figura 13; e o fundo do canal do came, na Figura 14.",
   notas=[("F", "O caminho dos cabos (560 de 562 à primária 564, fixado em 561; 634 do came, em 573, pela polia 630 até a mola 636, presa ao chassi) passou para a chave da Figura 6, agora ordenada pelo caminho da força e com o ponto 561."),
          ("F", "O sentido do movimento, que estava no parágrafo do exoesqueleto 3 da seção 3.1, passou para esta nota e para a seta de giro da Figura 7c.")])

ed("E8", "2.6", "trocar", "As três soluções buscam o mesmo objetivo funcional",
   trocas=[("ao longo da elevação. A Figura 7 compara, nos três mecanismos, o caminho da força, da origem no elemento "
            "elástico ao torque no ombro.", "ao longo da elevação (Figura 7).")],
   notas=[("R", "A frase sobre a Figura 7 repetia a legenda (“Caminho da força nos três mecanismos, do elemento elástico ao torque no ombro”).")])

ed("E9", "2.6", "trocar", "Nota: esquemas sem escala, com a topologia dos modelos da seção 3.4.",
   trocas=[("o elástico apoia-se no elemento 78 (regime II).",
            "o elástico apoia-se no elemento 78 (regime II). No exoesqueleto 3, a seta cinza indica o sentido em que o par "
            "de polias gira quando o braço desce (seção 3.8).")],
   notas=[("F", "Acréscimo: a nota explica a seta de giro nova da Figura 7c; a Figura 7b passou a nomear o elemento 8 como elemento distanciador, como na EP.")])

ed("E10", "2.7", "reescrever", "No dispositivo da EP 3 504 033 B1, o elástico liga diretamente",
   "No exoesqueleto 2, não há o arranjo de cabo e polia que, segundo Herder (2001), aproxima a mola da condição de "
   "comprimento livre nulo: o perfil de torque resulta da variação simultânea do comprimento do elástico e do braço de "
   "alavanca com o ângulo, e o contato com o elemento de encosto acrescenta, com o braço baixado, uma segunda "
   "configuração geométrica, de torque nulo ou reduzido (Figura 7b).",
   notas=[("R", "“o elástico liga diretamente a barra à alavanca” repetia a seção 2.3."),
          ("T", "A consequência para o balanceamento (sem comprimento livre nulo; perfil pela variação conjunta de comprimento e braço; segunda configuração no contato) fica inteira.")])

ed("E11", "2.8", "trocar", "Como tais parâmetros são fornecidos no centro de massa",
   trocas=[("demanda o teorema dos eixos paralelos, segundo o qual o momento de inércia em eixo paralelo corresponde à "
            "soma do momento no centro de massa com o produto da massa pelo quadrado da distância entre os eixos.",
            "demanda o teorema dos eixos paralelos, ou de Steiner (Equação (1), seção 3.2).")],
   notas=[("M", "O enunciado verbal do teorema repetia a Equação (1) e as definições de I⟨sub⟩O⟨/sub⟩, I⟨sub⟩cm⟨/sub⟩, M e d da seção 3.2."),
          ("T", "O texto liga os dois nomes do teorema, usados nas seções 2.8 (eixos paralelos) e 3.2 e 4.1 (Steiner).")])

ed("E12", "2.9", "reescrever", "Quando os parâmetros construtivos não são divulgados",
   "Quando os parâmetros construtivos não são divulgados pelo fabricante, resta identificá-los a partir daquilo que a "
   "patente efetivamente publica. Nas três patentes, a abscissa das curvas está em graus, mas a ordenada não tem unidade "
   "declarada e, na EP 3 504 033 B1, não tem sequer valores (Figura 8): as curvas permitem ajustar a forma do perfil, mas "
   "não convertê-lo em newton-metro sem dado adicional documentado.",
   notas=[("T", "Recebe a informação que saiu da seção 2.3 e corrige a generalização anterior (“rotulada apenas como torque”): a ordenada é “Torque” na US 9.889.554 B2, “Moment” na US 9.737.374 B2 e não tem rótulo na EP 3 504 033 B1, como diz o quadro da Figura 8.")])

# ============================ capítulo 3: abertura e seção 3.1
ed("E13", "Capítulo 3", "reescrever", "O trabalho é teórico-computacional. O procedimento",
   "O trabalho é teórico-computacional: as seções deste capítulo seguem as etapas da Figura 9, da reconstrução geométrica "
   "ao torque estático em função do ângulo, passando pela identificação dos parâmetros que a patente não publica, e "
   "tratam dos exoesqueletos 1, 2 e 3, nessa ordem, como o capítulo 4.",
   notas=[("R", "Três frases viram uma; a sequência das etapas é a da Figura 9.")])

ed("E14", "3.1", "reescrever", "No exoesqueleto 1, a geometria do gerador de torque da US 9.889.554 B2 foi reconstruída",
   "No exoesqueleto 1, o gerador de torque foi reconstruído no Autodesk Fusion sobre os desenhos da US 9.889.554 B2, "
   "sobretudo a vista em corte da Figura 42 da patente (Figura 4b), e escalado a partir de uma estimativa de medida "
   "antropométrica. A reconstrução fornece as constantes geométricas, a pose de referência e a massa, o centro de massa e "
   "o momento de inércia de cada peça (seção 4.1). Como dependem do fator de escala, da interpretação de desenhos não "
   "cotados e do material atribuído a cada peça, essas grandezas são classificadas como “medidas em CAD”, e não como "
   "dimensões ou propriedades do dispositivo comercial.",
   notas=[("N", "Ferramenta, desenho de origem, escala e a classificação “medidas em CAD” com sua justificativa são necessários para reproduzir e qualificar os dados; o parágrafo só foi enxugado.")])

ed("E15", "3.1", "reescrever", "No exoesqueleto 2, os componentes da EP 3 504 033 B1",
   "No exoesqueleto 2, o circuito do mecanismo da EP 3 504 033 B1 (Mizera et al., 2023), cujos componentes estão na "
   "Figura 5, foi fechado no modelo em CAD, com as grandezas da Tabela 5 (seção 4.1); o elemento 78, Anlageelement na "
   "patente, é chamado aqui de elemento de encosto. A planilha de composição inercial identifica o modelo como Ottobock IX "
   "Shoulder Air; como a patente não nomeia o produto, a correspondência entre esse produto, o modelo em CAD e os desenhos "
   "da patente não está documentada.",
   notas=[("F", "Ligações entre componentes (6 formado por 8 e 10, articulação 20, barra 18, cinto pélvico 16) e tipo de atuador (mola de tração na Figura 1 da patente, cabo ou fio elástico na Figura 18): Nota da Figura 5, que já trazia essas informações."),
          ("R", "“da Ottobock” repetia a seção 2.6. A força aplicada fora do eixo da articulação está na seção 2.3 (alavanca solidária ao braço), na seção 3.4 (alavanca OP de comprimento ⟨i⟩e⟨/i⟩) e na seção 3.10 (⟨i⟩e⟨/i⟩⟨sub⟩c⟨/sub⟩ como excentricidade)."),
          ("T", "Do parágrafo do elemento 78, removido: o nome Anlageelement e o termo adotado ficam aqui; o contato a partir de um ângulo, na seção 2.3 e na Figura 5b; a posição preferida sobre o eixo, na seção 2.3."),
          ("N", "A ressalva sobre a correspondência entre produto, modelo em CAD e patente fica inteira.")])

ed("E16", "3.1", "excluir", "O elemento 78, chamado na patente de Anlageelement",
   notas=[("T", "Conteúdo redistribuído: ver E15 e E4.")])

ed("E17", "3.1", "reescrever", "No exoesqueleto 3, nas Figuras 14C e 14D da US 9.737.374 B2",
   "No exoesqueleto 3, a US 9.737.374 B2 (Doyle, 2017) não traz cotas do mecanismo nem a rigidez e o comprimento livre da "
   "mola: os desenhos das Figuras 14C, 14D, 15A e 15B da patente são a única fonte geométrica, e a Figura 16 da patente "
   "traz, sem unidade na ordenada, o momento do dispositivo (AASM), o do peso do braço (AWM) e o resultante (RM) em função "
   "do ângulo Θ do apoio de braço (Figura 8c; seção 3.3). A polia secundária 570, solidária à primária 564, é o came "
   "(Figura 6b), cujo canal a patente divide em três zonas: na Z10, o raio é constante; na Z11, ele diminui continuamente; "
   "e na Z12, o canal forma um trecho reto.",
   notas=[("F", "O caminho dos cabos 560 e 634 pelas polias 564, 570 e 630 até a mola 636, com as fixações 561, 562 e 573 e o pino 572, ficou na chave da Figura 6 (ordenada pelo caminho da força) e no esquema da Figura 7c; o sentido do movimento, na Nota da Figura 6 e na seta da Figura 7c."),
          ("R", "“da Levitate” repetia a seção 2.6; a definição de Θ (eixo maior com a horizontal, positivo acima) repetia a seção 3.3, onde continua."),
          ("N", "Ausência de cotas, rigidez e comprimento livre, desenhos que servem de fonte, curvas AASM, AWM e RM e a definição de cada zona do came ficam no texto: delimitam o que o modelo pode identificar."),
          ("T", "Os parágrafos do caminho dos cabos e do came foram fundidos num só.")])

ed("E18", "3.1", "excluir", "A secundária 570 é o came (Figura 6b).",
   notas=[("T", "Fundido em E17.")])

ed("E19", "3.1", "reescrever", "O modelo é plano e representa só a rotação",
   "O modelo é plano e representa só a rotação do apoio de braço em torno do eixo do pivô 584. O circuito do mecanismo "
   "foi fechado no modelo em CAD deste trabalho, na pose da Figura 14D da patente, com as grandezas da Tabela 7 (seção 4.1).",
   notas=[("N", "Hipótese de modelo plano, pose de referência e origem das grandezas ficam no texto.")])

# ============================ seção 3.2
ed("E20", "3.2", "reescrever", "No exoesqueleto 2, o membro humano é o de referência",
   "No exoesqueleto 2, o membro de referência fica em série a partir de O, e o momento de inércia de cada segmento no "
   "centro de massa é M⟨sub⟩s⟨/sub⟩ (k L)⟨sup⟩2⟨/sup⟩, com k o raio de giração transversal em fração do comprimento L. Os "
   "resultados, na Tabela 6 (seção 4.1), coincidem com os da planilha de composição inercial.",
   notas=[("R", "“o transporte ao eixo da articulação 20 usa o teorema de Steiner” repetia a primeira frase da seção 3.2, que vale para os três modelos."),
          ("M", "A expressão M⟨sub⟩s⟨/sub⟩ (k L)⟨sup⟩2⟨/sup⟩ e a definição de k e L ficam.")])

ed("E21", "3.2", "reescrever", "No exoesqueleto 3, o membro superior é o de referência",
   "No exoesqueleto 3, o membro de referência fica alinhado ao eixo maior do apoio de braço, com o centro do ombro "
   "admitido no eixo do pivô 584. O artigo de Okabe, Brittes e Brito (2026), que usa a curva desta patente numa simulação "
   "multicorpos, adota massas que correspondem às frações de de Leva (1996) para 82,8 kg de massa corporal; esse membro "
   "entra só na comparação da seção 4.8.",
   notas=[("R", "Sai a repetição do teorema de Steiner (primeira frase da seção 3.2)."),
          ("N", "As hipóteses de alinhamento e de centro do ombro no pivô 584 ficam.")])

# ============================ seção 3.3
ed("E22", "3.3", "reescrever", "Os três mecanismos são tratados como planos",
   "Os três mecanismos são tratados como planos, com origem O no eixo de rotação do braço e as convenções angulares da "
   "Figura 10. Os ângulos são medidos a partir de +x, no sentido anti-horário, com u(x) = (cos x, sin x); os comprimentos "
   "estão em milímetros, e os ângulos entram em graus, com uma única conversão para radianos dentro das contas.",
   notas=[("R", "A frase final, que anunciava a Figura 10, foi incorporada à primeira."),
          ("M", "A definição de u(x) fica aqui e passa a ser a única do capítulo (ver E35).")])

ed("E23", "3.3", "reescrever", "No exoesqueleto 1, a origem O fica no eixo da junta (pivô).",
   "No exoesqueleto 1, a variável independente é q, o ângulo interno θ* entre os elos referido ao desenho:",
   notas=[("R", "“a origem O fica no eixo da junta (pivô)” repetia a primeira frase da seção 3.3 e a Nota da Figura 11.")])

ed("E24", "3.3", "reescrever", "No exoesqueleto 2, a origem O fica no eixo da articulação 20",
   "No exoesqueleto 2, O fica no eixo da articulação 20, com eixo x anterior e eixo y para cima, e a variável "
   "independente é q, a direção da alavanca OP, de comprimento ⟨i⟩e⟨/i⟩ (seção 3.4). A anteversão do braço, "
   "θ⟨sub⟩el⟨/sub⟩, de 0° com o braço pendente e 90° com o braço horizontal à frente, é a abscissa das Figuras 16 e 17 da "
   "patente e dispensa conversão em elevação anatômica. O modelo iguala o giro do elemento de apoio do braço em relação à "
   "barra 18 à anteversão, o que supõe o eixo da articulação 20 no centro do ombro e a barra 18 fixa em relação ao tronco; "
   "a patente não garante essa condição, e as comparações angulares com as Figuras 16 e 17 da patente dependem dessa "
   "hipótese.",
   notas=[("T", "Três parágrafos curtos viram um; “admitido coincidente com o centro do ombro” estava repetido na hipótese da última frase, que fica."),
          ("N", "Referencial, variável independente, definição de θ⟨sub⟩el⟨/sub⟩ e a hipótese com seu limite de validade ficam.")])

ed("E25", "3.3", "excluir", "A variável independente é q, a direção da alavanca, representada",
   notas=[("T", "Fundido em E24.")])
ed("E26", "3.3", "excluir", "O modelo admite que o giro do elemento de apoio do braço",
   notas=[("T", "Fundido em E24.")])

ed("E27", "3.3", "reescrever", "em que qpose é a direção de OP na pose do CAD",
   "em que q⟨sub⟩pose⟨/sub⟩ é a direção de OP na pose do CAD e θ⟨sub⟩b,pose⟨/sub⟩ = 7,962°, o ângulo do braço com a "
   "horizontal nessa pose, positivo acima dela, com o sinal conferido no CAD (Tabela 5). O torque τ é positivo no sentido "
   "anti-horário, o de θ⟨sub⟩el⟨/sub⟩ crescente, e τ > 0 assiste a subida do braço; o torque do peso tem sinal oposto na "
   "faixa de 0° a 180°.",
   notas=[("M", "Definições de q⟨sub⟩pose⟨/sub⟩ e θ⟨sub⟩b,pose⟨/sub⟩, valor e sinal conferido, e a convenção de sinal do torque ficam; três parágrafos viram um.")])

ed("E28", "3.3", "excluir", "O torque τ é positivo no sentido anti-horário, que é o de θel",
   notas=[("T", "Fundido em E27.")])
ed("E29", "3.3", "excluir", "O ângulo θb,pose = 7,962° é positivo",
   notas=[("T", "Fundido em E27.")])

ed("E30", "3.3", "excluir", "No exoesqueleto 3, a origem O fica no eixo do pivô 584",
   notas=[("T", "Fundido em E31.")])

ed("E31", "3.3", "reescrever", "A variável independente é q, o ângulo entre C2 e a horizontal",
   "No exoesqueleto 3, O fica no eixo do pivô 584, no referencial do CAD, que é o das Figuras 14C e 14D da patente girado "
   "de 180°, e a variável independente é q, o ângulo entre C⟨sub⟩2⟨/sub⟩ (seção 3.4) e a horizontal, de 61,724° na pose "
   "do CAD, que cresce quando o braço desce. A abscissa da Figura 16 da patente é Θ, o ângulo do eixo maior do apoio de "
   "braço com a horizontal, positivo acima dela; a elevação a partir do braço pendente é Θ + 90°, e a comparação com o "
   "peso do membro supõe o braço alinhado ao eixo maior e o centro do ombro no pivô 584. No CAD, o eixo maior fica "
   "26,741° além de C⟨sub⟩2⟨/sub⟩, no sentido em que q cresce, e, portanto,",
   notas=[("M", "Referencial, q, Θ, a relação Θ + 90° e a defasagem de 26,741° que leva à Equação (7) ficam."),
          ("N", "A hipótese da comparação com o peso (braço no eixo maior, ombro no pivô 584) fica.")])

ed("E32", "3.3", "reescrever", "e a pose do CAD está em Θ = −88,465°.",
   "e a pose do CAD está em Θ = −88,465°. As propriedades de massa da seção 3.2 estão em outro referencial, o da peça, que "
   "é o da Figura 14D da patente girado, e os ângulos a⟨sub⟩i⟨/sub⟩ são medidos a partir do eixo maior. O torque τ é "
   "positivo no sentido anti-horário, o de Θ crescente, e τ > 0 assiste a subida do braço; o torque do peso tem sinal "
   "oposto.",
   notas=[("M", "Convenção de sinal fundida ao parágrafo anterior, sem mudança.")])

ed("E33", "3.3", "excluir", "O torque τ é positivo no sentido anti-horário, que é o de Θ crescente",
   notas=[("T", "Fundido em E32.")])

# ============================ seção 3.4
ed("E34", "3.4", "reescrever", "No exoesqueleto 1, a cinemática do gerador de torque é descrita",
   "No exoesqueleto 1, o circuito vetorial do gerador de torque passa pelo pivô O, pela ancoragem A do cabo, pelo ponto T "
   "em que o cabo tangencia o tambor e pelo centro D do tambor e volta a O pelo elo (Figura 11). O vetor fixo de O a A, "
   "no referencial do desenho, é",
   notas=[("M", "Pontos e ordem do circuito ficam; os trechos (s de A a T, R, C) são definidos logo após a Equação (9), como antes."),
          ("R", "“a cinemática é descrita por um circuito vetorial fechado, percorrido…” vira “o circuito passa por…”.")])

ed("E35", "3.4", "trocar", "em que h e p são as componentes desse vetor",
   trocas=[("Com u(x) = (cos x, sin x) e u⟨sub⟩⊥⟨/sub⟩(x) = (−sin x, cos x), o fechamento",
            "Com u⟨sub⟩⊥⟨/sub⟩(x) = (−sin x, cos x), o fechamento")],
   notas=[("M", "u(x) já está definido na seção 3.3; fica só a definição nova, u⟨sub⟩⊥⟨/sub⟩.")])

ed("E36", "3.4", "excluir", "A Figura 11 sobrepõe esse circuito à Figura 42",
   notas=[("F", "Alinhamento pelo pivô 151 e pelo centro do tambor 183, pose de referência e cotas usadas para desenhar B (h = H⟨sub⟩CAD⟨/sub⟩ = 34,785 mm, de 151 ao longo do 150 até antes do 176; p = 3,155 mm, a 90°, até o 176): Nota da Figura 11, que já trazia o alinhamento; p também está na Tabela 3.")])

ed("E37", "3.4", "reescrever", "Nota: desenho da patente em cinza. O é o pivô",
   "Nota: desenho da patente em cinza, na pose de referência. O é o pivô, A a ancoragem do cabo, D o centro do tambor e T "
   "o ponto de tangência. O vetor B foi desenhado com h = H⟨sub⟩CAD⟨/sub⟩ = 34,785 mm, medida de 151 ao longo do 150 até "
   "antes do 176, e p = 3,155 mm, a 90°, até o 176, onde fica A; as duas componentes estão tracejadas. O desenho foi "
   "alinhado pelo pivô 151 (O) e pelo centro do tambor 183 (D), que por isso coincidem por construção; a posição de A no "
   "176 é o que a sobreposição testa. Com h = H⟨sub⟩CAL⟨/sub⟩ = 22,701 mm, valor adotado no modelo, A fica 12,084 mm "
   "abaixo, sobre a perna h. O painel da direita amplia a região do pivô, onde se distinguem o vetor B e o braço m.",
   notas=[("F", "Recebe a pose e as cotas usadas para desenhar B, que estavam no texto (E36).")])

ed("E38", "3.4", "reescrever", "No exoesqueleto 2, a ancoragem A do elástico fica na barra 18",
   "No exoesqueleto 2, a ancoragem A do elástico fica na barra 18, e P, no pino do rasgo da alavanca solidária ao braço "
   "(Figura 12). No CAD, o elástico prende-se a uma peça articulada nesse pino (C⟨sub⟩3⟨/sub⟩ e β⟨sub⟩c⟨/sub⟩ na "
   "Tabela 5); por ser articulada, a peça se alinha ao elástico, e a força age no pino, como na Figura 22 da patente. A "
   "alavanca é, assim, o segmento OP, de comprimento ⟨i⟩e⟨/i⟩ = e⟨sub⟩c⟨/sub⟩ = 34,785 mm e direção q, e a peça só entra "
   "para fechar o circuito com o comprimento do elástico medido no CAD (seção 4.1). O vetor fixo de A a O e as posições de "
   "P e do centro do elemento 78 são",
   notas=[("F", "C⟨sub⟩3⟨/sub⟩ = 14,907 mm e β⟨sub⟩c⟨/sub⟩ = −49,647° ficam na Tabela 5, já citada."),
          ("N", "A justificativa de a força agir no pino (peça articulada) e o papel da peça no fechamento ficam, porque definem o ponto de aplicação usado no modelo.")])

ed("E39", "3.4", "excluir", "A Figura 12 sobrepõe esses circuitos à Figura 22 da patente",
   notas=[("R", "A primeira frase repetia a legenda da Figura 12."),
          ("F", "As anteversões lidas no desenho (96,5° e −2,2°) e os pontos de alinhamento (centro da articulação 20 e extremidade inferior do elástico junto à braçadeira da barra 18) foram para a Nota da Figura 12.")])

ed("E40", "3.4", "trocar", "Nota: desenho da patente em cinza, girado para a orientação de leitura. Regime I",
   trocas=[("Em cada pose, O e A coincidem por construção, porque o desenho foi alinhado por esses dois pontos; só P e o "
            "elemento 78 testam o modelo.",
            "Em cada pose, o modelo foi calculado na anteversão lida no desenho, θ⟨sub⟩el⟨/sub⟩ = 96,5° com o braço "
            "elevado e −2,2° com o braço baixado, e alinhado pelo centro da articulação 20 (O) e pela extremidade inferior "
            "do elástico desenhado, junto à braçadeira da barra 18 (A); esses dois pontos coincidem por construção, e só P "
            "e o elemento 78 testam o modelo.")],
   notas=[("F", "Recebe as anteversões e os pontos de alinhamento que estavam no texto (E39).")])

ed("E41", "3.4", "reescrever", "No exoesqueleto 3, o cabo 560 fecha um circuito vetorial",
   "No exoesqueleto 3, o cabo 560 fecha o circuito da Figura 13, em que O é o pivô 584, A o ponto de ancoragem 562, D o "
   "pino 572 e T o ponto em que o cabo deixa a polia primária. No referencial do CAD, os vetores do circuito são "
   "O − A = C⟨sub⟩1⟨/sub⟩ u(γ), fixo no suporte; D − O = C⟨sub⟩2⟨/sub⟩ u(180° − q), solidário ao chassi; "
   "T − D = R u(φ), com R o raio da primária; e A − T = S u(θ), com S o vão livre do cabo. O circuito fechado, "
   "S u(θ) + R u(φ) + C⟨sub⟩2⟨/sub⟩ u(180° − q) + C⟨sub⟩1⟨/sub⟩ u(γ) = 0, tem as componentes",
   notas=[("M", "As extremidades e o sentido de cada vetor passam a ser dados pela própria relação vetorial (O − A, D − O, T − D, A − T), no lugar de “de A a O”, “de O a D”…; a legenda da Figura 13 traz as mesmas extremidades."),
          ("R", "“fecha um circuito vetorial com o suporte e o chassi” e a lista dos pontos em frases separadas foram condensados."),
          ("N", "Correspondência entre pontos e numerais, referencial do CAD e direção de cada vetor ficam: sem eles o circuito não se reproduz.")])

ed("E42", "3.4", "reescrever", "O mecanismo tem um grau de liberdade",
   "O mecanismo tem um grau de liberdade: a variável primária é q, e as secundárias são S e φ, porque o cabo sai tangente "
   "à polia, com θ = φ + σ 90°, e a tangência elimina uma incógnita, não uma equação; o lado σ = −1, isto é, "
   "θ = φ − 90°, é o confirmado na pose do CAD. Com d = A − D, a solução é fechada:",
   notas=[("M", "A condição de tangência estava em dois parágrafos (antes e depois da Figura 13); agora fica num só, com σ e o lado confirmado no CAD.")])

ed("E43", "3.4", "reescrever", "O cabo 560 deixa a polia primária tangente a ela",
   "O vetor de O a T é",
   notas=[("M", "A tangência θ = φ + σ 90° e o lado σ = −1 foram para E42.")])

# ============================ seções 3.5 a 3.8
ed("E44", "3.5", "reescrever", "No exoesqueleto 1, a mola é tracionada pelo cabo",
   "No exoesqueleto 1, admitido o cabo inextensível, a extensão da mola acompanha a variação do caminho total do cabo, "
   "soma do vão livre s com o arco enrolado no tambor, que varia com o ângulo porque o vão livre gira em relação ao elo "
   "distal. Sendo ψ o ângulo entre a direção do cabo e a do elo, reduzido ao intervalo (−π, π),",
   notas=[("F", "“a mola é tracionada pelo cabo, que vai da ancoragem até o tambor, onde se enrola” é o que mostram a Figura 7a e a chave da Figura 4."),
          ("N", "A hipótese de cabo inextensível, a composição do caminho e a definição de ψ ficam.")])

ed("E45", "3.5", "reescrever", "No exoesqueleto 3, a força da mola chega ao cabo 560 pelo par de polias. O cabo da mola",
   "No exoesqueleto 3, a força da mola chega ao cabo 560 pelo par de polias, que gira sem atrito em torno de D. Com "
   "F⟨sub⟩s⟨/sub⟩ a tração no cabo da mola e r o raio efetivo da secundária, isto é, a distância de D à linha do cabo 634, "
   "o equilíbrio de momentos do par em torno de D dá F⟨sub⟩a⟨/sub⟩ R = F⟨sub⟩s⟨/sub⟩ r.",
   notas=[("F", "O trajeto do cabo 634, da secundária à polia 630, está na chave da Figura 6 e na Figura 7c."),
          ("M", "A hipótese sem atrito, a definição de r e o equilíbrio F⟨sub⟩a⟨/sub⟩ R = F⟨sub⟩s⟨/sub⟩ r ficam.")])

ed("E46", "3.5", "trocar", "Por simplificação, a polia de reversão 630",
   trocas=[("A mola, cuja rigidez e cujo comprimento livre a patente não informa, entra como mola linear",
            "A mola entra como mola linear"),
           ("medida na Figura 14D, como", "medida na Figura 14D da patente, como")],
   notas=[("R", "Que a patente não informa rigidez nem comprimento livre está na seção 3.1.")])

ed("E47", "3.7", "reescrever", "No exoesqueleto 1, o torque estático do peso do conjunto braço-exoesqueleto",
   "No exoesqueleto 1, o cálculo não usa K, X⟨sub⟩pose⟨/sub⟩ nem h: o centro de massa (x⟨sub⟩cm⟨/sub⟩, "
   "y⟨sub⟩cm⟨/sub⟩) do conjunto braço-exoesqueleto, dado na pose de referência no referencial do desenho (Tabela 4), gira "
   "com o elo, e o desenho gira ainda α + 90° − θ⟨sub⟩off⟨/sub⟩ = −22,589° para alinhar sua vertical com a da "
   "configuração calibrada:",
   notas=[("R", "“calculado de forma independente da cadeia do cabo” repetia a primeira frase da seção 3.7."),
          ("M", "Os parâmetros que não entram no cálculo, o referencial e o giro de −22,589° ficam.")])

ed("E48", "3.8", "trocar", "No exoesqueleto 3, o equilíbrio é escrito pelo trabalho virtual",
   trocas=[("No exoesqueleto 3, o equilíbrio é escrito pelo trabalho virtual num giro δq, em radianos, em que o apoio de "
            "braço gira δΘ = −δq (Equação (7)). Realizam trabalho a tração do cabo 560, que atua em T, o peso do conjunto "
            "e o torque τ⟨sub⟩u⟨/sub⟩ do usuário.",
            "No exoesqueleto 3, num giro δq, em radianos, o apoio de braço gira δΘ = −δq (Equação (7)), e a força "
            "elástica que realiza trabalho é a tração F⟨sub⟩a⟨/sub⟩ do cabo 560, aplicada em T (seção 3.4).")],
   notas=[("R", "Que o equilíbrio é escrito pelo trabalho virtual e que o peso e τ⟨sub⟩u⟨/sub⟩ realizam trabalho está na primeira frase da seção 3.8, que vale para os três mecanismos."),
          ("M", "δΘ = −δq e o ponto de aplicação da força ficam; a dedução de δθ⟨sub⟩p⟨/sub⟩ e δx segue igual.")])

ed("E49", "3.8", "trocar", "A rotação das polias também sai do enrolamento",
   trocas=[("em que w é o arco enrolado de T a 561,",
            "em que w é o arco enrolado de T ao ponto 561, onde o cabo se prende à primária,"),
           ("medido na Figura 14D (seção 4.1)", "medido na Figura 14D da patente (seção 4.1)")],
   notas=[("T", "Acréscimo: o numeral 561 aparecia sem definição; que o cabo 560 se prende à primária vinha do parágrafo do caminho dos cabos (E17), e a chave da Figura 6 passou a trazer o 561.")])

# ============================ seções 3.9 a 3.11
ed("E50", "3.9", "trocar", "No exoesqueleto 2, as Figuras 16 e 17 da EP 3 504 033 B1 são apresentadas",
   trocas=[("A abscissa é o ângulo de anteversão, com escala de 0° a 180° e grade a cada 20°. A ordenada não tem rótulo nem "
            "valores, apenas linhas de grade: há cinco divisões acima da linha de razão nula e uma abaixo.",
            "A abscissa, a anteversão de 0° a 180°, tem grade a cada 20°, e a ordenada, sem rótulo nem valores, tem cinco "
            "divisões acima da linha de razão nula e uma abaixo.")],
   notas=[("N", "A escala e as divisões da grade são necessárias para reproduzir a digitalização; só a redação foi condensada.")])

ed("E51", "3.9", "trocar", "As três curvas foram geradas com o mesmo atuador e pré-tensões diferentes",
   trocas=[("As três curvas foram geradas com o mesmo atuador e pré-tensões diferentes; admite-se que a geometria e a "
            "rigidez sejam as mesmas nas três,",
            "Admite-se que as três curvas, de pré-tensões diferentes, tenham a mesma geometria e a mesma rigidez,")],
   notas=[("R", "Que as três curvas vêm de um único atuador, com pré-tensões diferentes, está no parágrafo “Segundo a patente, as três curvas…”, da mesma seção."),
          ("N", "A hipótese de geometria e rigidez iguais e o teste pela coincidência dos fatores G⟨sub⟩i⟨/sub⟩ ficam.")])

ed("E52", "3.10", "trocar", "Em cada mecanismo, o parâmetro geométrico que pode ser pré-configurado durante o uso foi varrido",
   trocas=[("foi varrido, com os demais congelados. A varredura", "foi varrido, com os demais congelados (Tabela 2). A varredura"),
           (" A Tabela 2 resume o parâmetro varrido, a faixa, as grandezas congeladas e os critérios de cada mecanismo.", "")],
   notas=[("R", "A frase final repetia a legenda da Tabela 2.")])

ed("E53", "3.10", "reescrever", "No exoesqueleto 1, para separar o que a curva extraída informa sobre h",
   "No exoesqueleto 1, a varredura de h separa o que a curva extraída informa sobre h do que a geometria impõe. Na malha "
   "de h (Tabela 2), a cota do CAD, 34,785 mm, já é um dos nós, e por isso o acréscimo de H⟨sub⟩CAL⟨/sub⟩ e "
   "H⟨sub⟩CAD⟨/sub⟩ resulta em 10.402 valores distintos. K não é reidentificado em cada h, e a referência s⟨sub⟩0⟨/sub⟩(h) "
   "da Equação (37) é recalculada para manter X⟨sub⟩pose⟨/sub⟩ e, com ela, a pré-tensão de montagem: essa escolha de "
   "modelagem isola o efeito de h do efeito da montagem.",
   notas=[("F", "Faixa de 8 a 60 mm, passo de 0,005 mm, K = 174,68 e X⟨sub⟩pose⟨/sub⟩ = 37,383 mm: Tabela 2."),
          ("N", "Objetivo da varredura, motivo de 10.402 valores, regra de recálculo de s⟨sub⟩0⟨/sub⟩(h) e sua justificativa ficam; dois parágrafos viram um.")])

ed("E54", "3.10", "excluir", "Ao variar h, a referência s0(h) da Equação (37)",
   notas=[("T", "Fundido em E53.")])

ed("E55", "3.10", "reescrever", "No exoesqueleto 2, o comprimento ec, do pivô ao pino do rasgo",
   "No exoesqueleto 2, varreu-se e⟨sub⟩c⟨/sub⟩, a distância do pivô ao pino do rasgo da alavanca, que é a excentricidade "
   "do ponto de aplicação, um dos parâmetros de ajuste previstos na patente e objeto da Figura 17 da patente; com "
   "s⟨sub⟩0⟨/sub⟩ e K congelados, o elástico é o mesmo em toda a varredura (Tabela 2).",
   notas=[("F", "s⟨sub⟩0⟨/sub⟩ = 300,750 mm, K = 2,55 N/mm, faixa de 20 a 50 mm, passo de 0,05 mm, 602 valores e as demais grandezas da Tabela 5: Tabela 2."),
          ("N", "A justificativa da escolha de e⟨sub⟩c⟨/sub⟩ e a consequência de congelar s⟨sub⟩0⟨/sub⟩ e K ficam.")])

ed("E56", "3.10", "reescrever", "No exoesqueleto 3, o giro do came em relação à primária pode ser pré-configurado",
   "No exoesqueleto 3, varreu-se o giro do came em relação à primária, que pode ser pré-configurado na montagem, é a "
   "grandeza menos certa da cadeia, porque os dois desenhos discordam (seção 4.1), e decide em que zona o cabo da mola "
   "sai em cada Θ. Em cada giro, repetiu-se o ajuste da seção 3.9; só valem os giros em que o cabo da mola sai do canal em "
   "toda a faixa do ajuste, entre as duas pontas do rebaixo onde fica a âncora 573, e as marcas das zonas na Figura 16 da "
   "US 9.737.374 B2 não entram no ajuste e servem de conferência.",
   notas=[("F", "Faixa de −120° a +40° em relação à Figura 14D da patente, passo de 1° e grandezas da Tabela 7: Tabela 2."),
          ("N", "As três justificativas da escolha do parâmetro, o critério de validade e o papel das marcas das zonas ficam.")])

ed("E57", "3.11", "trocar", "No exoesqueleto 2, as verificações são asserções",
   trocas=[(" A identificação pelo espaçamento entre as curvas é conferida pelo teste sintético da seção 3.9.", "")],
   notas=[("R", "O teste sintético da identificação está descrito na seção 3.9.")])

# ============================ capítulo 4: repetições da reconstrução e dos métodos
ed("E58", "4.2", "trocar", "No exoesqueleto 3, foram extraídos 106 pontos de cada curva",
   trocas=[("No exoesqueleto 3, foram extraídos 106 pontos de cada curva da Figura 16 da US 9.737.374 B2, um por grau de "
            "Θ = −75° a 30°; a RM foi mantida em 101 deles,",
            "No exoesqueleto 3, a RM foi mantida em 101 dos 106 pontos extraídos de cada curva,")],
   notas=[("R", "A digitalização, um ponto por grau de Θ = −75° a 30°, está descrita na seção 3.9."),
          ("T", "Os resultados da extração ficam inteiros.")])

ed("E59", "4.2", "trocar", "A Figura 16 da US 9.737.374 B2, porém, não é só um traçado",
   trocas=[("A Figura 16 da US 9.737.374 B2, porém, não é só um traçado: cada curva tem 27 marcadores, de Θ = −74° a 30°, "
            "a cada 4°, e a linha entre eles apenas os liga. Os marcadores são os dados que a patente publica; seus valores "
            "foram lidos no mesmo traçado, e 76 dos 80 com leitura",
            "Nos marcadores da Figura 16 da patente (seção 3.9), 76 dos 80 com leitura")],
   notas=[("R", "Número e posição dos marcadores e o fato de serem os dados publicados estão na seção 3.9."),
          ("T", "Os resultados nos marcadores ficam inteiros.")])

ed("E60", "4.7", "excluir", "Em cada mecanismo, foi varrido o parâmetro geométrico que pode ser pré-configurado durante o uso, com os demais congelados (seção 3.10)",
   notas=[("R", "Repetia a seção 3.10 e a Tabela 2.")])

ed("E61", "4.7", "estilo", "No exoesqueleto 1, a família de curvas para sete valores de h", estilo_="Primeiropargrafo",
   notas=[("T", "Passa a ser o primeiro parágrafo da seção 4.7.")])

ed("E62", "4.7", "trocar", "No exoesqueleto 3, o ajuste foi repetido com o came girado",
   trocas=[("No exoesqueleto 3, o ajuste foi repetido com o came girado de −120° a +40° em relação ao desenho, de grau em "
            "grau (Figura 24a), e o cabo da mola sai do canal em toda a faixa entre −86° e +40°;",
            "No exoesqueleto 3, o cabo da mola sai do canal em toda a faixa do ajuste para giros do came entre −86° e +40° "
            "(Figura 24a);"),
           ("da desenhada nas Figuras 14C e 14D, com", "da desenhada nas Figuras 14C e 14D da patente, com")],
   notas=[("R", "Faixa e passo do giro estão na seção 3.10 e na Tabela 2."),
          ("T", "Os resultados ficam inteiros.")])

# ------------------------------------------------------------------ imagens substituídas
IMAGENS = {  # legenda (prefixo) -> PNG novo
    "Figura 6 – Componentes do exoesqueleto 3": BASE / "figs/out/fig_painel_exo3.png",
    "Figura 7 – Caminho da força nos três mecanismos": BASE / "figs/out/fig_principio.png",
}


def main():
    saida = BASE / "saida"
    if saida.exists():
        shutil.rmtree(saida)
    shutil.copytree(BASE / "base", saida)
    doc_path = saida / "word" / "document.xml"
    arv = etree.parse(str(doc_path))
    corpo = arv.getroot().find(q("w:body"))
    todos = [p for p in corpo.iter(q("w:p")) if not (estilo(p) or "").startswith(("ndicedeilustraes", "Sumrio"))]

    def achar(prefixo):
        cand = [p for p in todos if p.getparent() is not None and texto(p).startswith(prefixo)]
        if len(cand) != 1:
            raise SystemExit(f"prefixo encontrado {len(cand)} vezes: {prefixo!r}")
        return cand[0]

    log = []
    for e in E:
        p = achar(e["prefixo"])
        antes, extras = marcar(p)
        if extras:
            raise SystemExit(f"{e['id']}: propriedades de run fora do padrão {dict(extras)}")
        reg = dict(id=e["id"], secao=e["secao"], tipo=e["tipo"], estilo=estilo(p) or "Normal",
                   antes=antes, depois=None, notas=e["notas"])
        if e["tipo"] == "reescrever":
            reescrever(p, e["novo"])
            reg["depois"] = e["novo"]
        elif e["tipo"] == "trocar":
            novo = antes
            for velho, nv in e["trocas"]:
                if novo.count(velho) != 1:
                    raise SystemExit(f"{e['id']}: trecho encontrado {novo.count(velho)} vezes: {velho!r}")
                novo = novo.replace(velho, nv)
            reescrever(p, novo)
            reg["depois"] = novo
        elif e["tipo"] == "excluir":
            for tag in PROIBIDOS:
                if p.find(".//" + tag) is not None:
                    raise SystemExit(f"{e['id']}: parágrafo a excluir tem elemento protegido {tag}")
            p.getparent().remove(p)
        elif e["tipo"] == "estilo":
            ppr = p.find(q("w:pPr"))
            if ppr is None:
                ppr = etree.Element(q("w:pPr"))
                p.insert(0, ppr)
            pst = ppr.find(q("w:pStyle"))
            if pst is None:
                pst = etree.Element(q("w:pStyle"))
                ppr.insert(0, pst)
            pst.set(q("w:val"), e["estilo"])
            reg["depois"] = antes
            reg["estilo_novo"] = e["estilo"]
        for marca in ("⟨tab⟩", "⟨br⟩"):
            if reg["depois"] and marca in reg["depois"]:
                raise SystemExit(f"{e['id']}: marca não suportada {marca}")
        log.append(reg)

    # imagens: acha a mídia pela legenda e troca o PNG (mesmo tamanho em pixels, mesma proporção)
    rels = etree.parse(str(saida / "word" / "_rels" / "document.xml.rels"))
    alvo = {r.get("Id"): r.get("Target") for r in rels.getroot()}
    ps = list(corpo.iter(q("w:p")))
    from PIL import Image
    for leg, png in IMAGENS.items():
        i = next(k for k, p in enumerate(ps) if estilo(p) == "Legenda" and texto(p).startswith(leg))
        blip = next(ps[j].find(".//" + q("a:blip")) for j in range(i + 1, i + 3) if ps[j].find(".//" + q("a:blip")) is not None)
        destino = saida / "word" / alvo[blip.get(q("r:embed"))]
        a, b = Image.open(destino).size, Image.open(png).size
        if a != b:
            raise SystemExit(f"tamanho diferente para {leg}: {a} contra {b}")
        shutil.copyfile(png, destino)
        print("imagem substituída:", leg, "->", destino.name)

    arv.write(str(doc_path), xml_declaration=True, encoding="UTF-8", standalone=True)
    json.dump({"classes": CLASSES, "edicoes": log}, open(BASE / "log_enxuto.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(len(log), "edições aplicadas:", Counter(r["tipo"] for r in log))


if __name__ == "__main__":
    main()
