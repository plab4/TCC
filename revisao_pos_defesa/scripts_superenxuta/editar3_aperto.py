"""Segunda etapa da versão superenxuta: aperto do texto corrido dos capítulos 2 a 5.

Roda depois da primeira etapa (editar3_cap1e2, editar3_cap3, editar3_cap4e5), da inserção da tabela de
convenções e da renumeração das tabelas: os prefixos localizam o texto produzido pela primeira etapa, e as
remissões já usam a numeração final (Tabela 1 = convenções).

Critérios: nenhuma equação, valor, unidade, sinal, citação ou remissão a figura é retirado, salvo quando o valor
está numa tabela citada no mesmo trecho ou repetido em outra passagem do texto; isso vem anotado em cada edição.
"""
from editar3_base import ed


def R(id_, secao, prefixo, novo, nota):
    ed(id_, secao, "reescrever", prefixo, novo, notas=[nota])


def X(id_, secao, prefixo, nota):
    ed(id_, secao, "excluir", prefixo, notas=[nota])


def registrar():
    capitulo2()
    capitulo3()
    capitulo4()
    capitulo5()


# ====================================================================================== capítulo 2
def capitulo2():
    R("a2.1a", "2.1", "Com os braços elevados, o sistema musculoesquelético",
      "Com os braços elevados, o sistema musculoesquelético é submetido a demandas intensas de torque articular "
      "(Moeller et al., 2022; Perry; Rosen; Burns, 2007): a contração dos flexores e abdutores contra a gravidade "
      "induz fadiga precoce e eleva o risco de distúrbios osteomusculares relacionados ao trabalho, e, com as mãos "
      "acima da linha dos ombros, intensifica-se a compressão subacromial sobre os tendões do manguito rotador. Em "
      "condição estática ou semiestática, o momento gravitacional sobre o membro superior é proporcional ao seno da "
      "elevação θ (Figura 2), com pico a 90°, quando o segmento fica perpendicular à gravidade (Grazi et al., 2020; "
      "Palazzi et al., 2022).",
      "C: conectivos encurtados; citações e relação com o seno da elevação mantidas")
    R("a2.1b", "2.1", "Impulsionados por avanços em robótica e biomecânica",
      "Impulsionados por avanços em robótica e biomecânica (Gull; Bai; Bak, 2020), os exoesqueletos de membro "
      "superior servem à reabilitação de sequelas neurológicas (Barsotti et al., 2015; Bouteraa; Ben Abdallah, 2016; "
      "Zeiaee et al., 2017) e à redução da sobrecarga física no trabalho (Moeller et al., 2022; Spada et al., 2017). "
      "Quanto à fonte de energia (Figura 3), são ativos (Perry; Rosen; Burns, 2007; Rahman et al., 2015), passivos "
      "ou semipassivos (Grazi et al., 2020); no apoio ocupacional ao ombro, predominam os passivos, cujo estado da "
      "arte é sistematizado por Reyes et al. (2023). Nos ativos, o desempenho depende da estimativa da intenção de "
      "movimento, por unidades inerciais (Atia et al., 2018) ou por sua fusão com eletromiografia e rastreadores de "
      "realidade virtual (Obukhov et al., 2025); nos passivos, a assistência é fixada no projeto do mecanismo, o que "
      "dá ao modelo preditivo um peso que ele não teria num sistema controlado.",
      "C: todas as citações mantidas; detalhe do protótipo de baixo custo retirado")
    R("a2.1c", "2.1", "Os efeitos documentados têm direção consistente",
      "Os efeitos têm direção consistente, mas magnitude variável, e não são automáticos: na revisão de Moeller et "
      "al. (2022), a atividade de deltoide e trapézio cai na maioria dos 35 estudos, com efeitos indesejados quando "
      "o ajuste do dispositivo não corresponde à tarefa; Kim et al. (2018a) relatam redução de até 45% no pico de "
      "atividade muscular do ombro em tarefas simuladas de furar e montar acima da cabeça, com menor tempo de "
      "execução e mais erros, além de efeitos não previstos sobre a cinemática do ombro, o equilíbrio postural e a "
      "carga na coluna (Kim et al., 2018b). Esses resultados sugerem que o benefício depende menos da magnitude do "
      "torque que de sua distribuição angular: o requisito de projeto passa a ser uma curva τ(θ), e não um torque "
      "máximo isolado.",
      "C: valores (35 estudos, 45%) e citações mantidos")
    R("a2.2a", "2.2", "A compensação de gravidade é problema clássico",
      "A compensação de gravidade é problema clássico da síntese de mecanismos: Arakelian (2016) agrupa as soluções "
      "em contrapesos, molas e força de um atuador auxiliar, e Nguyen (2026) atualiza o panorama das alternativas "
      "estritamente passivas e de seus limites. Herder (2001) formaliza os sistemas de energia nula, em que a soma "
      "das energias potenciais gravitacional e elástica é constante em toda a faixa de movimento, e mostra que o "
      "balanceamento perfeito exige molas de comprimento livre nulo, obtidas na prática com cabo e polia; Wu, Wang e "
      "Du (2016) aplicam o princípio a um exoesqueleto de membro superior, com redução de 34,6% no consumo de "
      "potência em relação à configuração não balanceada.",
      "C: conectivos encurtados; valor de 34,6% mantido")
    R("a2.2b", "2.2", "Em exoesqueletos vestíveis, o contrapeso é inviável",
      "Em exoesqueletos vestíveis, o contrapeso é inviável, e predomina a solução elástica, com cabos, polias ou "
      "cames que moldam a curva de torque. O alvo não é o balanceamento perfeito: o empacotamento, o curso "
      "admissível da mola e a exigência de anular o suporte com o braço baixado fazem do problema um projeto "
      "restrito de aproximação de um perfil desejado, com o torque dado pelo produto da força elástica, função da "
      "extensão da mola, pelo braço de momento, ambos não lineares na configuração.",
      "C: mesma definição do problema de projeto, com menos palavras")
    R("a2.2c", "2.2", "O mapeamento da curva torque × ângulo permite",
      "O mapeamento da curva torque × ângulo permite alinhar o suporte à curva anatômica de carga do braço (Okabe; "
      "Brittes; Brito, 2026). Esses autores prescreveram curvas de patente, entre elas as das três estudadas aqui, "
      "como leis de torque numa junta de um modelo multicorpos, sem a geometria dos mecanismos, e fixaram em "
      "30 N·m o máximo das curvas baseadas na US 9.737.374 B2, na US 9.889.554 B2 e na Figura 17 da EP 3 504 033 "
      "B1. Este trabalho reconstrói a geometria e lê as ordenadas de outro modo: a da US 9.889.554 B2, sem unidade "
      "declarada (seção 4.6), e a da Figura 16 da EP 3 504 033 B1, como razão entre o torque do dispositivo e o do "
      "peso (seção 3.9).",
      "C: frase dividida e encurtada; valor de 30 N·m e remissões mantidos")
    R("a2.3a", "2.3", "Três arquiteturas comerciais consolidaram",
      "Três arquiteturas comerciais consolidaram soluções distintas. As patentes não citam nomes comerciais, e a "
      "associação de cada produto à sua patente não pôde ser conferida (seção 3.1); as Figuras 4 a 6 reproduzem os "
      "desenhos das patentes, e não os produtos. O shoulderX, desenvolvido na Universidade da Califórnia em "
      "Berkeley, usa o gerador de torque da US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), mecanismo do "
      "exoesqueleto 1 (Figura 4): uma mola traciona um cabo sobre uma polia do elo que acompanha o braço, e, abaixo "
      "de um ângulo de transição (⟨i⟩toggle angle⟨/i⟩), uma protuberância junto à junta restringe o gerador de força "
      "e reduz o torque a um valor residual, o que devolve ao braço a liberdade de movimento.",
      "C: conectivos encurtados")
    R("a2.3b", "2.3", "O Paexo, da Ottobock, emprega",
      "O Paexo, da Ottobock, emprega um elemento elástico sobre um braço de alavanca ajustável, com suporte máximo "
      "perto da horizontal e nulo com o braço junto ao corpo (Mizera et al., 2023); o IX Shoulder Air, "
      "comercializado pela suitX, unidade da Ottobock, é seu sucessor (Exoskeleton Report, [202-]). Na EP 3 504 033 "
      "B1, mecanismo do exoesqueleto 2 (Figura 5), o elemento elástico liga uma barra apoiada na pelve diretamente a "
      "uma alavanca solidária ao braço, sem cabo nem polia. A faixa sem torque com o braço baixado vem de um "
      "elemento de encosto junto à articulação, no qual o elástico se apoia a partir de um ângulo ajustável; com "
      "esse elemento sobre o eixo de rotação, posição preferida pela patente, as forças dos dois trechos do elástico "
      "passam pelo eixo e não produzem torque, embora ele continue tracionado. Sem o arranjo de cabo e polia que "
      "aproxima a mola do comprimento livre nulo (Herder, 2001), o perfil de torque resulta da variação simultânea "
      "do comprimento do elástico e do braço de alavanca com o ângulo.",
      "C: citação repetida de Mizera et al. (2023) retirada da segunda frase; conteúdo mantido")
    R("a2.3c", "2.3", "O Airframe, da Levitate Technologies",
      "O Airframe, da Levitate Technologies, adota um apoio adaptativo, que engaja o elemento elástico "
      "progressivamente com a elevação do braço e transfere a carga ao tronco e à cintura pélvica (Doyle, 2017). Na "
      "US 9.737.374 B2, mecanismo do exoesqueleto 3 (Figura 6), um cabo de ancoragem se enrola numa polia "
      "solidária a um came de raio variável, que converte a força de uma mola em torque no ombro.",
      "C: conectivos encurtados")
    R("a2.4a", "2.4", "O complexo do ombro é modelável",
      "O complexo do ombro é modelável como junta de três rotações cujo centro glenoumeral se desloca durante a "
      "elevação (Gopura; Kiguchi, 2009; Shen; Ferguson; Rosen, 2020), e o desalinhamento entre os eixos da estrutura "
      "e as articulações biológicas gera hiperestaticidade e, com ela, forças parasitas de cisalhamento e pressão "
      "excessiva nos apoios (Zeiaee et al., 2017). Näf et al. (2018) revisam nove categorias de estratégias de "
      "compensação de desalinhamento, e Yoon et al. (2022) mostram que otimizar a posição das juntas de um "
      "exoesqueleto de ombro reduz a força de interação e o volume da estrutura.",
      "C: conectivos encurtados; citações mantidas")
    R("a2.4b", "2.4", "A EP 3 504 033 B1 liga o apoio do braço",
      "Na EP 3 504 033 B1, uma única articulação, de eixo distinto do de abdução do ombro, liga o apoio do braço à "
      "barra, que pode girar em relação ao cinto pélvico e leva a reação à pelve, o que, segundo a patente, evita a "
      "compressão de partes moles e das costelas (Mizera et al., 2023). Os três modelos deste trabalho são planos e "
      "fazem o braço girar em torno do eixo do mecanismo, sem desalinhamento (seção 3.3).",
      "C: mesma informação em ordem direta")
    R("a2.5a", "2.5", "Os parâmetros inerciais de braço, antebraço e mão vêm de",
      "Os parâmetros inerciais de braço, antebraço e mão vêm de de Leva (1996), que ajusta os dados de Zatsiorsky e "
      "Seluyanov, obtidos por varredura de raios gama, aos centros articulares usuais em biomecânica, e não aos "
      "marcos ósseos originais, em frações da massa corporal e do comprimento do segmento, escaláveis para o "
      "indivíduo de referência; dados no centro de massa de cada segmento, são transportados ao eixo da junta pelo "
      "teorema dos eixos paralelos, ou de Steiner (Equação (1), seção 3.2).",
      "C: conectivos encurtados")
    R("a2.5c", "2.5", "O ajuste usual é por mínimos quadrados",
      "O ajuste usual é por mínimos quadrados contra os pontos extraídos da curva, sob restrições geométricas e de "
      "projeto explícitas, avaliado pela raiz do erro quadrático médio e pelo coeficiente de determinação. Dois "
      "cuidados evitam o exercício circular: separar a identificação do uso, congelando os parâmetros antes de "
      "avaliar o modelo, e classificar cada grandeza quanto à origem (medida, de literatura, identificada, derivada "
      "ou assumida), para que nenhum parâmetro ajustado passe por medida.",
      "C: conectivos encurtados")


