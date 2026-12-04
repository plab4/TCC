"""Gera Comparacao_Antes_e_Depois.md a partir de log_enxuto.json e de metricas.txt.

Uso: python gerar_comparacao.py <saída.md>
"""
import html
import json
import re
import sys
import zipfile
from collections import OrderedDict
from pathlib import Path

from lxml import etree

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE))
from docx_lib import q, texto, estilo  # noqa: E402

log = json.load(open(BASE / "log_enxuto.json", encoding="utf-8"))
CLASSES = log["classes"]
SIGLA = {"R": "Descrição redundante eliminada", "F": "Transferida para figura, legenda ou tabela",
         "T": "Explicação técnica preservada e sintetizada", "M": "Conteúdo matemático preservado",
         "N": "Não reduzível: necessário à reprodução do modelo"}

# títulos das seções, lidos da versão visual
corpo = etree.fromstring(zipfile.ZipFile(BASE / "../visual/teste6.docx").read("word/document.xml")).find(q("w:body"))
TITULO = {}
for p in corpo.iter(q("w:p")):
    t = texto(p)
    if estilo(p) == "Ttulo2":
        m = re.match(r"(\d+\.\d+)\s*(.*)", t)
        TITULO[m.group(1)] = f"{m.group(1)} {m.group(2).strip()}"
TITULO["Capítulo 3"] = "Capítulo 3, abertura"


def md(s):
    """Texto marcado com ⟨i⟩, ⟨b⟩, ⟨sub⟩ e ⟨sup⟩ para Markdown com HTML em linha."""
    s = html.escape(s, quote=False).replace("*", "\\*")
    for k, tag in (("i", "i"), ("b", "b"), ("sub", "sub"), ("sup", "sup")):
        s = s.replace(f"⟨{k}⟩", f"<{tag}>").replace(f"⟨/{k}⟩", f"</{tag}>")
    return s


def palavras(s):
    return len(re.sub(r"⟨/?(?:i|b|sub|sup)⟩", "", s or "").split())


metricas = (BASE / "metricas.txt").read_text(encoding="utf-8")
def linha_tabela(l):
    """Linha da tabela de métricas com vírgula decimal e sinal de menos; a linha separadora fica como está."""
    if l.startswith("|---"):
        return l
    cel = [c.strip() for c in l.strip("|").split("|")]
    cel[0] = cel[0].replace("3 (abertura)", "Capítulo 3, abertura")
    cel[1:] = [re.sub(r"(\d)\.(\d)", r"\1,\2", c).replace("-", "−") for c in cel[1:]]
    return "| " + " | ".join(cel) + " |"


tabela_secoes = "\n".join(linha_tabela(l) for l in metricas.splitlines() if l.startswith("|"))

L = []
A = L.append
A("# Comparação antes e depois: redução do texto descritivo")
A("")
A("Segunda revisão editorial, sobre a versão visual pós-defesa. O objetivo foi tirar dos capítulos 2 e 3 o texto que narra o que as "
  "figuras já mostram (componentes, caminho dos cabos, circuitos vetoriais, ancoragens, polias, alavancas e came) e as repetições "
  "entre seções, sem cortar deduções, equações, hipóteses, critérios ou resultados.")
A("")
A("## Arquivos")
A("")
A("| Arquivo | Conteúdo |")
A("|---|---|")
A("| `TCC_Modelagem_de_mecanismos_passivos_versao_enxuta.docx` | versão nova, limpa, 94 páginas na renderização do LibreOffice (a versão visual tem 96) |")
A("| `TCC_Modelagem_de_mecanismos_passivos_versao_enxuta_com_marcas.docx` | a mesma revisão como marcas de revisão do Word sobre a versão visual, com autor “Claude”; aceitar todas as marcas reproduz a versão enxuta |")
A("| `TCC_Modelagem_de_mecanismos_passivos_versao_visual.docx` | versão anterior, preservada sem alteração |")
A("| `Previa_das_paginas_alteradas_versao_enxuta.pdf` | as 31 páginas da versão enxuta em que houve mudança de texto ou de figura (páginas 16 a 20, 23 a 26, 28 a 34, 36 a 38, 40, 42, 44, 45, 47, 48, 50 a 52, 60, 73 e 76), na renderização do LibreOffice, que deixa as equações em branco |")
A("| `scripts_enxuta/` | scripts que aplicam as edições, geram as marcas e redesenham as Figuras 6 e 7, com o registro de cada edição (`log_enxuto.json`) |")
A("")
A("## O que mudou")
A("")
A("1. **62 parágrafos editados**: 33 reescritos, 16 com trechos substituídos, 12 removidos (conteúdo fundido em outro parágrafo ou "
  "transferido para figura, legenda ou tabela) e 1 com troca de estilo (o primeiro parágrafo da seção 4.7). Os capítulos 1 e 5, as "
  "seções 2.4, 2.5, 2.10, 3.6, 4.1, 4.3 a 4.6, 4.8 e 4.9, as tabelas e as equações não foram alterados.")