# ====================================================================================== capítulo 3
def capitulo3():
    # ------------------------------------------------------------------ abertura, 3.1 e 3.2
    R("a3.0a", "3", "O trabalho é teórico-computacional, e as seções",
      "O trabalho é teórico-computacional; as seções seguem as etapas da Figura 9 e tratam os exoesqueletos 1, 2 e 3 "
      "nessa ordem, como o capítulo 4. Cada mecanismo tem notação própria, definida no trecho que trata dele: um "
      "mesmo símbolo, como R, C, φ, β ou s, pode mudar de significado entre mecanismos.",
      "C: conectivos encurtados")
    R("a3.0b", "3", "O membro superior é o mesmo nos três modelos",
      "Nos três modelos, o membro superior é o do indivíduo masculino de referência de de Leva (1996), de 73,0 kg e "
      "1,741 m: braço, antebraço e mão, com massa, centro de massa e raio de giração tabelados, em série ao longo do "
      "eixo do braço, com o cotovelo estendido e sem ferramenta na mão; o torque do peso usa g = "
      "9,80665 m/s⟨sup⟩2⟨/sup⟩.",
      "M: massa, estatura e g mantidos")
    R("a3.1a", "3.1", "No exoesqueleto 1, o gerador de torque foi reconstruído",
      "No exoesqueleto 1, o gerador de torque foi reconstruído no Autodesk Fusion sobre os desenhos da US 9.889.554 "
      "B2, sobretudo a vista em corte da Figura 42 da patente (Figura 4b), e escalado por uma estimativa de medida "
      "antropométrica; daí vêm as constantes geométricas, a pose de referência e as propriedades de massa de cada "
      "peça (seção 4.1). Por dependerem da escala, da leitura de desenhos sem cotas e do material atribuído às peças, "
      "essas grandezas são “medidas em CAD”, e não dimensões ou propriedades do dispositivo comercial.",
      "N: classificação “medidas em CAD” e suas três fontes de incerteza mantidas")
    R("a3.1b", "3.1", "No exoesqueleto 2, o circuito do mecanismo da EP",
      "No exoesqueleto 2, o circuito do mecanismo da EP 3 504 033 B1 (Mizera et al., 2023) foi fechado no modelo em "
      "CAD (Tabela 6; seção 4.1); o elemento 78, Anlageelement na patente, é o elemento de encosto. A planilha de "
      "composição inercial identifica o modelo como Ottobock IX Shoulder Air, mas a patente não nomeia o produto, e "
      "a correspondência entre produto, CAD e desenhos não está documentada.",
      "C: conectivos encurtados")
    R("a3.1c", "3.1", "No exoesqueleto 3, a US 9.737.374 B2 (Doyle, 2017) não traz",
      "No exoesqueleto 3, a US 9.737.374 B2 (Doyle, 2017) não traz cotas do mecanismo nem rigidez e comprimento "
      "livre da mola: a geometria vem só das Figuras 14C, 14D, 15A e 15B da patente, e a Figura 16 da patente dá, "
      "sem unidade na ordenada, os momentos do dispositivo (AASM), do peso do braço (AWM) e resultante (RM) em "
      "função do ângulo Θ do apoio de braço (Figura 8c). A polia secundária 570, solidária à primária 564, é o came "
      "(Figura 6b), cujo canal tem raio constante na zona Z10, continuamente decrescente na Z11 e trecho reto na "
      "Z12. O modelo plano representa só a rotação do apoio de braço em torno do pivô 584, com o circuito fechado no "
      "CAD na pose da Figura 14D da patente (Tabela 8; seção 4.1).",
      "C: remissão à seção 3.3 retirada, pois Θ está na Tabela 1")
    R("a3.2a", "3.2", "Nos três modelos, o momento de inércia de cada corpo",
      "Nos três modelos, o momento de inércia de cada corpo é transportado ao eixo de rotação do braço pelo teorema "
      "de Steiner:",
      "C: enumeração dos corpos retirada (está nas Tabelas 5, 7 e 9)")
    R("a3.2b", "3.2", "em que IO e Icm são os momentos de inércia",
      "em que I⟨sub⟩O⟨/sub⟩ e I⟨sub⟩cm⟨/sub⟩ são os momentos de inércia em relação ao eixo de rotação e ao eixo "
      "paralelo pelo centro de massa, M a massa e d a distância entre os eixos. O torque estático do peso depende só "
      "da massa e do centro de massa, e não do momento de inércia (seção 3.7).",
      "M: definição dos símbolos da Equação (1) mantida")

    # ------------------------------------------------------------------ 3.3
    R("a3.3a", "3.3", "Os três mecanismos são planos, com origem O",
      "Os três modelos são planos, com origem O no eixo de rotação do braço, ângulos medidos a partir de +x no "
      "sentido anti-horário, u(x) = (cos x, sin x), comprimentos em milímetros e ângulos em graus, convertidos para "
      "radianos só dentro das contas. A Figura 10 e a Tabela 1 resumem as convenções de cada modelo, formalizadas "
      "pelas Equações (2) a (7).",
      "M: convenções comuns mantidas")
    R("a3.3b", "3.3", "em que θoff = 133,017° é a calibração",
      "em que θ⟨sub⟩off⟨/sub⟩ = 133,017° é a calibração angular identificada (seção 3.9), com faixas e pose na "
      "Tabela 1; φ⟨sub⟩pat⟨/sub⟩ difere de φ, direção da linha do cabo no modelo (seção 3.4). Como a patente toma "
      "positivo o torque que eleva o braço, oposto ao de τ (anti-horário, de θ* crescente), compara-se −τ à curva "
      "publicada.",
      "U: fusão com o parágrafo seguinte, sobre o sinal do torque comparado à patente")
    X("a3.3c", "3.3", "Como a patente apresenta o torque do cabo positivo",
      "U: conteúdo fundido no parágrafo anterior")
    R("a3.3d", "3.3", "No exoesqueleto 2, q é a direção da alavanca OP",
      "No exoesqueleto 2, q é a direção da alavanca OP, de comprimento ⟨i⟩e⟨/i⟩ (seção 3.4), e a anteversão "
      "θ⟨sub⟩el⟨/sub⟩, abscissa das Figuras 16 e 17 da patente, dispensa conversão em elevação. O giro do elemento "
      "de apoio do braço em relação à barra 18 é igualado à anteversão, hipótese que a patente não garante e da qual "
      "dependem as comparações angulares com essas figuras. O eixo do braço aponta na direção θ⟨sub⟩el⟨/sub⟩ − 90°, "
      "e q se relaciona com θ⟨sub⟩el⟨/sub⟩ por",
      "N: hipótese de giro mantida, com remissão implícita à Tabela 1")
    R("a3.3e", "3.3", "em que qpose é a direção de OP na pose do CAD",
      "em que q⟨sub⟩pose⟨/sub⟩ é a direção de OP na pose do CAD e θ⟨sub⟩b,pose⟨/sub⟩ = 7,962° o ângulo do braço com "
      "a horizontal nessa pose, positivo acima dela, com sinal conferido no CAD (Tabela 6); o torque do peso tem "
      "sinal oposto ao de τ de 0° a 180°.",
      "M: valor e convenção de sinal de θb,pose mantidos")
    R("a3.3f", "3.3", "No exoesqueleto 3, q é o ângulo entre C2",
      "No exoesqueleto 3, q é o ângulo de C⟨sub⟩2⟨/sub⟩ (seção 3.4) com a horizontal do CAD e cresce quando o braço "
      "desce; a abscissa da Figura 16 da patente é Θ (Tabela 1). No CAD, o eixo maior do apoio de braço fica "
      "26,741° além de C⟨sub⟩2⟨/sub⟩, no sentido de q crescente, e, portanto,",
      "F: definição de Θ remetida à Tabela 1; defasagem de 26,741° mantida")

    # ------------------------------------------------------------------ 3.4
    R("a3.4a", "3.4", "No exoesqueleto 1, o circuito vetorial do gerador",
      "No exoesqueleto 1, o circuito vetorial liga o pivô O, a ancoragem A do cabo, o ponto T em que o cabo "
      "tangencia o tambor e o centro D do tambor (Figura 11); o vetor fixo de O a A, no referencial do desenho, é",
      "C: conectivos encurtados")
    R("a3.4b", "3.4", "em que φB = atan2(By, Bx) é a direção de B.",
      "em que φ⟨sub⟩B⟨/sub⟩ = atan2(B⟨sub⟩y⟨/sub⟩, B⟨sub⟩x⟨/sub⟩) é a direção de B; a cadeia usa a Equação (14), "
      "que não depende do sinal de β, e a seção 3.11 compara as duas vias. O braço de momento é a distância "
      "perpendicular de O à linha de ação do cabo, que passa por A com direção u(φ):",
      "C: mesma informação em ordem direta")
    R("a3.4c", "3.4", "O braço m tem sinal, anula-se",
      "O braço m, com sinal, anula-se quando a linha do cabo passa pelo pivô (ponto morto, seção 3.6) e não excede "
      "|B| = |OA|, teto imposto pelo traçado do cabo, e não pelo ajuste.",
      "C: conectivos encurtados")
    R("a3.4d", "3.4", "No exoesqueleto 2, a ancoragem A do elástico fica na barra 18",
      "No exoesqueleto 2, a ancoragem A do elástico fica na barra 18, e P, no pino do rasgo da alavanca solidária ao "
      "braço (Figura 12). No CAD, a peça de fixação do elástico, articulada nesse pino (C⟨sub⟩3⟨/sub⟩ e "
      "β⟨sub⟩c⟨/sub⟩ na Tabela 6), alinha-se a ele, e a força age no pino, como na Figura 22 da patente: a alavanca "
      "é o segmento OP, de comprimento ⟨i⟩e⟨/i⟩ = e⟨sub⟩c⟨/sub⟩ = 34,785 mm e direção q, e a peça só entra no "
      "fechamento com o s⟨sub⟩pose⟨/sub⟩ medido no CAD (seção 4.1). O vetor fixo de A a O e as posições de P e do "
      "centro do elemento 78 são",
      "C: conectivos encurtados; uso da peça articulada só no fechamento mantido")
    R("a3.4e", "3.4", "Em cada regime, as incógnitas são s e ψ",
      "Em cada regime, as incógnitas são s e ψ, e a solução é fechada; nos regimes I e II, respectivamente,",
      "C: justificativa redundante retirada")
    R("a3.4f", "3.4", "O regime II ocorre quando κ ≥ 0",
      "O regime II ocorre quando κ ≥ 0, isto é, quando o elemento 78 ficaria do outro lado da reta AP se o elástico "
      "não o contornasse. O ângulo de contato q* é a raiz de κ, obtida por bissecção, com o elemento 78 entre A e P; "
      "nele, A, o elemento 78 e P estão alinhados, e s e m coincidem nos dois regimes (seção 4.6).",
      "C: condição de contato e continuidade mantidas")
    R("a3.4g", "3.4", "No exoesqueleto 3, o cabo 560 fecha o circuito da Figura 13",
      "No exoesqueleto 3, o cabo 560 fecha o circuito da Figura 13: O é o pivô 584, A o ponto de ancoragem 562, D o "
      "pino 572 e T o ponto em que o cabo deixa a polia primária. No referencial do CAD, O − A = C⟨sub⟩1⟨/sub⟩ u(γ), "
      "fixo no suporte; D − O = C⟨sub⟩2⟨/sub⟩ u(180° − q), solidário ao chassi; T − D = R u(φ), com R o raio da "
      "primária; e A − T = S u(θ), com S o vão livre do cabo. O circuito fechado, S u(θ) + R u(φ) + "
      "C⟨sub⟩2⟨/sub⟩ u(180° − q) + C⟨sub⟩1⟨/sub⟩ u(γ) = 0, tem as componentes",
      "M: os quatro vetores do circuito e a equação de fechamento mantidos")
    R("a3.4h", "3.4", "O mecanismo tem um grau de liberdade: a variável primária",
      "O mecanismo tem um grau de liberdade, q, e as variáveis secundárias são S e φ, porque o cabo sai tangente à "
      "polia, com θ = φ + σ 90°: a tangência elimina uma incógnita, não uma equação; a pose do CAD confirma o lado "
      "σ = −1, θ = φ − 90°. Com d = A − D, a solução é fechada:",
      "M: condição de tangência e escolha do lado mantidas")
    R("a3.4i", "3.4", "A segunda forma vem do fechamento",
      "A segunda forma vem do fechamento, b = −S u(θ) − C⟨sub⟩1⟨/sub⟩ u(γ): como a linha do cabo passa por A, o "
      "braço m⟨sub⟩a⟨/sub⟩ só depende de θ e não excede C⟨sub⟩1⟨/sub⟩. Esse vetor dá o torque porque o apoio de "
      "braço, com o chassi, as polias, a mola e o cabo 634, gira em torno de O como corpo rígido, sobre o qual o "
      "único esforço externo do mecanismo é a tração F⟨sub⟩a⟨/sub⟩ do cabo 560, em T.",
      "C: conectivos encurtados")

    # ------------------------------------------------------------------ 3.5
    R("a3.5a", "3.5", "em que δ é a extensão, não negativa",
      "em que δ é a extensão, não negativa porque o cabo só traciona, F a tração no cabo e K a rigidez; o "
      "comprimento livre só entra por X⟨sub⟩pose⟨/sub⟩ = L⟨sub⟩pose⟨/sub⟩ − L⟨sub⟩livre⟨/sub⟩. A força do cabo atua "
      "no tambor em T, na direção oposta a u(φ), e o torque em relação a O é o produto vetorial plano",
      "M: definições e relação de X_pose mantidas")
    R("a3.5b", "3.5", "Como K é identificado contra a curva publicada",
      "Como K é identificado contra uma curva de ordenada sem unidade declarada, o torque do cabo fica na unidade da "
      "patente (u.p.); K só estaria em N/mm se u.p. correspondesse a N·m, o que os dados disponíveis não permitem "
      "afirmar (seção 4.6).",
      "N: ressalva sobre a unidade mantida")
    R("a3.5c", "3.5", "No exoesqueleto 2, o elástico é linear e sem massa",
      "No exoesqueleto 2, o elástico é linear, sem massa e frouxo abaixo do comprimento livre: "
      "δ = max(s − s⟨sub⟩0⟨/sub⟩, 0) e F = K δ, com s⟨sub⟩0⟨/sub⟩ o valor de s no comprimento livre. A patente não "
      "informa K, comprimento livre nem pré-tensão; s⟨sub⟩0⟨/sub⟩ é identificado pelo espaçamento entre as curvas da "
      "Figura 16 da patente (seção 3.9).",
      "M: lei do elástico mantida")
    R("a3.5d", "3.5", "No exoesqueleto 3, a força da mola chega ao cabo 560",
      "No exoesqueleto 3, a força da mola chega ao cabo 560 pelo par de polias, que gira sem atrito em torno de D. "
      "Com F⟨sub⟩s⟨/sub⟩ a tração no cabo da mola e r o raio efetivo da secundária, distância de D à linha do cabo "
      "634, o equilíbrio de momentos do par em torno de D dá F⟨sub⟩a⟨/sub⟩ R = F⟨sub⟩s⟨/sub⟩ r.",
      "M: equilíbrio do par de polias mantido")
    R("a3.5e", "3.5", "O perfil do canal foi extraído da Figura 15B",
      "O perfil do canal foi extraído da Figura 15B da patente, corte pelo plano do canal com o fundo hachurado, e o "
      "contorno fechado, centrado no furo 654 (pino 572), foi dividido pelo raio médio da zona Z10, R20, tomado como "
      "referência (Figura 14a).",
      "C: conectivos encurtados")
    R("a3.5f", "3.5", "Como o cabo tracionado passa reto sobre concavidades",
      "Como o cabo tracionado passa reto sobre concavidades, o raio efetivo é a função suporte da envoltória convexa "
      "do canal: para cada direção φ⟨sub⟩c⟨/sub⟩ normal ao cabo, no referencial do came, r(φ⟨sub⟩c⟨/sub⟩) é a maior "
      "projeção dos pontos do canal nessa direção. Ele difere do raio ρ no ponto de saída, que a patente cota (R20 a "
      "R25), tratando a força do cabo como tangencial a ele (Doyle, 2017), o que só vale onde o cabo sai "
      "perpendicular ao raio. Com β⟨sub⟩c⟨/sub⟩ o ângulo entre o raio do ponto de saída e o cabo,",
      "M: definição do raio efetivo e diferença para o raio cotado mantidas")

    # ------------------------------------------------------------------ 3.6 e 3.7
    R("a3.6a", "3.6", "Com as demais grandezas do CAD, a Equação (46) dá",
      "Com as demais grandezas do CAD, a Equação (46) dá θ⟨sub⟩el⟨/sub⟩ = 13,349°. As curvas da Figura 16 da patente "
      "partem de razão nula entre 14,23° e 14,36° (seção 4.2), em média 0,93° acima desse contato e bem abaixo do "
      "contato com o elemento do CAD, em 24,55°: a figura é compatível com o elemento 78 sobre o eixo, único caso "
      "em que o modelo tem torque nulo antes do contato (seção 4.8).",
      "M: valores mantidos")
    R("a3.6b", "3.6", "A primeira condição dá q = 101,77°",
      "A primeira condição dá q = 101,77° (Θ = −128,5°), fora da faixa da Figura 16 da US 9.737.374 B2, que começa "
      "em −75°: no curso analisado, não há ponto morto nem faixa sem torque, e m⟨sub⟩a⟨/sub⟩ é positivo da pose do "
      "CAD ao limite de subida. A segunda dá q = −48,75° (Θ = 22,0°): com esta ancoragem, o braço não sobe além "
      "disso, embora a curva da patente vá até 30°.",
      "M: os dois ângulos-limite mantidos")
    R("a3.7a", "3.7", "No exoesqueleto 1, o cálculo não usa K",
      "No exoesqueleto 1, o centro de massa (x⟨sub⟩cm⟨/sub⟩, y⟨sub⟩cm⟨/sub⟩) do conjunto braço-exoesqueleto, dado "
      "na pose de referência no referencial do desenho (Tabela 5), gira com o elo, e o desenho gira ainda "
      "α + 90° − θ⟨sub⟩off⟨/sub⟩ = −22,589° para alinhar sua vertical à da configuração calibrada:",
      "C: a independência em relação ao mecanismo já está na abertura da seção")

    # ------------------------------------------------------------------ 3.8
    R("a3.8a", "3.8", "Nos três mecanismos, o equilíbrio estático é escrito",
      "Nos três mecanismos, o equilíbrio estático é escrito pelo princípio dos trabalhos virtuais: com vínculos "
      "ideais, as reações não realizam trabalho, e, num giro virtual δq em torno de O, só trabalham a força "
      "elástica, o peso do conjunto e o torque τ⟨sub⟩u⟨/sub⟩ que o usuário aplica ao braço. Calculado pelo momento "
      "da força elástica em relação a O e pela variação do comprimento do caminho elástico, o trabalho dessa força "
      "dá, igualadas as duas vias, o braço de momento como a derivada desse comprimento em relação a q, relação "
      "puramente geométrica que verifica a cinemática.",
      "M: enunciado do princípio e consequência geométrica mantidos")
    R("a3.8b", "3.8", "No exoesqueleto 1, δq = δθ* (Equação (2))",
      "No exoesqueleto 1, δq = δθ* (Equação (2)), e a força do cabo, f = −F u(φ), atua em T, extremidade do vetor b "
      "das Equações (15) a (17); como o elo gira rigidamente em torno de O, o trabalho virtual dessa força é o do seu "
      "momento em relação a O, a componente z de b × f:",
      "C: definição de b e β, já dada na seção 3.4, não repetida")
    R("a3.8c", "3.8", "Do lado da mola, com o cabo inextensível",
      "Do lado da mola, com o cabo inextensível, o giro δq estende a mola de δℓ = (dℓ/dq) δq, com ℓ da Equação (35), "
      "e a força F = K δ realiza o trabalho −F δℓ/1000. Como as duas expressões valem para todo δq, "
      "(b × f)⟨sub⟩z⟨/sub⟩ = −F dℓ/dq, isto é, dℓ/dq = m, a Equação (36): a força se cancela, e a igualdade, "
      "puramente geométrica, independe de K, X⟨sub⟩pose⟨/sub⟩ e s⟨sub⟩0⟨/sub⟩. É ela que fixa como o arco entra no "
      "caminho do cabo: das formulações ℓ = s, ℓ = s + Rψ e ℓ = s − Rψ, só a última a satisfaz (seção 4.3).",
      "M: dedução da Equação (36) e critério de escolha da formulação mantidos")
    R("a3.8d", "3.8", "No exoesqueleto 2, δq = δθel (Equação (5))",
      "No exoesqueleto 2, δq = δθ⟨sub⟩el⟨/sub⟩ (Equação (5)), e o contato com o elemento 78, pontual e sem atrito, é "
      "vínculo ideal. O vetor b vai de O ao ponto de aplicação da força do trecho ligado a A, f = −F u(ψ), com "
      "módulo b e a um ângulo β de OP, constantes em cada regime, porque esse ponto é fixo na alavanca:",
      "C: conectivos encurtados")

    # ------------------------------------------------------------------ 3.9, exoesqueleto 1
    R("a3.9a", "3.9", "A patente não informa rigidez, pré-carga",
      "A patente não informa rigidez, pré-carga, comprimento livre nem posição exata da ancoragem. Os parâmetros "
      "não publicados, θ⟨sub⟩off⟨/sub⟩, h, X⟨sub⟩pose⟨/sub⟩ e K, foram identificados por mínimos quadrados contra os "
      "29 pontos e congelados; sem o procedimento original e a restrição de projeto considerada para h, só a parte "
      "descrita a seguir pôde ser reproduzida (seção 4.4).",
      "N: limite da reprodução mantido")

    # ------------------------------------------------------------------ 3.9, exoesqueleto 2
    R("a3.9b", "3.9", "No exoesqueleto 2, as Figuras 16 e 17 da EP 3 504 033 B1 são apresentadas",
      "No exoesqueleto 2, as Figuras 16 e 17 da EP 3 504 033 B1 são apresentadas como curvas exemplares da força que "
      "o dispositivo pode aplicar ao braço, sem informar se foram medidas ou calculadas nem a configuração que as "
      "gerou. Segundo o documento, as três curvas da Figura 16 da patente vêm de um único atuador passivo com "
      "pré-tensões diferentes, quase nula na pontilhada e crescente na tracejada e na contínua, e a Figura 17 da "
      "patente mantém a pré-tensão e afasta do eixo da articulação o ponto de ataque do atuador, da curva pontilhada "
      "para a contínua, com a ordenada descrita só como a força aplicável ao braço. A abscissa, anteversão de 0° a "
      "180°, tem grade a cada 20°, e a ordenada, sem rótulo nem valores, cinco divisões acima da linha de razão nula "
      "e uma abaixo.",
      "U: fusão com o parágrafo sobre a origem das curvas das Figuras 16 e 17 da patente")
    R("a3.9c", "3.9", "Segundo a patente, a ordenada da Figura 16",
      "Segundo a patente, a ordenada da Figura 16 da patente é o torque do peso próprio do braço e da força peso, sem "
      "indicação do corpo a que esta se refere, dividido pelo torque do dispositivo. Essa razão seria infinita onde "
      "o dispositivo não aplica torque, mas as curvas partem de zero perto de 14° e crescem com o ângulo; adotou-se, "
      "por isso, a razão inversa, torque do dispositivo dividido pelo do peso, a única coerente com a figura, "
      "inclusive com a subida das curvas tracejada e contínua perto de 180°, onde o torque do peso tende a zero.",
      "N: justificativa da razão inversa mantida")
    X("a3.9d", "3.9", "As três curvas da Figura 16 da patente foram geradas",
      "U: conteúdo fundido no primeiro parágrafo do exoesqueleto 2")
    R("a3.9e", "3.9", "Os pontos das três curvas, extraídos neste trabalho",
      "Os pontos extraídos das três curvas estão no arquivo fig16_curvas.csv; a leitura vertical, dividida por "
      "21,1311, dá a razão em divisões da grade, com erro mediano de sobreposição abaixo de 0,5 px (0,024 divisão na "
      "ordenada e 0,38° na abscissa), sem avaliação independente da incerteza da extração. A figura informa "
      "s⟨sub⟩0⟨/sub⟩ de duas maneiras independentes da escala da ordenada: pelo espaçamento entre as três curvas, "
      "estimativa adotada, e pelo fim da curva pontilhada, que a verifica; o ajuste da forma de cada curva, com "
      "s⟨sub⟩0⟨/sub⟩ e escala livres, dá uma terceira estimativa, secundária, que depende também do braço de momento "
      "e do torque do peso do modelo (seção 4.5).",
      "U: fusão com o parágrafo sobre as três estimativas de s0")
    X("a3.9f", "3.9", "A Figura 16 da patente informa s0 de duas maneiras",
      "U: conteúdo fundido no parágrafo anterior")
    R("a3.9g", "3.9", "em que r é a razão extraída, em divisões",
      "em que r é a razão extraída, em divisões, e c um fator de escala. Como τ é linear em K, μ é o torque por "
      "unidade de rigidez dividido por τ⟨sub⟩g⟨/sub⟩, e c = K/σ, com σ a razão de torques, desconhecida, que "
      "corresponde a uma divisão da ordenada: a curva não separa K de σ, e K não é identificável a partir dela.",
      "M: definição de c = K/σ e conclusão sobre K mantidas")
    R("a3.9h", "3.9", "Salvo indicação em contrário, usam-se só os pontos",
      "Salvo indicação em contrário, usam-se só os pontos com 20° < θ⟨sub⟩el⟨/sub⟩ < 165°: abaixo de 24,55°, o "
      "modelo está no regime II e depende da posição do elemento 78, e a faixa de 40° a 150° da seção 4.4 mostra o "
      "efeito de excluir os pontos de 20° até esse ângulo; perto de 180°, τ⟨sub⟩g⟨/sub⟩ tende a zero e a razão varia "
      "rapidamente com o ângulo.",
      "M: faixa adotada e justificativa mantidas")
    R("a3.9i", "3.9", "A Equação (61) foi escrita em cada ponto",
      "A Equação (61) foi escrita em cada ponto extraído de uma curva, com a razão da outra interpolada linearmente "
      "no mesmo ângulo, para os seis pares ordenados de curvas, e dividida por r⟨sub⟩i⟨/sub⟩ + r⟨sub⟩j⟨/sub⟩, para "
      "que os pontos de razão maior não dominem o ajuste; o sistema, de 234 equações e três incógnitas, foi "
      "resolvido por mínimos quadrados lineares. O método usa apenas s(θ⟨sub⟩el⟨/sub⟩) do circuito da seção 3.4 e "
      "não depende de K, σ, m nem τ⟨sub⟩g⟨/sub⟩.",
      "M: procedimento de identificação mantido")
    R("a3.9j", "3.9", "A robustez da identificação foi avaliada",
      "A robustez foi avaliada com as faixas de θ⟨sub⟩el⟨/sub⟩ de 15° a 170°, de 25° a 160° e de 40° a 150°, com "
      "ruído de 0,5 px nas duas coordenadas de cada ponto em 500 sorteios, com o sinal de θ⟨sub⟩b,pose⟨/sub⟩ oposto "
      "e com a abscissa da figura deslocada de ±0,93° ou espelhada; um teste sintético, com curvas montadas pelo "
      "próprio modelo a partir de valores conhecidos de s⟨sub⟩0⟨/sub⟩, confere a implementação.",
      "M: todos os testes de robustez mantidos")
    R("a3.9k", "3.9", "Uma verificação independente vem do fim da curva pontilhada",
      "A verificação independente vem do fim da curva pontilhada, de pré-tensão quase nula: como s decresce com "
      "θ⟨sub⟩el⟨/sub⟩, Equação (41), o elástico afrouxa primeiro com o braço elevado, e a razão dessa curva deve "
      "chegar a zero onde s = s⟨sub⟩0⟨/sub⟩, ângulo obtido por extrapolação linear dos dois e dos três últimos pontos.",
      "M: critério e procedimento mantidos")
    R("a3.9l", "3.9", "Para expressar o torque em N·m, K foi fixado",
      "Para expressar o torque em N·m, K foi fixado por hipótese de projeto, e não identificado: 40% do torque do "
      "peso em θ⟨sub⟩el⟨/sub⟩ = 90°, menor valor da alegação comercial de que o IX Shoulder Air reduz em 40% ou mais "
      "a sobrecarga no ombro no trabalho acima da cabeça (suitX, [202-]), alegação que não consta da patente, não "
      "informa as condições da medida e não foi verificada neste trabalho. O valor correspondente é",
      "N: origem e limites da hipótese K40 mantidos")

    # ------------------------------------------------------------------ 3.9, exoesqueleto 3
    R("a3.9m", "3.9", "No exoesqueleto 3, a Figura 16 da US 9.737.374 B2 foi digitalizada",
      "No exoesqueleto 3, a Figura 16 da US 9.737.374 B2 foi digitalizada com um ponto por grau de Θ = −75° a 30° "
      "nas três curvas. Os valores nos 27 marcadores de cada curva, de Θ = −74° a 30° a cada 4°, que são os dados "
      "publicados, foram lidos no mesmo traçado e conferidos pelos símbolos encontrados na imagem e pelo fechamento "
      "RM = AASM + AWM. As marcas da figura atribuem à zona Z12 a faixa de Θ = −56,4° a −40,3° e à Z11, de −23,8° a "
      "4,0°.",
      "M: grade, marcadores e faixas das zonas mantidos")
    R("a3.9n", "3.9", "Sem unidade, a AASM sozinha não dá a rigidez",
      "Sem unidade, a AASM não dá a rigidez em valor físico, mas a AWM, momento do peso do braço, é um cosseno de "
      "amplitude A, e igualar A ao torque do peso do membro de referência na horizontal (seção 3.2) leva a unidade "
      "da figura a N·m. Nessa escala, o torque da mola linear da Equação (43) é linear em k e em k x⟨sub⟩0⟨/sub⟩, "
      "ajustados por mínimos quadrados nos pontos de Θ = −75° até o limite de subida:",
      "M: critério de escala e linearidade do ajuste mantidos")
    R("a3.9o", "3.9", "em que yi é a AASM lida em Θi",
      "em que y⟨sub⟩i⟨/sub⟩ é a AASM lida em Θ⟨sub⟩i⟨/sub⟩, M⟨sub⟩m⟨/sub⟩ e d⟨sub⟩m⟨/sub⟩ são a massa do membro e a "
      "distância de seu centro de massa a O, e g⟨sub⟩i⟨/sub⟩, Δx⟨sub⟩i⟨/sub⟩, r⟨sub⟩i⟨/sub⟩ e θ⟨sub⟩i⟨/sub⟩ saem da "
      "cadeia de cálculo. Se a AASM for o momento entregue ao braço, a mola sustenta também o apoio de braço, e o "
      "alvo passa a c y⟨sub⟩i⟨/sub⟩ mais o torque do peso do apoio (seção 4.4). Os ajustes foram feitos na curva grau "
      "a grau e repetidos só nos marcadores abaixo do limite de subida.",
      "M: símbolos da Equação (64) e variante do alvo mantidos")

    # ------------------------------------------------------------------ 3.10 e 3.11
    R("a3.10a", "3.10", "No exoesqueleto 1, a varredura de h separa",
      "No exoesqueleto 1, a varredura de h separa o que a curva extraída informa sobre h do que a geometria impõe. K "
      "não é reidentificado, e s⟨sub⟩0⟨/sub⟩(h), Equação (37), é recalculado para manter X⟨sub⟩pose⟨/sub⟩ e, com "
      "ela, a pré-tensão de montagem, o que isola o efeito de h; com H⟨sub⟩CAL⟨/sub⟩ e H⟨sub⟩CAD⟨/sub⟩ acrescentados "
      "à malha da Tabela 3, da qual a cota do CAD já é nó, há 10.402 valores distintos.",
      "M: regra da varredura e número de valores mantidos")
    R("a3.10b", "3.10", "Foram testadas também as montagens que os furos permitem",
      "Foram testadas também as montagens que os furos permitem: nas Figuras 14C e 14D da patente, cinco furos "
      "pequenos num arco em torno do pino 572 acompanham o came; admitido, por hipótese, que a polia externa tenha "
      "furos correspondentes, o came pode ser fixado girado de j passos em relação ao desenho, com j de −4 a +4, "
      "positivo no sentido anti-horário na vista dessas figuras, e 5 − |j| pares de furos coincidem. Cada montagem "
      "foi calculada de dois modos: com a mola e o cabo da montagem desenhada, com k e x⟨sub⟩0⟨/sub⟩ da seção 3.9 e o "
      "alongamento dado pela variação do comprimento do cabo da mola desde a pose do CAD com o came desenhado; e "
      "com k e x⟨sub⟩0⟨/sub⟩ ajustados de novo à Figura 16 da US 9.737.374 B2, como no giro contínuo.",
      "U: fusão com o parágrafo sobre os dois modos de cálculo das montagens")
    X("a3.10c", "3.10", "Cada montagem foi calculada de dois modos",
      "U: conteúdo fundido no parágrafo anterior")
    R("a3.11a", "3.11", "No exoesqueleto 1, seis verificações automáticas",
      "No exoesqueleto 1, seis verificações automáticas com tolerância declarada, executadas a cada cálculo, "
      "interrompem-no se violadas (resíduos na Tabela 10); o resíduo do trabalho virtual, Equação (36), é calculado "
      "por diferenças finitas centradas, com passo de 10⟨sup⟩−4⟨/sup⟩ grau, em 2.001 pontos. Testes com o pytest "
      "conferem ainda, entre outros pontos, a linearidade do torque em K e que s − Rψ é a única formulação testada "
      "que satisfaz o trabalho virtual.",
      "M: passo, número de pontos e testes mantidos")
    R("a3.11b", "3.11", "Foram empregados o Autodesk Fusion",
      "Foram empregados o Autodesk Fusion, na reconstrução geométrica e nas propriedades de massa dos exoesqueletos "
      "1 e 2; uma planilha eletrônica, no transporte de eixos e na composição inercial; e Python, com NumPy no "
      "cálculo vetorizado, SciPy no processamento das imagens das folhas da patente, na envoltória convexa do came e "
      "no refinamento pelo método de Brent (Brent, 1973), e Matplotlib nas figuras. Os números e as figuras do "
      "capítulo 4 vêm dos scripts tcc_resultados.py, tcc_resultados_ottobock.py, tcc_resultados_exo3.py e "
      "tcc_resultados_exo3_marcadores.py, que não alteram parâmetro algum dos modelos.",
      "C: ferramentas, citação e scripts mantidos")


# ====================================================================================== capítulo 4
def capitulo4():
    R("a4.0", "4", "Salvo indicação em contrário, os resultados usam",
      "Salvo indicação em contrário, os resultados usam os parâmetros congelados das Tabelas 12 a 14 e, nos "
      "exoesqueletos 2 e 3, a geometria do CAD.",
      "F: os valores de K, H_CAL, X_pose, e_c, s0, K40, R20, giro do came e escala estão nas Tabelas 12 a 14")

    # ------------------------------------------------------------------ 4.1
    R("a4.1a", "4.1", "No exoesqueleto 1, a reconstrução da vista em corte",
      "No exoesqueleto 1, a reconstrução da vista em corte do gerador de torque forneceu as grandezas da Tabela 4 e, "
      "com o transporte dos momentos ao eixo da junta, a composição inercial da Tabela 5, consistente com o teorema "
      "de Steiner (Equação (1)); M g d = 11,1619 N·m coincide com o pico do torque gravitacional da Equação (49) "
      "(seção 4.8).",
      "F: I_cm e I_O estão na Tabela 5; a soma de conferência foi substituída pela afirmação da consistência")
    R("a4.1b", "4.1", "No exoesqueleto 2, a Tabela 6 reúne",
      "No exoesqueleto 2, a Tabela 6 reúne as grandezas medidas no CAD e as derivadas. Na pose do CAD, o circuito dá "
      "s = 359,7679 mm até a ponta da peça de fixação do elástico, a 1,4 × 10⟨sup⟩−4⟨/sup⟩ mm do s⟨sub⟩pose⟨/sub⟩ "
      "medido, menos que a resolução da medida, e o elemento 78 está a p = 7,754 mm do eixo da articulação, e não "
      "sobre ele, como a patente prefere (seção 4.8).",
      "C: a origem de cada grandeza está na própria Tabela 6")
    R("a4.1c", "4.1", "O braço do exoesqueleto (elemento 8) tem, no CAD",
      "As propriedades do braço do exoesqueleto (elemento 8) na Tabela 7 são estimativas da geometria reconstruída "
      "com náilon 6/6 em peça oca, material atribuído segundo a planilha, e não propriedades do produto; ele desloca "
      "o centro de massa do conjunto em 0,194° em relação ao eixo do braço, e a alavanca, o elemento 78 e a "
      "braçadeira não são corpos separados no modelo.",
      "F: massa (163,951 g) e distância (47,362 mm) estão nas Tabelas 7 e 13")
    R("a4.1d", "4.1", "Pelo teorema de Steiner, Icm + M d2 = 0,113765",
      "Os momentos de inércia da Tabela 7 satisfazem o teorema de Steiner, e a amplitude do momento gravitacional, "
      "M g d, é de 10,550 N·m no membro e 10,617 N·m no conjunto.",
      "F: I_cm e I_O do membro e do conjunto estão na Tabela 7")
    R("a4.1e", "4.1", "O came desenhado nas duas figuras é o contorno",
      "O came das duas figuras é o contorno externo da Figura 15A da patente; ajustado por escala e giro, dá "
      "R20 = 31,96 mm e 32,11 mm nas Figuras 14C e 14D da patente, e adotou-se a média, R20 = 32,035 mm "
      "(R20/R = 1,21). De uma figura para a outra, o giro absoluto medido do came é de 61,3°, e a cinemática do cabo "
      "560 com A e D desenhados prevê 76,8°: os dois desenhos discordam em 15,5°.",
      "M: valores mantidos")
    R("a4.1f", "4.1", "A Tabela 9 traz as propriedades de massa",
      "A Tabela 9 traz as propriedades de massa do conjunto que gira em torno do pivô 584, com a capa de náilon 6/6 e "
      "a mola de aço no CAD; elas satisfazem o teorema de Steiner, M g d vale 10,55 N·m no membro e 11,45 N·m no "
      "conjunto, e o centro de massa do apoio de braço desloca o do conjunto em 0,77° em relação ao eixo maior.",
      "U: fusão com o parágrafo seguinte; I_cm e I_O do conjunto estão na Tabela 9")
    X("a4.1g", "4.1", "Pelo teorema de Steiner, Icm + M d2 = 0,140841",
      "U: conteúdo fundido no parágrafo anterior")

    # ------------------------------------------------------------------ 4.2
    R("a4.2a", "4.2", "No exoesqueleto 1, os 29 pontos extraídos cobrem",
      "No exoesqueleto 1, os 29 pontos extraídos cobrem θ* de 42,909° a 193,017° (elevação de 180,1° a 30,0°), com "
      "espaçamento irregular, de 2,87° a 8,03° em θ*, maior valor de 147,310 u.p. em 99,8° de elevação e média de "
      "81,840 u.p. No artigo de Okabe, Brittes e Brito (2026), a curva baseada nessa patente tem máximo perto de 70° "
      "de elevação; os documentos disponíveis não permitem dizer se a diferença vem da figura usada ou da leitura "
      "do eixo.",
      "F: θ* do maior valor (123,196°) está na Tabela 16")
    R("a4.2b", "4.2", "No exoesqueleto 2, foram extraídos da Figura 16 da patente 48 pontos",
      "No exoesqueleto 2, foram extraídos da Figura 16 da patente 48 pontos da curva tracejada, 47 da pontilhada e "
      "51 da contínua (Figura 8b). As três partem de razão ligeiramente negativa, efeito da leitura, e cruzam zero "
      "em 14,24°, 14,36° e 14,23°, respectivamente. A pontilhada tem máximo interior de 1,0777 divisão entre 81,87° "
      "e 96,99° e termina em 0,0134 divisão em 170,82°; a contínua cresce até 4,6319 divisões em 170,28°; e a "
      "tracejada, após um patamar de 1,37 a 1,40 divisão entre cerca de 100° e 150°, sobe até 2,4432 divisões em "
      "169,80°.",
      "M: todos os valores mantidos")
    R("a4.2c", "4.2", "No exoesqueleto 3, a RM foi mantida em 101",
      "No exoesqueleto 3, a RM foi mantida em 101 dos 106 pontos extraídos de cada curva, onde fecha com AASM + AWM "
      "(Tabela 11). A AASM tem máximo de 75,55 em Θ = 1°, com o trecho de sustentação quase constante que a patente "
      "atribui à Z11 (Tabela 17), e vale 16,25 em −75° e 20,78 em 30°; a AWM é um cosseno puro, −78,22 cos Θ.",
      "F: o fechamento de 0,94 unidade está na Tabela 11, e o trecho acima de 95% do pico, na Tabela 17")
    R("a4.2d", "4.2", "Nos marcadores, 76 dos 80 com leitura",
      "Nos marcadores, 76 dos 80 lidos têm o símbolo encontrado na imagem junto ao valor, com desvio RMS de 0,36 "
      "unidade; a AWM tem amplitude de 78,11, contra 78,22 na curva grau a grau, e a RM é negativa em todos, de "
      "−1,48 (Θ = −14°) a −37,34 (Θ = 26°): a figura nunca mostra o peso do braço todo sustentado. Os 3 últimos "
      "marcadores ficam acima do limite de subida do modelo, Θ = 22,0°, e não entram nos ajustes.",
      "M: valores mantidos")
    R("a4.2e", "4.2", "Do came, a Figura 15B da patente dá o perfil",
      "Do came, a Figura 15B da patente dá o perfil do fundo do canal (Figura 14a): na Z10, raio entre 0,994 e 1,004 "
      "R20, constante como pede R20 = R21; na Z11, queda contínua de 0,961 para 0,663 R20, com R23 < R22; e, na Z12, "
      "trecho reto, com desvio máximo de 0,003 R20. A razão r/ρ fica entre 0,999 e 1,000 na Z10, entre 0,894 e 0,974 "
      "na Z11 e entre 0,670 e 1,000 na Z12 (Figura 14b): usar ρ no lugar de r superestimaria o momento da mola em até "
      "12% na Z11 e em até 49% na Z12.",
      "M: valores mantidos")

    # ------------------------------------------------------------------ 4.3
    R("a4.3a", "4.3", "As verificações da seção 3.11 acompanham",
      "As verificações da seção 3.11 acompanham o cálculo nos três modelos. No exoesqueleto 1, os resíduos "
      "(Tabela 10) são da ordem do erro de arredondamento, exceto o do trabalho virtual, limitado pelo truncamento "
      "da diferença finita.",
      "C: conectivos encurtados")
    R("a4.3b", "4.3", "No exoesqueleto 3, os resíduos (Tabela 11)",
      "No exoesqueleto 3, os resíduos (Tabela 11) são da ordem do erro de arredondamento, exceto os limitados pela "
      "diferença finita ou pela resolução da medida. Nas peças do apoio de braço, as distâncias entre eixos diferem "
      "do desenho em até 1,36 mm e os ângulos em menos de 2°, e as duas medidas do giro rejeitam a hipótese de came "
      "espelhado.",
      "F: a nota da Tabela 11 indica quais resíduos são limitados por quê")

    # ------------------------------------------------------------------ 4.4
    R("a4.4a", "4.4", "Com h = 22,701 mm e θoff congelados",
      "Com h = H⟨sub⟩CAL⟨/sub⟩ e θ⟨sub⟩off⟨/sub⟩ congelados, a varredura de X⟨sub⟩pose⟨/sub⟩, com K da Equação (58), "
      "reproduz o par identificado (K = 174,676). A origem de H⟨sub⟩CAL⟨/sub⟩, ao contrário, não pôde ser "
      "reproduzida: com X⟨sub⟩pose⟨/sub⟩ e K reidentificados para cada h, o RMSE tem mínimo interior de 1,682 u.p. "
      "em h ≈ 24,0 mm e fica abaixo de 2 vezes esse mínimo de h = 19,25 a 31,00 mm; com K e a extensão na pose "
      "livres, a curva não determina h. H⟨sub⟩CAL⟨/sub⟩ é mantido como parâmetro congelado de origem não reproduzida "
      "porque o par (K, X⟨sub⟩pose⟨/sub⟩) foi identificado nesse valor e porque o ponto morto correspondente, em "
      "30,5° de elevação, fica a 0,5° do início da zona neutra indicado na patente.",
      "F: X_pose = 37,383 mm está na Tabela 12, e o RMSE de 1,8305 u.p., na Tabela 16")
    R("a4.4b", "4.4", "Pelo espaçamento entre as curvas, Equação (61)",
      "Pelo espaçamento entre as curvas, Equação (61), s⟨sub⟩0⟨/sub⟩ vale 311,148 mm na pontilhada, 300,750 mm na "
      "tracejada e 291,956 mm na contínua, com RMSE de 0,194 mm nas 234 equações. A ordem é a das pré-tensões "
      "descritas na patente, pois menor s⟨sub⟩0⟨/sub⟩ significa maior extensão em qualquer ângulo, e os passos entre "
      "curvas, 10,40 e 8,79 mm, são da mesma ordem. Adotou-se o s⟨sub⟩0⟨/sub⟩ da tracejada, de pré-tensão "
      "intermediária; a seção 4.8 mostra o efeito de adotar o das outras duas.",
      "M: valores mantidos")
    R("a4.4c", "4.4", "A identificação é estável: entre as faixas",
      "A identificação é estável: entre as faixas de θ⟨sub⟩el⟨/sub⟩ testadas, o s⟨sub⟩0⟨/sub⟩ da tracejada varia de "
      "299,81 a 301,95 mm, e o ruído de extração dá desvio padrão de 0,772 mm nessa curva. O sinal oposto de "
      "θ⟨sub⟩b,pose⟨/sub⟩ piora o espaçamento (RMSE de 0,406 mm), o deslocamento da abscissa praticamente não o "
      "melhora, e a abscissa espelhada deixaria o elástico frouxo em todos os ângulos.",
      "C: o RMSE de referência, 0,194 mm, está no parágrafo anterior")
    R("a4.4d", "4.4", "As três estimativas do fator G coincidem",
      "As três estimativas do fator G coincidem (Figura 15a), com dispersão mediana de 0,84% entre 20° e 165°, e o "
      "fim da curva pontilhada confirma o resultado de forma independente: extrapolada com os dois últimos pontos, a "
      "razão dessa curva chega a zero em 171,19°, onde s = 309,75 mm, a 1,40 mm do s⟨sub⟩0⟨/sub⟩ identificado pelo "
      "espaçamento.",
      "M: valores mantidos")
    R("a4.4e", "4.4", "No exoesqueleto 3, os parâmetros não publicados estão na Tabela 14.",
      "No exoesqueleto 3, os parâmetros não publicados estão na Tabela 14. Com o giro do came da Figura 14D da "
      "patente, o ajuste da Equação (64) nos 97 pontos de Θ = −75° a 21°, abaixo do limite de subida, dá a mola "
      "adotada, que trabalha de 158 N em −75° a 114 N em 21°. A Tabela 15 reúne esse ajuste, o feito com o peso do "
      "apoio de braço somado ao alvo, ambos refeitos nos marcadores, e, para comparação, o da escala do artigo de "
      "Okabe, Brittes e Brito (2026).",
      "F: k e x0 dos dois ajustes estão nas Tabelas 14 e 15")
    R("a4.4f", "4.4", "Nos marcadores, a qualidade do ajuste é praticamente",
      "Nos marcadores, a qualidade do ajuste é praticamente a mesma, mas a divisão entre k e x⟨sub⟩0⟨/sub⟩ muda, com "
      "força na pose quase igual (Tabela 15). Com x⟨sub⟩0⟨/sub⟩ fixado e só k ajustado, o R⟨sup⟩2⟨/sup⟩ fica a menos "
      "de 0,01 do máximo de x⟨sub⟩0⟨/sub⟩ = 241 a 537 mm na curva e de 254 a 685 mm nos marcadores, com força na "
      "pose de 147 a 170 N e de 144 a 168 N: a curva fixa o nível da força da mola, mas não separa a rigidez do "
      "alongamento, e adotou-se o par de maior R⟨sup⟩2⟨/sup⟩ na curva grau a grau.",
      "M: faixas de x0 e de força mantidas")

    # ------------------------------------------------------------------ 4.5
    R("a4.5a", "4.5", "A forma do perfil é reproduzida, com duas ressalvas",
      "A forma do perfil é reproduzida, com duas ressalvas: os quatro parâmetros não publicados foram identificados "
      "contra os mesmos 29 pontos da avaliação, de modo que a aderência não é validação independente, e a incerteza "
      "da extração é desconhecida. Os resíduos, ordenados por θ*, formam três zonas de sinal alternado com 25 dos 29 "
      "pontos: o modelo superestima o torque acima de 155° de elevação e entre 45° e 94° e o subestima entre 100° e "
      "150°, o que sugere diferença sistemática de forma, e não só dispersão de digitalização. No último ponto, além "
      "do ponto morto (θ*⟨sub⟩pm⟨/sub⟩ = 192,5°), o modelo prevê −1,71 u.p. e a curva registra 0,44 u.p., diferença "
      "coerente com a ausência da protuberância no modelo.",
      "N: as duas ressalvas e o padrão dos resíduos mantidos")
    R("a4.5b", "4.5", "No exoesqueleto 2, com os s0 do espaçamento",
      "No exoesqueleto 2, com os s⟨sub⟩0⟨/sub⟩ do espaçamento, o fator G lido na Figura 16 da patente e a forma "
      "m/(1000 τ⟨sub⟩g⟨/sub⟩) prevista pelo modelo diferem (Figura 15b): normalizada em 90°, a razão entre os dois "
      "vale 0,26 em 20°, 0,79 em 60°, 1,34 em 120° e 2,94 em 165°, e a razão calculada não reproduz a figura: com "
      "escala comum às três curvas, R⟨sup⟩2⟨/sup⟩ = −0,417 (pontilhada), −1,529 (tracejada) e −0,620 (contínua). "
      "Como o s implícito na figura concorda com o do CAD (0,84 mm RMS), a causa não é s nem, como causa principal, "
      "o braço de momento, que depende da derivada de s; ela aponta para o torque do peso usado pela patente ou para "
      "a definição da ordenada, que a patente não permite separar.",
      "N: resultado negativo e sua causa provável mantidos")
    R("a4.5c", "4.5", "O ajuste de forma, com s0 e escala livres",
      "O ajuste de forma, com s⟨sub⟩0⟨/sub⟩ e escala livres em cada curva, absorve essa diferença em s⟨sub⟩0⟨/sub⟩: "
      "294,34 mm na pontilhada, 213,40 mm na tracejada e 0,00 mm, limite inferior da busca, na contínua, longe dos "
      "valores do espaçamento e com escalas por curva que contrariam o atuador único da patente; é, por isso, "
      "resultado secundário (Figura 17a). Com escala comum (Figura 17b), o ajuste ordena os comprimentos de "
      "referência como as pré-tensões, mas não reproduz a forma da curva pontilhada, de menor pré-tensão.",
      "M: valores mantidos")
    R("a4.5d", "4.5", "No exoesqueleto 3, com o giro do came da Figura 14D da patente, uma mola linear",
      "No exoesqueleto 3, com o giro do came da Figura 14D da patente, uma mola linear acompanha a forma geral da "
      "curva AASM (Figura 18a; Tabelas 15 e 17), mas não o início da subida nem o patamar, porque a força que "
      "reproduziria a curva não é linear no alongamento (Figura 18b); ajustada à própria curva, ela não constitui "
      "validação independente.",
      "C: conectivos encurtados")
    R("a4.5e", "4.5", "Nos 24 marcadores abaixo do limite de subida, os dados",
      "Nos 24 marcadores abaixo do limite de subida, os dados que a patente efetivamente publica, o ajuste tem a "
      "mesma qualidade que na curva (Tabela 17), e o resíduo forma três trechos de sinal alternado (Figura 19b): o "
      "modelo fica acima da AASM de Θ = −74° a −38°, abaixo de −34° a 10° e acima de 14° a 18°; a mola linear sobe "
      "antes da AASM, não alcança o patamar, mais curto e mais tardio no modelo, e cai mais devagar perto do limite.",
      "U: fusão com o parágrafo seguinte; resíduo médio e posição do erro máximo estão na Tabela 17")
    X("a4.5f", "4.5", "Nos marcadores, o resíduo forma três trechos",
      "U: conteúdo fundido no parágrafo anterior")
    R("a4.5g", "4.5", "Como a AWM entra igual no modelo e na patente",
      "Como a AWM entra igual no modelo e na patente, a RM do modelo, AASM do modelo mais AWM, herda o erro da AASM: "
      "RMSE de 0,88 N·m nos 24 marcadores com RM lida abaixo do limite. A RM, porém, varia bem menos que a AASM "
      "nessa faixa, 19,0 unidades contra 57,8, e o mesmo erro absoluto dá R⟨sup⟩2⟨/sup⟩ de só 0,088 (Figura 19a): o "
      "torque que sobra para o usuário, pequeno perto da horizontal, é o que a mola linear reproduz pior.",
      "M: valores mantidos")

    # ------------------------------------------------------------------ 4.6
    R("a4.6a", "4.6", "No exoesqueleto 1, a Tabela 18 caracteriza",
      "No exoesqueleto 1, a Tabela 18 caracteriza o mecanismo de 30° a 180,1° de elevação. O cabo fica tracionado em "
      "todos os pontos avaliados, e a razão de 1,01 entre a extensão máxima e o comprimento livre significa que a "
      "mola precisaria ser estendida a cerca do dobro de seu comprimento livre. O braço de momento cresce de "
      "12,5 mm em θ* = 42,917° até o teto |OA| em θ* = 97,9° e depois decresce até se anular no ponto morto.",
      "F: teto de 22,919 mm e ponto morto em θ* = 192,532° (elevação de 30,485°) estão na Tabela 18")
    R("a4.6b", "4.6", "Se a ordenada da patente estivesse em N·m",
      "Se a ordenada da patente estivesse em N·m, K estaria em N/mm, a tração máxima no cabo chegaria a 9,5 kN, e o "
      "pico do torque do cabo, 147,07 N·m, seria 13,2 vezes o pico gravitacional do conjunto, que o maior braço "
      "disponível equilibraria com cerca de 487 N. Por esses valores, implausíveis num dispositivo vestível, a curva "
      "publicada é tratada como qualitativa quanto à magnitude: o modelo reproduz a forma do torque, mas não sua "
      "escala física.",
      "N: argumento de plausibilidade mantido; K δmáx está na Tabela 18")
    R("a4.6c", "4.6", "No exoesqueleto 2, o regime II ocupa",
      "No exoesqueleto 2, o regime II ocupa θ⟨sub⟩el⟨/sub⟩ de 0° a 24,549° (q* = 87,1°, com s = 375,9 mm no "
      "contato), e o braço de momento é positivo em toda a faixa, sem ponto morto, de 6,142 mm na transição a "
      "34,785 mm em θ⟨sub⟩el⟨/sub⟩ = 109,2°, igual a |OP|, porque no regime I a linha de ação passa por P "
      "(Tabela 22).",
      "C: dois períodos fundidos")
    R("a4.6d", "4.6", "Com s0 = 300,750 mm, a extensão vai de",
      "A extensão vai de 78,10 mm com o braço pendente a 7,20 mm em 180°, sem afrouxamento, com deformação máxima de "
      "26,0% do comprimento de referência; com K = K⟨sub⟩40⟨/sub⟩, a força vai de 199,15 N a 18,35 N.",
      "F: s0 = 300,750 mm, valor adotado, está na Tabela 13")
    R("a4.6e", "4.6", "A transmissão τ/Fs",
      "A transmissão τ/F⟨sub⟩s⟨/sub⟩ = (r/R) C⟨sub⟩1⟨/sub⟩ sin(γ − θ), em N·mm por N, cresce até 77,79 mm em "
      "Θ = 9,6° e cai perto do limite de subida (Figura 20c); de Θ = −75° à horizontal, é multiplicada por 4,4, com "
      "o crescimento conjunto de r e de m⟨sub⟩a⟨/sub⟩ (Tabela 19). Da pose até o limite de subida, a mola encurta "
      "93,1 mm.",
      "F: r de 13,57 para 32,08 mm e m_a de 33,94 para 63,26 mm estão na Tabela 19")
    R("a4.6f", "4.6", "Com a mola adotada, a força cai de 159 N",
      "Com a mola adotada, a força cai de 159 N na pose a 113 N no limite de subida, com alongamento mínimo de "
      "230,6 mm, enquanto a tração no cabo 560, F⟨sub⟩a⟨/sub⟩ = F⟨sub⟩s⟨/sub⟩ r/R, cresce de 63 N na pose a 159 N "
      "em Θ = −7,3° e cai a 137 N no limite: é a transmissão, e não a força, que faz o torque subir. Da pose ao "
      "limite, a mola libera 12,68 J, igual ao trabalho do torque calculado, como exige o princípio dos trabalhos "
      "virtuais, e devolve 80% dos 15,87 J que o peso exige para erguer o conjunto.",
      "M: forças e balanço de energia mantidos")

    # ------------------------------------------------------------------ 4.7
    R("a4.7a", "4.7", "No exoesqueleto 1, a família de curvas para sete",
      "No exoesqueleto 1, a família de curvas para sete valores de h (Figura 21) não se abre de modo uniforme: o "
      "espalhamento, máximo menos mínimo em cada θ*, tem nós em θ* = 68,03° (9,35 u.p.) e 185,71° (0,18 u.p.) e "
      "máximo de 106,79 u.p. em θ* = 130,38°. Os pontos perto dos nós quase não informam sobre h, cuja "
      "discriminação se concentra de θ* = 100° a 160° (63° a 123° de elevação).",
      "M: valores mantidos")
    R("a4.7b", "4.7", "Com K e Xpose congelados, a curva determina h",
      "Com K e X⟨sub⟩pose⟨/sub⟩ congelados, a curva determina h dentro de 0,145 mm a 1% do RMSE mínimo, mas isso não "
      "é identificação independente: K e X⟨sub⟩pose⟨/sub⟩ foram identificados no próprio H⟨sub⟩CAL⟨/sub⟩, e a "
      "proximidade do mínimo é esperada por construção. O trio (K, X⟨sub⟩pose⟨/sub⟩, H⟨sub⟩CAL⟨/sub⟩) é "
      "internamente consistente, e o ajuste é muito sensível a h, mas isso não substitui a medição da ancoragem no "
      "dispositivo real.",
      "N: ressalva sobre a circularidade mantida")
    R("a4.7c", "4.7", "Os critérios de validade física não usam os pontos",
      "Os critérios de validade física não usam os pontos extraídos, embora o de tração dependa da extensão na pose, "
      "identificada contra eles. Fechamento e trabalho virtual foram atendidos nos 10.402 valores de h, este com "
      "resíduo máximo de 7,4 × 10⟨sup⟩−8⟨/sup⟩ mm/rad. O critério decisivo é a tração: com X⟨sub⟩pose⟨/sub⟩ "
      "congelada, aumentar h aumenta o curso do cabo e rebaixa a extensão mínima, sempre em θ* = 42,917°, onde a "
      "demanda gravitacional é de só 1,2% do pico, até anulá-la na fronteira de tração, h = 32,886 mm. Os valores "
      "viáveis formam o intervalo contíguo de 8,000 mm, borda inferior da grade, a 32,885 mm (4.979 valores), e a "
      "cota do CAD, H⟨sub⟩CAD⟨/sub⟩ = 34,785 mm, fica fora dele: o cabo afrouxaria no início da faixa, com extensão "
      "mínima de −2,257 mm, e o RMSE seria de 43,48 u.p. (R⟨sup⟩2⟨/sup⟩ = 0,093).",
      "M: fronteira de tração e resultado para a cota do CAD mantidos")
    R("a4.7d", "4.7", "No exoesqueleto 2, o fechamento dos dois regimes",
      "No exoesqueleto 2, o fechamento dos dois regimes (s > 0 e s − x > 0) e o trabalho virtual foram atendidos em "
      "todos os valores de e⟨sub⟩c⟨/sub⟩, com resíduo máximo de 7,5 × 10⟨sup⟩−8⟨/sup⟩ mm/rad, mas a extensão não "
      "negativa do elástico só em 446 dos 602, com e⟨sub⟩c⟨/sub⟩ ≤ 42,20 mm; acima disso, com o s⟨sub⟩0⟨/sub⟩ "
      "adotado, o elástico afrouxa perto de 180° (com e⟨sub⟩c⟨/sub⟩ = 45 mm, de 170,43° a 180°). A transição de "
      "regime vai de θ⟨sub⟩el⟨/sub⟩ = 30,56° (e⟨sub⟩c⟨/sub⟩ = 20 mm) a 21,74° (e⟨sub⟩c⟨/sub⟩ = 50 mm), e a "
      "Tabela 20 e a Figura 23 mostram a família de curvas para cinco valores de e⟨sub⟩c⟨/sub⟩.",
      "M: valores mantidos")
    R("a4.7e", "4.7", "A comparação com a Figura 17 da patente, não digitalizada",
      "A comparação com a Figura 17 da patente, não digitalizada, é visual: nela, as três curvas partem de perto de "
      "14°, e a de maior excentricidade atinge o máximo perto de 100° e cruza as outras entre cerca de 155° e 160°; "
      "no modelo, as curvas de τ/τ⟨sub⟩g⟨/sub⟩ têm máximo entre 62,4° e 69,3°, mais cedo quanto maior "
      "e⟨sub⟩c⟨/sub⟩, e se cruzam perto de 144°. A sequência de máximo, vale e subida perto de 180° é reproduzida, "
      "com o máximo e o cruzamento mais cedo que na patente.",
      "M: valores mantidos")
    R("a4.7f", "4.7", "No exoesqueleto 3, o cabo da mola sai do canal em toda",
      "No exoesqueleto 3, o cabo da mola sai do canal em toda a faixa do ajuste para giros do came entre −86° e +40° "
      "(Figura 24a); abaixo de −86°, chegaria à ponta de baixo do rebaixo. Nessa faixa, o melhor ajuste com k e "
      "x⟨sub⟩0⟨/sub⟩ positivos ocorre com o came girado de −49°: R² = 0,953, RMSE de 0,63 N·m, k = 2,053 N/mm e "
      "x⟨sub⟩0⟨/sub⟩ = 121,2 mm (Figura 24b). Com esse giro, a Z11 do modelo vai de −22,7° a 2,4° e a saída na Z12, "
      "de −53,2° a −51,2°, dentro das marcas da patente, que não entram no ajuste: a curva da patente parece "
      "corresponder a uma montagem diferente da desenhada nas Figuras 14C e 14D da patente, com o came girado em "
      "relação à primária ou com a âncora em outra posição.",
      "M: valores mantidos; a inferência continua apresentada como sugestão")
    R("a4.7g", "4.7", "Com a mesma mola e o mesmo cabo, a troca de furo",
      "Com a mesma mola e o mesmo cabo, a troca de furo desloca o máximo do torque de Θ = −24,4° a 17,4°, com a "
      "força da mola entre 98,3 e 165,5 N (Figura 25a): os giros horários atrasam a subida do torque e o concentram "
      "perto do limite de subida, e os anti-horários a antecipam e reduzem o torque com o braço erguido. Com essa "
      "mola, nenhuma montagem reproduz a curva da patente melhor que a desenhada, para a qual ela foi ajustada "
      "(Tabela 21).",
      "C: remissão repetida à Tabela 21 retirada")
    R("a4.7h", "4.7", "Com outra mola ajustada a cada montagem",
      "Com outra mola ajustada a cada montagem (Figura 25b), as montagens horárias dão R² de 0,887 a 0,953, todas "
      "com k e x⟨sub⟩0⟨/sub⟩ positivos; entre as anti-horárias, a de +1 furo chega a R² = 0,916 com k = 0,008 N/mm "
      "e x⟨sub⟩0⟨/sub⟩ de 15,2 m, isto é, com força quase constante, e as de +2 a +4 furos só melhoram o ajuste com "
      "rigidez negativa, sem mola física. A curva da patente é, assim, compatível com o came girado dois furos no "
      "sentido horário, a −50,62°, 1,6° do melhor giro contínuo, e com uma mola de cerca de 2,1 N/mm na escala "
      "adotada; a patente não diz em que furo estava o came quando a Figura 16 da US 9.737.374 B2 foi gerada.",
      "M: valores mantidos")

    # ------------------------------------------------------------------ 4.8
    R("a4.8a", "4.8", "No exoesqueleto 2, a forma normalizada pelo pico",
      "No exoesqueleto 2, a forma normalizada pelo pico independe de K (Figura 27): com o s⟨sub⟩0⟨/sub⟩ adotado, o "
      "pico do elástico, em θ⟨sub⟩el⟨/sub⟩ = 79,1°, fica dentro da faixa de 70° a 120° em que a patente prefere a "
      "força máxima, e a forma do elástico fica ligeiramente acima da do peso entre 48,40° e 83,74°, com no máximo "
      "+0,039, e abaixo entre 83,74° e 177,02°, com até −0,272 em 139,2°.",
      "F: pico do peso em 89,8° na Tabela 23")
    R("a4.8b", "4.8", "Em N·m, a comparação só existe sob a hipótese",
      "Em N·m, a comparação só existe sob a hipótese K = K⟨sub⟩40⟨/sub⟩: a Figura 28 e a Tabela 22 descrevem um "
      "cenário de projeto, e não o dispositivo comercial. O torque do elástico atinge 4,38 N·m, 10,7° abaixo do pico "
      "de τ⟨sub⟩g⟨/sub⟩, e continua positivo abaixo da transição, porque o elemento 78 está a 7,754 mm do eixo, "
      "enquanto a Figura 16 da patente mostra razão nula abaixo de cerca de 14°.",
      "F: ângulo do pico, 79,1°, já dado no parágrafo anterior e na Tabela 23")
    R("a4.8c", "4.8", "Com o s0 das outras duas curvas, K40 vai a",
      "Com o s⟨sub⟩0⟨/sub⟩ das outras duas curvas, K⟨sub⟩40⟨/sub⟩ vai a 3,21 e 2,17 N/mm, e o pico de τ, a 4,52 N·m "
      "em 75,5° e 4,32 N·m em 81,7°: a distribuição angular da assistência depende da curva de referência. No "
      "modelo, a subcompensação recai sobre a faixa acima da horizontal, outra forma da limitação apontada por Nasr, "
      "Ferguson e McPhee (2022), leitura que vale para o modelo, pois essa forma depende da geometria do CAD, que "
      "não reproduz a Figura 16 da patente.",
      "C: mesma ressalva, com menos palavras")
    R("a4.8d", "4.8", "No exoesqueleto 3, pela Equação (51), o torque",
      "No exoesqueleto 3, o torque gravitacional do conjunto, Equação (51), tem máximo quase com o eixo na "
      "horizontal (Tabela 23), onde o membro responde por 10,55 N·m, e o apoio de braço, por 0,90 N·m, 9% do membro.",
      "F: máximo de 11,45 N·m em Θ = −0,6° na Tabela 23")
    R("a4.8e", "4.8", "Na escala adotada, a AWM é o torque do peso",
      "Na escala adotada, a AWM é o torque do peso do membro de referência, e a curva da patente se compara com ele "
      "nos próprios marcadores: AASM/|AWM| vai de 0,31 (Θ = 30°) a 0,98 (Θ = −14°), passa de 90% em 11 "
      "marcadores, de −30° a 10°, no trecho de sustentação quase constante da Z11, e vale 96% na horizontal. A RM, "
      "o que o usuário ainda sustenta, vai de 0,20 N·m (Θ = −14°) a 5,04 N·m (Θ = 26°) e cresce nas duas pontas da "
      "faixa (Figura 29a).",
      "M: valores mantidos")
    R("a4.8f", "4.8", "Com o apoio de braço, a AASM cobre de 51%",
      "Com o apoio de braço, a AASM cobre de 51% (Θ = −58°) a 90% (Θ = −14°) do torque do peso do conjunto nos 24 "
      "marcadores abaixo do limite de subida, com média de 74% e 89% na horizontal, e deixa ao usuário de 1,00 N·m "
      "(Θ = −74°) a 3,59 N·m (Θ = 18°); de Θ = −75° ao limite de subida, realiza 11,9 J, 77% dos 15,4 J que o peso "
      "do conjunto exige. O modelo com a mola adotada cobre de 71% (Θ = −42°) a 87% (Θ = −6°), com média de 78%, e "
      "realiza 12,2 J, 79% do trabalho do peso: sustenta menos que a patente perto da horizontal e mais nas pontas.",
      "M: valores mantidos")
    R("a4.8g", "4.8", "Normalizadas pelos picos (Figura 29b)",
      "Normalizadas pelos picos (Figura 29b), as formas da AASM e de τ⟨sub⟩g⟨/sub⟩ quase coincidem de Θ = −22,2° a "
      "3,3°, com diferença de no máximo 0,013: o pico da AASM fica 1,6° acima do de τ⟨sub⟩g⟨/sub⟩, e o do modelo, "
      "4,0° abaixo (Tabela 23). Fora desse trecho, a AASM cresce mais devagar abaixo de −22,2°, com diferença de até "
      "−0,255 em Θ = −50°, e cai mais cedo acima de 3,3°, até −0,315 em Θ = 21°, perto do limite de subida.",
      "F: ângulos dos três picos estão na Tabela 23")
    R("a4.8h", "4.8", "Nas poses desenhadas na patente (seção 4.1)",
      "Nas poses desenhadas na patente (seção 4.1), a comparação muda de natureza. Na da Figura 14C da patente "
      "(Θ = 10,25°), dentro da faixa da curva, o peso do conjunto vale 11,25 N·m (10,38 N·m do membro e 0,86 N·m "
      "do apoio), e a AASM, com 9,49 N·m, e o modelo, com 9,40 N·m, sustentam 84% dele. A da Figura 14D da patente "
      "(Θ = −87,93°), com o braço quase pendente, fica antes do início da curva, em Θ = −75°; extrapolado com a "
      "mesma mola, o modelo dá ali 1,67 N·m, 3,0 vezes os 0,57 N·m do peso. Modelo e peso se igualam em "
      "Θ = −78,6°: abaixo desse ângulo, a mola supera o peso, e o braço solto, no modelo sem atrito, sobe até ele, "
      "posição de repouso do conjunto (Figura 30).",
      "M: valores mantidos")
    R("a4.8i", "4.8", "A fração sustentada depende da montagem",
      "A fração sustentada depende da montagem e do alvo do ajuste: com o came dois furos no sentido horário e a "
      "mola ajustada a essa montagem, o modelo cobre de 60% (Θ = −50°) a 102% (Θ = −74°) do peso do conjunto nos "
      "marcadores, com média de 79%, iguala o peso em Θ = −73,5°, já dentro da faixa da curva, e dá 2,62 N·m na "
      "pose da Figura 14D da patente, 4,6 vezes o peso; com o peso do apoio somado ao alvo, cobre de 79% a 97%, com "
      "média de 87%, e iguala o peso em Θ = −75,3°. Em todas as configurações ajustadas à curva, a assistência fica "
      "abaixo do peso em quase toda a faixa e só o supera perto da posição pendente, abaixo de Θ = −78,6° a "
      "−73,5°.",
      "C: “conforme a configuração” retirado, pois a faixa já indica a dependência")
    R("a4.8j", "4.8", "Na escala do artigo de Okabe, Brittes e Brito (2026), com o máximo",
      "Na escala do artigo de Okabe, Brittes e Brito (2026), com o máximo da AASM em 30 N·m, 2,94 vezes a adotada "
      "aqui, a AWM valeria 2,9 vezes o torque do peso do membro de referência e 2,6 vezes o do membro do próprio "
      "artigo, de 11,97 N·m, e a AASM, de 1,51 a 2,64 vezes o torque do peso do conjunto nos marcadores: a "
      "assistência excederia o peso em toda a faixa. O ajuste nessa escala tem o mesmo x⟨sub⟩0⟨/sub⟩ e o mesmo R² "
      "(Tabela 15).",
      "M: valores mantidos")
    R("a4.8k", "4.8", "O compromisso apontado por Nasr, Ferguson e McPhee (2022) aparece aqui",
      "O compromisso apontado por Nasr, Ferguson e McPhee (2022) aparece aqui como escolha de forma: o came molda a "
      "transmissão, e a curva da patente sustenta quase todo o peso do membro em torno da horizontal, onde a demanda "
      "é maior, à custa de mais torque para o usuário na subida a partir do braço pendente e perto do limite de "
      "subida.",
      "C: conectivos encurtados")

    # ------------------------------------------------------------------ 4.9
    R("a4.9a", "4.9", "No exoesqueleto 1, o modelo não inclui a protuberância",
      "No exoesqueleto 1, o modelo não inclui a protuberância que, no dispositivo real, impede a inversão do torque "
      "além do ponto morto, em 30,5° de elevação, ressalva que atinge só esse trecho final e o último ponto "
      "extraído. Sem unidade na ordenada da patente, o torque não pode ser convertido para N·m; a origem de "
      "θ⟨sub⟩off⟨/sub⟩ e de H⟨sub⟩CAL⟨/sub⟩ não foi reconstituída; os quatro parâmetros foram identificados e "
      "avaliados contra os mesmos 29 pontos, de incerteza de extração não documentada; e a cota do CAD, "
      "H⟨sub⟩CAD⟨/sub⟩, viola o critério de tração.",
      "C: a distância de 0,5° à zona neutra da patente já está na seção 4.4")
    R("a4.9b", "4.9", "No exoesqueleto 3, a curva fixa o nível da força",
      "No exoesqueleto 3, a curva fixa o nível da força da mola, mas não k e x⟨sub⟩0⟨/sub⟩ separados; o resultado "
      "depende do giro do came, em que as Figuras 14C e 14D da patente discordam em 15,5°; a ancoragem do CAD limita "
      "a subida a Θ = 22,0°, contra 30° na curva; e, abaixo de Θ = −75°, inclusive na pose da Figura 14D da patente "
      "e na posição de repouso calculada, o modelo é extrapolado.",
      "C: lista de limitações em um só período")