A("2. **Figura 6** (componentes do exoesqueleto 3): a chave passou a seguir o caminho da força, da mola 636 ao ponto de ancoragem 562, "
  "com as fixações descritas (636 presa ao chassi, 573 do cabo 634 no came, 561 do cabo 560 na primária, 562 no suporte) e a "
  "primária identificada como solidária ao came. O numeral 561, citado na seção 3.8 sem definição, entrou na chave; o 505 (conjunto "
  "de apoio do braço) saiu, porque não participa do mecanismo modelado e continua na chave da Figura 1. A coluna da Figura 15B ficou "
  "mais estreita, sem mudar o tamanho do desenho, para a chave caber.")
A("3. **Figura 7** (caminho da força): no painel (c), entraram o rótulo da polia primária (564), o rótulo do cabo 634 e uma seta de "
  "giro com a indicação “braço desce”, que mostra o sentido em que o par de polias gira (horário, δθ<sub>p</sub> = −m<sub>a</sub> "
  "δq/R); os rótulos do came, da mola e de F<sub>a</sub> foram afastados das linhas. No painel (b), a barra que sai de O passou a se "
  "chamar “elemento distanciador (8)”: na EP 3 504 033 B1, o Armstützelement 6 é formado pelo Abstandselement 8 e pela Armschale 10, "
  "e a figura anterior chamava o 8 de “elemento de apoio do braço”.")
A("4. **Notas das Figuras 6, 7, 11 e 12**: receberam as informações de leitura do desenho que estavam no texto (sentido do movimento "
  "dos cabos, pose e cotas usadas para desenhar o vetor B, anteversões e pontos de alinhamento das sobreposições).")
A("5. **Correções de redação feitas junto com os cortes**: a seção 2.9 dizia que a ordenada das curvas é “rotulada apenas como "
  "torque”; na US 9.737.374 B2 o rótulo é “Moment”, e na EP 3 504 033 B1 não há rótulo, como diz o quadro da Figura 8. A seção 2.8 "
  "passou a ligar os dois nomes do teorema (eixos paralelos e Steiner). Figuras de patente citadas nos trechos editados passaram a "
  "ser qualificadas (“Figura 42 da patente”, “Figura 14D da patente”).")
A("")
A("## Medidas")
A("")
A("A contagem é de palavras, com o texto de cada parágrafo como o Word o exibe. “Texto corrido” são os parágrafos de corpo (estilos "
  "Normal e Primeiro parágrafo, fora de tabelas); “legendas e notas” são as legendas e as linhas de fonte e nota das figuras e tabelas.")
A("")
A("| Conjunto | Antes | Depois | Variação |")
A("|---|---:|---:|---:|")
A("| Parágrafos de texto corrido alterados, capítulos 2 e 3 (o texto descritivo redundante) | 3.832 | 2.892 | −24,5% |")
A("| Parágrafos de texto corrido alterados, capítulo 4 (repetições dos métodos) | 460 | 342 | −25,7% |")
A("| Texto corrido inteiro, capítulo 2 | 2.104 | 1.938 | −7,9% |")
A("| Texto corrido inteiro, capítulo 3 | 8.356 | 7.582 | −9,3% |")
A("| Texto corrido inteiro, capítulos 2 e 3 | 10.460 | 9.520 | −9,0% |")
A("| Legendas e notas, capítulos 2 e 3 | 1.210 | 1.344 | +134 palavras |")
A("| Texto corrido do documento (capítulos 1 a 5) | 18.982 | 17.924 | −5,6% |")
A("")
A("A meta de 15% a 25% foi aplicada ao texto descritivo redundante, isto é, aos parágrafos que o continham: neles, a redução foi de "
  "24,5%. Sobre o texto corrido inteiro dos capítulos 2 e 3, que inclui deduções, revisão de literatura e procedimentos que não "
  "foram cortados, a redução foi de 9,0%. As legendas e notas cresceram 134 palavras porque receberam parte das descrições.")
A("")
A("Por seção (só as que mudaram):")
A("")
A(tabela_secoes)
A("")
A("A seção 2.9 cresceu porque recebeu a descrição dos eixos das curvas publicadas, que saiu da seção 2.3. As seções 3.8 e 3.9 quase não "
  "mudaram: são deduções e procedimentos de identificação, sem descrição de desenho.")
A("")
A("## Classes de mudança")
A("")
for k, v in SIGLA.items():
    A(f"- **{k}**: {CLASSES[k]}.")
A("")
A("## A “seção 3.3.4”: circuito vetorial do exoesqueleto 3")
A("")
A("O documento não tem títulos de terceiro nível; o trecho correspondente é a parte do exoesqueleto 3 da seção 3.4 (edições E41 a E43). "
  "A separação ficou assim:")
A("")
A("| O que é | Onde está agora |")
A("|---|---|")
A("| Caminho dos cabos 560 e 634 pelas polias 564, 570 e 630, fixações 561, 562 e 573, mola 636 presa ao chassi | chave da Figura 6 (na ordem do caminho da força) e esquema da Figura 7c |")
A("| Sentido do movimento (cabo 560 desenrola, par gira no sentido horário, cabo 634 enrola, mola estende) | Nota da Figura 6 e seta “braço desce” da Figura 7c |")
A("| Extremidades de cada vetor (A → O, O → D, D → T, T → A) | legenda da imagem da Figura 13 e, no texto, as próprias relações O − A = C<sub>1</sub> u(γ), D − O = C<sub>2</sub> u(180° − q), T − D = R u(φ), A − T = S u(θ) |")
A("| Correspondência entre pontos e numerais (O = 584, A = 562, D = 572, T = saída do cabo da primária) | texto, numa frase |")
A("| Referencial do CAD, fechamento, grau de liberdade, incógnitas S e φ, tangência θ = φ + σ 90° com σ = −1, solução fechada, existência da tangente, caminho inverso e ramo, torque e segunda forma do braço | texto e Equações (29) a (33), sem corte |")
A("")
A("A tangência estava escrita duas vezes, antes e depois da Figura 13; ficou uma vez, com σ. A Figura 13 não foi redesenhada: a legenda "
  "já traz as extremidades dos vetores, e marcar nela os ângulos γ, φ, θ e 180° − q misturaria dois referenciais, porque a figura está "
  "no referencial do desenho da patente e os ângulos do texto estão no do CAD, girado de 180°.")
A("")
A("## Antes e depois, por seção")
A("")
A("Os textos estão como no DOCX; itálico, subscrito e sobrescrito foram preservados. Cada mudança traz a classe e, quando a informação "
  "saiu do parágrafo, onde ela ficou.")
A("")

grupos = OrderedDict()
for r in log["edicoes"]:
    grupos.setdefault(r["secao"], []).append(r)
for sec, regs in grupos.items():
    A(f"### {TITULO.get(sec, sec)}")
    A("")
    for r in regs:
        tipo = {"reescrever": "parágrafo reescrito", "trocar": "trecho substituído", "excluir": "parágrafo removido",
                "estilo": "estilo trocado"}[r["tipo"]]
        onde = " (nota de figura)" if r["estilo"] == "Fonteenota" else ""
        pa, pd = palavras(r["antes"]), palavras(r["depois"])
        A(f"**{r['id']}**, {tipo}{onde}: {pa} → {pd if r['tipo'] != 'excluir' else 0} palavras")
        A("")
        if r["tipo"] == "estilo":
            A(f"> {md(r['antes'])}")
            A("")
            A(f"Estilo: Normal → Primeiro parágrafo.")
        else:
            A("*Antes:*")
            A("")
            A(f"> {md(r['antes'])}")
            A("")
            if r["tipo"] == "excluir":
                A("*Depois:* parágrafo removido.")
            else:
                A("*Depois:*")
                A("")
                A(f"> {md(r['depois'])}")
        A("")
        for c, nota in r["notas"]:
            A(f"- **{c}**, {SIGLA[c].lower()}: {md(nota)}")
        A("")

A("## Trechos examinados e mantidos")
A("")
A("Os trechos abaixo foram lidos com o mesmo critério e não foram cortados, porque o corte apagaria um fato, uma justificativa ou um "
  "dado necessário à reprodução:")