# ====================================================================================== capítulo 5
def capitulo5():
    R("a5a", "5", "Este trabalho reconstruiu em CAD",
      "Este trabalho reconstruiu em CAD, a partir dos desenhos das patentes, três mecanismos passivos de apoio ao "
      "braço, compôs as propriedades de massa do conjunto que gira com o braço com os parâmetros de de Leva (1996) e "
      "formulou, para cada mecanismo, a cinemática de circuito fechado em forma fechada e o torque estático em "
      "função do ângulo, confrontado com o torque gravitacional e com a curva da patente. Os parâmetros não "
      "publicados foram identificados sob restrições declaradas, e, nos três modelos, as relações de circuito e o "
      "princípio dos trabalhos virtuais fecham dentro da precisão numérica ou da resolução das medidas.",
      "C: conectivos encurtados")
    R("a5b", "5", "No exoesqueleto 1, o princípio dos trabalhos virtuais fixou",
      "No exoesqueleto 1, o princípio dos trabalhos virtuais fixou a extensão da mola no caminho completo do cabo, "
      "ℓ = s − Rψ, rejeitando a formulação sem o arco, que ajusta melhor a curva, e separou o braço de momento, de "
      "no máximo 22,9 mm, da distância de cerca de 283 mm até o ponto de tangência, confusão que superestimaria o "
      "torque mais de 12 vezes. O modelo reproduz a forma da curva publicada, com R⟨sup⟩2⟨/sup⟩ = 0,998 nos mesmos "
      "29 pontos usados para fixar os parâmetros, dois deles de origem não reproduzida, mas não sua escala física; o "
      "cabo só fica tracionado com h ≤ 32,886 mm, o que exclui a cota do CAD, e, com K e a extensão na pose livres, "
      "a curva não determina h. O ponto morto, a 30,5° de elevação, libera o braço nas posturas de não trabalho, à "
      "custa de subcompensação abaixo de 94°.",
      "C: ângulos dos picos remetidos ao parágrafo comparativo, que já os traz")
    R("a5c", "5", "No exoesqueleto 2, o espaçamento entre as três curvas",
      "No exoesqueleto 2, o espaçamento entre as três curvas da Figura 16 da patente determina os comprimentos de "
      "referência do elástico, 311,15, 300,75 e 291,96 mm, sem depender da escala da ordenada nem da rigidez, "
      "resultado confirmado pelo fim da curva pontilhada; o início das curvas, perto de 14°, fica a 0,9° do contato "
      "calculado com o elemento de encosto sobre o eixo, posição preferida pela patente. A forma do torque prevista "
      "com a geometria do CAD, porém, não reproduz as curvas, provavelmente pelo torque do peso ou pela definição da "
      "ordenada usados na patente, e a rigidez não é identificável pela figura. Sob a hipótese de 40% do torque do "
      "peso em 90°, o torque atinge 4,38 N·m em 79,1°, dentro da faixa preferida pela patente, e fica abaixo do "
      "peso, em forma normalizada, acima de 83,74°; o elástico só fica tracionado em toda a faixa com "
      "e⟨sub⟩c⟨/sub⟩ ≤ 42,20 mm.",
      "C: faixa de 70° a 120° remetida à seção 4.8")
    R("a5d", "5", "No exoesqueleto 3, o came e o cabo de ancoragem moldam",
      "No exoesqueleto 3, came e cabo de ancoragem moldam juntos o torque: de Θ = −75° à horizontal, a transmissão "
      "entre a força da mola e o torque no ombro é multiplicada por 4,4, e o braço da mola é o raio efetivo do came, "
      "e não o cotado, que superestimaria o momento em até 49% na Z12. Na escala da AWM da patente, uma mola linear "
      "de k = 0,492 N/mm reproduz a curva AASM com R⟨sup⟩2⟨/sup⟩ = 0,901 (0,906 nos marcadores), o que fixa o nível "
      "da força da mola, mas não k e x⟨sub⟩0⟨/sub⟩ separados; girado de −49°, ou montado dois furos no sentido "
      "horário, o came eleva o R⟨sup⟩2⟨/sup⟩ a 0,953 e põe as zonas Z11 e Z12 dentro das marcas da patente, cuja "
      "curva parece corresponder a outra montagem. Na horizontal, a AASM sustenta 96% do peso do membro e 89% do "
      "peso do conjunto; na faixa da curva, realiza 77% do trabalho do peso e deixa mais torque ao usuário nas "
      "pontas; e a ancoragem desenhada limita a subida a Θ = 22,0°.",
      "C: conectivos encurtados; todos os valores mantidos")
    R("a5e", "5", "Comparados os três (Figura 31 e Tabela 23)",
      "Comparados os três (Figura 31 e Tabela 23), o pico de assistência fica 8,0° acima do pico gravitacional no "
      "primeiro, 10,7° abaixo no segundo e quase coincide com ele no terceiro, 91° contra 89,4°; a faixa sem torque "
      "com o braço baixado vem de uma protuberância no primeiro e do elemento de encosto no segundo e não existe no "
      "terceiro, no curso analisado. A comparação fica respondida quanto aos ângulos e à forma dos perfis, mas não "
      "quanto à magnitude, que fica na unidade da patente no primeiro e só chega a N·m pela hipótese "
      "K = K⟨sub⟩40⟨/sub⟩ no segundo e pela escala da AWM da própria patente no terceiro.",
      "C: conectivos encurtados")
    R("a5f", "5", "Não dependem da escala do torque os ângulos",
      "Não dependem da escala do torque os ângulos dos picos, dos pontos mortos e das transições, a forma "
      "normalizada dos perfis, os comprimentos de referência do elástico e as verificações de fechamento e de "
      "trabalho virtual; dependem dela os valores em N·m, e todos dependem da geometria reconstruída de desenhos sem "
      "cotas. Os resultados referem-se a três dispositivos, ao indivíduo de referência e ao membro estendido sem "
      "ferramenta na mão, numa análise estática e plana; outros percentis, configurações de cotovelo ou carga na mão "
      "exigem refazer o procedimento com os parâmetros correspondentes.",
      "N: parágrafo mantido quase integralmente")