A("")
A("- **Seção 2.5, compatibilidade na EP 3 504 033 B1**: descreve componentes, mas como argumento (eixo da articulação fora do eixo de abdução, reação levada à pelve) e com citação.")
A("- **Seção 2.6, histórico comercial**: liga cada produto à patente pela fonte citada e mantém a ressalva de que a ligação não foi conferida; reescrever “emprega um elemento elástico sobre um braço de alavanca” como “usa o mecanismo da EP” afirmaria mais do que as fontes.")
A("- **Seção 3.9, parágrafo dos parâmetros não publicados do exoesqueleto 1**: repete o nome de cada parâmetro, mas é o ponto em que eles são identificados.")
A("- **Seção 3.10, critérios de validade e montagens nos furos**: os cinco furos que acompanham o came de uma figura para a outra são a evidência de que pertencem ao came; o corte apagaria a justificativa da hipótese.")
A("- **Seções 3.6 e 3.8 e o restante da 3.9**: deduções, condições de contorno, critérios de identificação e testes de robustez.")
A("- **Seção 3.11, lista de hipóteses**: repete hipóteses de seções anteriores, mas é o resumo das hipóteses do modelo.")
A("")
A("## Validação final")
A("")
A("1. **Equações e definições.** As 64 equações (m:oMath) são idênticas byte a byte às da versão visual, na mesma ordem, e a numeração "
  "vai de (1) a (64). Toda variável cuja definição saiu de um parágrafo continua definida: u(x) na seção 3.3; s, R e C logo após a "
  "Equação (9); C<sub>1</sub>, C<sub>2</sub>, R e S pelas relações vetoriais da seção 3.4; θ<sub>b,pose</sub>, C<sub>3</sub> e "
  "β<sub>c</sub> no texto e na Tabela 5; p e H<sub>CAD</sub> na Nota da Figura 11 e na Tabela 3; o ponto 561 passou a ser definido "
  "na seção 3.8.")
A("2. **Hipóteses e limitações.** Nenhuma foi eliminada. As que estavam em parágrafos editados: modelo plano (3.1), centro do ombro "
  "no pivô 584 e braço alinhado ao eixo maior (3.2 e 3.3), eixo da articulação 20 no centro do ombro e barra 18 fixa ao tronco, com "
  "o limite de validade das comparações angulares (3.3), cabo inextensível (3.5), par de polias sem atrito (3.5), mesma geometria e "
  "rigidez nas três curvas da EP (3.9), ausência de cotas, rigidez e comprimento livre na US 9.737.374 B2 (3.1), classificação das "
  "grandezas do CAD como “medidas em CAD” (3.1) e ressalva sobre a correspondência entre o IX Shoulder Air, o CAD e a patente (3.1). "
  "As seções 3.11 e 4.9 não foram alteradas.")
A("3. **Figuras suficientes.** Cada descrição retirada tem destino indicado na lista acima: chave e Nota da Figura 6, Figura 7c, "
  "Notas das Figuras 11 e 12, legenda da imagem da Figura 13, Figura 3 e Tabelas 2, 3 e 5. As Figuras 6 e 7 foram redesenhadas para "
  "mostrar o que o texto deixou de narrar.")
A("4. **Texto não telegráfico.** Os parágrafos novos mantêm frases completas e conectivos; não há listas novas no texto corrido. Nenhum "
  "parágrafo novo tem travessão ou meia-risca (conferido por programa).")
A("5. **Leitura.** A seção 3.1 passou de seis para quatro parágrafos (−43,5% de palavras), sem a narração do caminho dos cabos; na "
  "seção 3.3, o exoesqueleto 2 passou de sete parágrafos de texto para três e o exoesqueleto 3 de quatro para dois; a seção 3.4 deixou de "
  "descrever em texto as sobreposições, que estão nas notas das figuras, e de repetir a tangência.")
A("6. **Novo DOCX com formatação acadêmica.** O arquivo passa na validação de esquema do pacote do Word, comparado com a versão "
  "visual (1.779 → 1.767 parágrafos, as 12 remoções); as 53 legendas, as 32 imagens e as 73 tabelas estão presentes; o parágrafo que "
  "abre a seção 4.7 recebeu o estilo Primeiro parágrafo; listas de figuras e tabelas e sumário foram repaginados pela renderização "
  "(89 entradas, nenhuma alteração na segunda passagem). A versão com marcas também passa na validação e, com todas as marcas "
  "aceitas, tem o corpo idêntico ao da versão enxuta (1.507 parágrafos com texto).")
A("7. **Documento anterior preservado.** A versão visual continua com o mesmo conteúdo (SHA-256 começando por 1f59d180), e o "
  "original `tcc/TCC_apenas_exo1.docx` não foi tocado.")
A("")
A("## Ao abrir no Word")
A("")
A("A renderização usada nas conferências é a do LibreOffice, que não desenha as equações deste documento (nem no original). Ao abrir "
  "o arquivo, o Word pergunta se deve atualizar os campos: é preciso aceitar, para que listas e sumário usem a paginação do próprio "
  "Word. Na versão com marcas, a troca das imagens das Figuras 6 e 7 não aparece como marca, porque o Word não registra troca de "
  "imagem como revisão; as imagens novas já estão nela. As listas de figuras e de tabelas e o sumário da versão com marcas "
  "estão com a paginação da versão visual: depois de aceitar as marcas, é preciso atualizar os campos outra vez.")
A("")

Path(sys.argv[1]).write_text("\n".join(L) + "\n", encoding="utf-8")
print("gravado", sys.argv[1], len(L), "linhas")
