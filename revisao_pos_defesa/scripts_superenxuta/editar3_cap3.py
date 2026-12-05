"""Edições do capítulo 3. Equações, circuitos, relações angulares, braços de momento, lei elástica, trabalhos
virtuais, critérios de identificação e de varredura ficam; sai a narração do que as figuras e a tabela nova mostram."""
from editar3_base import ed


def registrar():
    # ------------------------------------------------------------------ abertura
    ed("p095", "3", "reescrever", "O trabalho é teórico-computacional: as seções",
       "O trabalho é teórico-computacional, e as seções deste capítulo seguem as etapas da Figura 9, com os "
       "exoesqueletos 1, 2 e 3 tratados nessa ordem, como no capítulo 4. Cada mecanismo tem notação própria, definida "
       "no trecho que trata dele: um mesmo símbolo, como R, C, φ, β ou s, pode ter significados diferentes de um "
       "mecanismo para outro.",
       notas=["U: fundido com p096", "F: as etapas estão na Figura 9"])
    ed("p096", "3", "excluir", "Cada mecanismo tem notação própria", notas=["U: conteúdo em p095"])
    ed("p097", "3", "reescrever", "O membro superior é o mesmo nos três modelos",
       "O membro superior é o mesmo nos três modelos: o do indivíduo masculino de referência de de Leva (1996), de "
       "73,0 kg e 1,741 m, de cujas tabelas vêm massa, centro de massa e raio de giração de braço, antebraço e mão, "
       "segmentos em série alinhados ao eixo do braço, com o cotovelo estendido e sem ferramenta na mão; o torque do "
       "peso usa g = 9,80665 m/s⟨sup⟩2⟨/sup⟩.",
       notas=["C: redação condensada; dados e hipóteses do membro ficam"])

    # ------------------------------------------------------------------ 3.1
    ed("p102", "3.1", "reescrever", "No exoesqueleto 1, o gerador de torque foi reconstruído",
       "No exoesqueleto 1, o gerador de torque foi reconstruído no Autodesk Fusion sobre os desenhos da US 9.889.554 "
       "B2, sobretudo a vista em corte da Figura 42 da patente (Figura 4b), e escalado por uma estimativa de medida "
       "antropométrica; a reconstrução dá as constantes geométricas, a pose de referência e as propriedades de massa de "
       "cada peça (seção 4.1). Como dependem do fator de escala, da interpretação de desenhos sem cotas e do material "
       "atribuído a cada peça, essas grandezas são classificadas como “medidas em CAD”, e não como dimensões ou "
       "propriedades do dispositivo comercial.",
       notas=["C: redação condensada; a classificação de origem fica"])
    ed("p103", "3.1", "reescrever", "No exoesqueleto 2, o circuito do mecanismo da EP",
       "No exoesqueleto 2, o circuito do mecanismo da EP 3 504 033 B1 (Mizera et al., 2023) foi fechado no modelo em "
       "CAD, com as grandezas da Tabela 5 (seção 4.1); o elemento 78, Anlageelement na patente, é chamado aqui de "
       "elemento de encosto. A planilha de composição inercial identifica o modelo como Ottobock IX Shoulder Air, mas, "
       "como a patente não nomeia o produto, a correspondência entre o produto, o CAD e os desenhos da patente não está "
       "documentada.",
       notas=["F: os componentes estão na Figura 5"])
    ed("p104", "3.1", "reescrever", "No exoesqueleto 3, a US 9.737.374 B2 (Doyle, 2017) não traz",
       "No exoesqueleto 3, a US 9.737.374 B2 (Doyle, 2017) não traz cotas do mecanismo nem rigidez e comprimento livre "
       "da mola: as Figuras 14C, 14D, 15A e 15B da patente são a única fonte geométrica, e a Figura 16 da patente traz, "
       "sem unidade na ordenada, o momento do dispositivo (AASM), o do peso do braço (AWM) e o resultante (RM) em função "
       "do ângulo Θ do apoio de braço (Figura 8c; seção 3.3). A polia secundária 570, solidária à primária 564, é o came "
       "(Figura 6b), cujo canal a patente divide em três zonas: raio constante na Z10, continuamente decrescente na Z11 "
       "e trecho reto na Z12. O modelo é plano, representa só a rotação do apoio de braço em torno do pivô 584, e seu "
       "circuito foi fechado no CAD na pose da Figura 14D da patente, com as grandezas da Tabela 7 (seção 4.1).",
       notas=["U: fundido com p105"])
    ed("p105", "3.1", "excluir", "O modelo é plano e representa só a rotação", notas=["U: conteúdo em p104"])

    # ------------------------------------------------------------------ 3.2
    ed("p107", "3.2", "reescrever", "Nos três modelos, o momento de inércia de cada corpo",
       "Nos três modelos, o momento de inércia de cada corpo, do membro e das peças do exoesqueleto, é transportado ao "
       "eixo de rotação do braço pelo teorema de Steiner:", notas=["C: ajuste de redação"])
    ed("p108", "3.2", "reescrever", "em que IO é o momento de inércia",
       "em que I⟨sub⟩O⟨/sub⟩ e I⟨sub⟩cm⟨/sub⟩ são os momentos de inércia em relação ao eixo de rotação e ao eixo "
       "paralelo pelo centro de massa, M a massa e d a distância entre os eixos. O momento de inércia não entra no "
       "torque estático do peso, que depende só da massa e da posição do centro de massa (seção 3.7).",
       notas=["M: definições da Equação (1) mantidas"])
    ed("p109", "3.2", "reescrever", "No exoesqueleto 2, o membro de referência fica em série",
       "No exoesqueleto 2, os segmentos ficam em série a partir de O, e o momento de inércia de cada um no centro de "
       "massa é M⟨sub⟩s⟨/sub⟩ (k L)⟨sup⟩2⟨/sup⟩, com k o raio de giração transversal em fração do comprimento L; os "
       "resultados (Tabela 6) coincidem com os da planilha de composição inercial.",
       notas=["M: relação do raio de giração mantida"])
    ed("p110", "3.2", "reescrever", "No exoesqueleto 3, o membro de referência fica alinhado",
       "No exoesqueleto 3, a comparação da seção 4.8 usa também o membro do artigo de Okabe, Brittes e Brito (2026), "
       "cujas massas correspondem às frações de de Leva (1996) para 82,8 kg de massa corporal.",
       notas=["U: a hipótese de alinhamento do membro passou para a Tabela de convenções (seção 3.3)"])

    # ------------------------------------------------------------------ 3.3
    ed("p112", "3.3", "reescrever", "Os três mecanismos são tratados como planos",
       "Os três mecanismos são planos, com origem O no eixo de rotação do braço, ângulos medidos a partir de +x no "
       "sentido anti-horário, u(x) = (cos x, sin x), comprimentos em milímetros e ângulos em graus, com uma única "
       "conversão para radianos dentro das contas. A Figura 10 e a Tabela ⟦conv⟧ resumem as convenções de cada modelo, "
       "formalizadas pelas Equações (2) a (7).",
       notas=["U: as convenções de cada mecanismo passaram para a tabela nova"])
    ed("p116", "3.3", "reescrever", "No exoesqueleto 1, a variável independente é q",
       "No exoesqueleto 1, a variável q é o ângulo interno θ* entre os elos, referido ao desenho:",
       notas=["C: ajuste de redação"])
    ed("p117", "3.3", "reescrever", "com θ* e a defasagem angular α do desenho",
       "com θ* e a defasagem α do desenho em radianos. O ângulo φ⟨sub⟩pat⟨/sub⟩ da curva da patente e a elevação "
       "anatômica θ⟨sub⟩el⟨/sub⟩ (θ na seção 2.1) relacionam-se com θ* por",
       notas=["U: a referência de φpat (horizontal) passou para a tabela nova"])
    ed("p118", "3.3", "reescrever", "em que θoff = 133,017° é a calibração",
       "em que θ⟨sub⟩off⟨/sub⟩ = 133,017° é a calibração angular identificada (seção 3.9); faixas e pose estão na "
       "Tabela ⟦conv⟧. O ângulo φ⟨sub⟩pat⟨/sub⟩ não deve ser confundido com φ, direção da linha do cabo calculada pelo "
       "modelo (seção 3.4).",
       notas=["U: faixa de φpat, θ* e elevação e sentido de crescimento passaram para a tabela nova"])
    ed("p119", "3.3", "reescrever", "O torque τ do modelo é positivo no sentido anti-horário",
       "Como a patente apresenta o torque do cabo positivo no sentido em que ele eleva o braço, oposto ao de τ "
       "(anti-horário, de θ* crescente), a curva calculada que se compara à da patente é −τ.",
       notas=["C: redação condensada; a convenção de sinal fica"])
    ed("p120", "3.3", "reescrever", "No exoesqueleto 2, O fica no eixo da articulação 20",
       "No exoesqueleto 2, q é a direção da alavanca OP, de comprimento ⟨i⟩e⟨/i⟩ (seção 3.4), e a anteversão "
       "θ⟨sub⟩el⟨/sub⟩, abscissa das Figuras 16 e 17 da patente, dispensa conversão em elevação. O modelo iguala o giro "
       "do elemento de apoio do braço em relação à barra 18 à anteversão, hipótese (Tabela ⟦conv⟧) que a patente não "
       "garante e da qual dependem as comparações angulares com essas figuras. O eixo do braço aponta na direção "
       "θ⟨sub⟩el⟨/sub⟩ − 90°, e q se relaciona com θ⟨sub⟩el⟨/sub⟩ por",
       notas=["U: fundido com p121; origem, eixos e definição da anteversão passaram para a tabela nova"])
    ed("p121", "3.3", "excluir", "O eixo do braço aponta na direção", notas=["U: conteúdo em p120"])
    ed("p122", "3.3", "reescrever", "em que qpose é a direção de OP",
       "em que q⟨sub⟩pose⟨/sub⟩ é a direção de OP na pose do CAD e θ⟨sub⟩b,pose⟨/sub⟩ = 7,962°, o ângulo do braço com "
       "a horizontal nessa pose, positivo acima dela, com o sinal conferido no CAD (Tabela 5); o torque do peso tem "
       "sinal oposto ao de τ em toda a faixa de 0° a 180°.",
       notas=["U: o sentido positivo de τ passou para a tabela nova"])
    ed("p123", "3.3", "reescrever", "No exoesqueleto 3, O fica no eixo do pivô 584",
       "No exoesqueleto 3, q é o ângulo entre C⟨sub⟩2⟨/sub⟩ (seção 3.4) e a horizontal, no referencial do CAD, e "
       "cresce quando o braço desce; a abscissa da Figura 16 da patente é Θ, o ângulo do eixo maior do apoio de braço "
       "com a horizontal (Tabela ⟦conv⟧). No CAD, o eixo maior fica 26,741° além de C⟨sub⟩2⟨/sub⟩, no sentido em que q "
       "cresce, e, portanto,",
       notas=["U: referencial, pose, elevação e hipótese de alinhamento passaram para a tabela nova"])
    ed("p124", "3.3", "reescrever", "e a pose do CAD está em Θ = −88,465°",
       "As propriedades de massa estão no referencial da peça, o da Figura 14D da patente girado, com os ângulos "
       "a⟨sub⟩i⟨/sub⟩ medidos a partir do eixo maior; o torque do peso tem sinal oposto ao de τ.",
       notas=["U: a pose (Θ = −88,465°) e o sentido positivo de τ passaram para a tabela nova"])

    # ------------------------------------------------------------------ 3.4
    ed("p126", "3.4", "reescrever", "No exoesqueleto 1, o circuito vetorial do gerador de torque passa",
       "No exoesqueleto 1, o circuito vetorial do gerador de torque liga o pivô O, a ancoragem A do cabo, o ponto T em "
       "que o cabo tangencia o tambor e o centro D do tambor (Figura 11); o vetor fixo de O a A, no referencial do "
       "desenho, é", notas=["C: redação condensada; os pontos do circuito ficam definidos"])
    ed("p127", "3.4", "reescrever", "em que h e p são as componentes desse vetor",
       "em que h e p são as componentes desse vetor no referencial do elo proximal. A posição h da ancoragem, o "
       "parâmetro geométrico mais incerto, fica explícita em todas as equações: a cota do CAD, H⟨sub⟩CAD⟨/sub⟩ = 34,785 "
       "mm, difere do valor adotado, H⟨sub⟩CAL⟨/sub⟩ = 22,701 mm (seção 3.9). Com u⟨sub⟩⊥⟨/sub⟩(x) = (−sin x, cos x), o "
       "fechamento do circuito é", notas=["M: valores de h e definição de u⊥ mantidos"])
    ed("p128", "3.4", "reescrever", "em que s é o comprimento do vão livre do cabo",
       "com s o vão livre do cabo, de A a T, R o raio do tambor e C a distância de O a D. As componentes da Equação (9) "
       "são as equações escalares de fechamento:", notas=["M: definições mantidas"])
    ed("p129", "3.4", "reescrever", "Isolando-se os termos em φ",
       "Isolados os termos em φ, o lado esquerdo é o vetor (s, R) girado de φ, e o sistema tem solução fechada, sem "
       "iteração:", notas=["M: passo da solução fechada mantido"])
    ed("p130", "3.4", "reescrever", "A grandeza ρ é a distância da ancoragem",
       "em que ρ é a distância de A a D; a tangente só existe se ρ > R, condição verificada em cada ponto. O ponto em "
       "que o cabo deixa o tambor é", notas=["U: fundido com p131", "M: condição de existência mantida"])
    ed("p131", "3.4", "excluir", "O ponto em que o cabo deixa o tambor é", notas=["U: conteúdo em p130"])
    ed("p132", "3.4", "reescrever", "Na primeira formulação, o mesmo ponto é obtido",
       "Na primeira formulação, o mesmo ponto vem da distância b = |OT| e do ângulo β entre a linha do elo, de O a D, e "
       "o segmento OT, pela lei dos cossenos nos triângulos O, A, T e O, D, T:", notas=["M: triângulos mantidos"])
    ed("p136", "3.4", "reescrever", "Nota: desenho da patente em cinza, na pose de referência.",
       "Nota: desenho da patente em cinza, na pose de referência; O é o pivô 151, A a ancoragem do cabo, D o centro do "
       "tambor 183 e T o ponto de tangência. O vetor B foi desenhado com h = H⟨sub⟩CAD⟨/sub⟩ = 34,785 mm, medida de 151 "
       "ao longo do 150, e p = 3,155 mm, a 90°, até o 176, onde fica A (componentes tracejadas). O alinhamento pelo "
       "pivô 151 e pelo centro do tambor 183 faz O e D coincidirem por construção; a posição de A no 176 é o que a "
       "sobreposição testa. Com h = H⟨sub⟩CAL⟨/sub⟩ = 22,701 mm, valor adotado no modelo, A fica 12,084 mm abaixo, "
       "sobre a perna h. À direita, ampliação da região do pivô, com o vetor B e o braço m.",
       notas=["C: nota condensada; medidas e o que a sobreposição testa ficam"])
    ed("p137", "3.4", "reescrever", "em que φB = atan2(By, Bx)",
       "em que φ⟨sub⟩B⟨/sub⟩ = atan2(B⟨sub⟩y⟨/sub⟩, B⟨sub⟩x⟨/sub⟩) é a direção de B. As duas vias são comparadas na "
       "seção 3.11, e a cadeia usa a Equação (14), que não depende do sinal de β. O braço de momento é a distância "
       "perpendicular de O à linha de ação do cabo, que passa por A com direção u(φ):",
       notas=["M: critério de escolha da Equação (14) mantido"])
    ed("p139", "3.4", "reescrever", "No exoesqueleto 2, a ancoragem A do elástico fica na barra 18",
       "No exoesqueleto 2, a ancoragem A do elástico fica na barra 18, e P, no pino do rasgo da alavanca solidária ao "
       "braço (Figura 12). No CAD, o elástico prende-se a uma peça articulada nesse pino (C⟨sub⟩3⟨/sub⟩ e "
       "β⟨sub⟩c⟨/sub⟩ na Tabela 5), que se alinha ao elástico, de modo que a força age no pino, como na Figura 22 da "
       "patente; a alavanca é, assim, o segmento OP, de comprimento ⟨i⟩e⟨/i⟩ = e⟨sub⟩c⟨/sub⟩ = 34,785 mm e direção q, "
       "e a peça só entra no fechamento com o comprimento medido no CAD (seção 4.1). O vetor fixo de A a O e as "
       "posições de P e do centro do elemento 78 são",
       notas=["C: redação condensada; a justificativa da força no pino fica"])
    ed("p143", "3.4", "reescrever", "Em cada regime, as incógnitas são s e ψ",
       "Em cada regime, as incógnitas são s e ψ, e, como os demais termos são conhecidos para cada q, a solução é "
       "fechada; nos regimes I e II, respectivamente,", notas=["C: ajuste de redação"])
    ed("p147", "3.4", "reescrever", "Nota: desenho da patente em cinza, girado",
       "Nota: desenho da patente em cinza, girado para a orientação de leitura; linhas pontilhadas: eixo do braço; à "
       "direita, ampliação da região do pivô. Em cada pose, o modelo foi calculado na anteversão lida no desenho, "
       "θ⟨sub⟩el⟨/sub⟩ = 96,5° com o braço elevado e −2,2° com o braço baixado, e alinhado pelo centro da articulação 20 "
       "(O) e pela extremidade inferior do elástico desenhado, junto à braçadeira da barra 18 (A), que coincidem por "
       "construção; só P e o elemento 78 testam o modelo. O P do modelo fica a 1,8 mm do pino do elástico desenhado "
       "com o braço elevado e a 4,7 mm com o braço baixado, e, com o braço baixado, o centro do elemento 78 do CAD "
       "fica a 22,7 mm do ponto em que o elástico desenhado se dobra.",
       notas=["F: os circuitos de cada regime estão rotulados na figura"])
    ed("p148", "3.4", "reescrever", "O contato do elástico com o elemento 78 não é imposto",
       "O contato com o elemento 78 não é imposto por um ângulo, mas detectado pelo sinal do produto vetorial",
       notas=["C: ajuste de redação"])
    ed("p149", "3.4", "reescrever", "O regime II ocorre quando κ ≥ 0",
       "O regime II ocorre quando κ ≥ 0, isto é, quando o elemento 78 ficaria do outro lado da reta AP se o elástico "
       "não o contornasse. O ângulo de contato q* é a raiz de κ, obtida por bissecção, com o elemento 78 entre A e P; "
       "nele, s e m coincidem nos dois regimes, porque A, o elemento 78 e P estão alinhados e o trecho x completa o "
       "comprimento (seção 4.6).", notas=["M: critério de contato e continuidade mantidos"])
    ed("p151", "3.4", "reescrever", "O mecanismo tem um grau de liberdade",
       "O mecanismo tem um grau de liberdade: a variável primária é q, e as secundárias, S e φ, porque o cabo sai "
       "tangente à polia, com θ = φ + σ 90°, e a tangência elimina uma incógnita, não uma equação; o lado σ = −1, "
       "θ = φ − 90°, é o confirmado na pose do CAD. Com d = A − D, a solução é fechada:",
       notas=["C: ajuste de redação"])
    ed("p158", "3.4", "reescrever", "A segunda forma vem do fechamento",
       "A segunda forma vem do fechamento, b = −S u(θ) − C⟨sub⟩1⟨/sub⟩ u(γ): como a linha do cabo passa por A, o braço "
       "m⟨sub⟩a⟨/sub⟩ só depende de θ e não passa de C⟨sub⟩1⟨/sub⟩. Esse vetor define o torque porque o apoio de "
       "braço, com o chassi, as polias, a mola e o cabo 634, gira em torno de O como um corpo rígido, sobre o qual o "
       "único esforço externo do mecanismo é a tração F⟨sub⟩a⟨/sub⟩ do cabo 560, em T.",
       notas=["M: justificativa de corpo rígido mantida"])

    # ------------------------------------------------------------------ 3.5
    ed("p160", "3.5", "reescrever", "No exoesqueleto 1, admitido o cabo inextensível",
       "No exoesqueleto 1, com o cabo inextensível, a extensão da mola acompanha a variação do caminho total do cabo, "
       "o vão livre s mais o arco enrolado no tambor, que varia porque o vão gira em relação ao elo distal. Sendo ψ o "
       "ângulo entre o cabo e o elo, reduzido a (−π, π),", notas=["C: ajuste de redação"])
    ed("p162", "3.5", "reescrever", "O sinal do termo do arco foi fixado",
       "O sinal do arco foi fixado pelo princípio dos trabalhos virtuais (seção 3.8): num mecanismo conservativo, o "
       "trabalho da tração no cabo iguala o do torque no elo, o que exige", notas=["C: ajuste de redação"])
    ed("p163", "3.5", "reescrever", "com q em radianos. A extensão da mola é referida",
       "com q em radianos. A extensão é referida a um comprimento, e não a um ângulo: sendo X⟨sub⟩pose⟨/sub⟩ a extensão "
       "da mola na pose de referência, θ*⟨sub⟩pose⟨/sub⟩ = 115,017°, o caminho em que a mola atinge o comprimento livre "
       "e a lei da mola são", notas=["C: ajuste de redação"])
    ed("p164", "3.5", "reescrever", "em que δ é a extensão elástica, F a tração",
       "em que δ é a extensão, não negativa porque o cabo traciona, mas não empurra, F a tração no cabo e K a rigidez; "
       "o comprimento livre só entra pela diferença X⟨sub⟩pose⟨/sub⟩ = L⟨sub⟩pose⟨/sub⟩ − L⟨sub⟩livre⟨/sub⟩. A força "
       "do cabo atua no tambor em T, com direção oposta a u(φ), e o torque em relação a O é o produto vetorial plano",
       notas=["M: lei elástica e ponto de aplicação mantidos"])
    ed("p165", "3.5", "reescrever", "Como K é identificado contra a curva publicada",
       "Como K é identificado contra a curva publicada, de ordenada sem unidade declarada, o torque do cabo fica na "
       "unidade da curva, u.p. (unidade da patente); K só estaria em N/mm se u.p. correspondesse a N·m, o que os dados "
       "disponíveis não permitem afirmar (seção 4.6).", notas=["N: ressalva de unidade mantida"])
    ed("p166", "3.5", "reescrever", "No exoesqueleto 2, o elástico é tratado como linear",
       "No exoesqueleto 2, o elástico é linear e sem massa, com folga abaixo do comprimento livre: δ = max(s − "
       "s⟨sub⟩0⟨/sub⟩, 0) e F = K δ, com s⟨sub⟩0⟨/sub⟩ o valor de s em que ele atinge o comprimento livre. A patente "
       "não informa K, comprimento livre nem pré-tensão, e s⟨sub⟩0⟨/sub⟩ é identificado pelo espaçamento entre as "
       "curvas da Figura 16 da patente (seção 3.9).", notas=["M: lei elástica mantida"])
    ed("p167", "3.5", "reescrever", "A força do trecho ligado a A, f = −F u(ψ)",
       "A força do trecho ligado a A, f = −F u(ψ), atua em P no regime I e no centro do elemento 78 no regime II; o "
       "trecho x liga dois pontos da alavanca e exerce sobre eles forças iguais, opostas e colineares, sem momento "
       "resultante. O braço de momento com sinal e o torque são", notas=["M: justificativa mantida"])
    ed("p171", "3.5", "reescrever", "O perfil do canal foi extraído da Figura 15B",
       "O perfil do canal foi extraído da Figura 15B da patente, corte pelo plano do canal em que a área hachurada é o "
       "fundo, e o contorno fechado, centrado no furo 654 (pino 572), foi dividido pelo raio médio da zona Z10, R20, "
       "tomado como referência (Figura 14a).", notas=["Q: figura da patente qualificada", "C: ajuste de redação"])
    ed("p172", "3.5", "reescrever", "O cabo tracionado passa reto sobre concavidades",
       "Como o cabo tracionado passa reto sobre concavidades, o raio efetivo é a função suporte da envoltória convexa "
       "do canal: para cada direção φ⟨sub⟩c⟨/sub⟩ normal ao cabo, no referencial do came, r(φ⟨sub⟩c⟨/sub⟩) é a maior "
       "projeção dos pontos do canal nessa direção. Ele difere do raio ρ no ponto de saída, que é o que a patente cota "
       "(R20 a R25); a patente trata a força do cabo como tangencial ao raio (Doyle, 2017), o que só vale onde o cabo "
       "sai perpendicular a ele. Com β⟨sub⟩c⟨/sub⟩ o ângulo entre o raio do ponto de saída e o cabo,",
       notas=["M: definição do raio efetivo mantida"])
    ed("p173", "3.5", "reescrever", "Por simplificação, a polia de reversão 630",
       "Por simplificação, o cabo 634 é tomado na direção de 572 para 632, medida na Figura 14D da patente, como se a "
       "polia de reversão 630 estivesse no infinito, o que, numa geometria de teste, muda r em até 0,031 R20. Com mola "
       "linear, o torque é", notas=["N: hipótese e seu efeito mantidos"])

    # ------------------------------------------------------------------ 3.6
    ed("p179", "3.6", "reescrever", "No exoesqueleto 1, o torque do cabo se anula quando",
       "No exoesqueleto 1, o torque do cabo se anula quando a linha de ação passa pelo pivô (m = 0), e esse ponto morto "
       "tem forma fechada em h, vinda da primeira formulação:", notas=["C: ajuste de redação"])
    ed("p181", "3.6", "reescrever", "Fora do intervalo de 0° a 90° de atan2(p, h)",
       "Fora do intervalo de 0° a 90° de atan2(p, h), a Equação (45) devolve um ramo espúrio, identificado pela "
       "substituição na Equação (44), e a forma fechada é conferida contra a raiz de m(θ*) = 0 obtida por bissecção. "
       "Depois do ponto morto, o torque do cabo troca de sinal: o modelo não representa a protuberância que, na "
       "patente, restringe o gerador de força além do ângulo de transição (seção 2.3).",
       notas=["M: ramo espúrio e conferência mantidos"])

    # ------------------------------------------------------------------ 3.7
    ed("p187", "3.7", "reescrever", "O torque do peso de cada conjunto é calculado",
       "O torque do peso de cada conjunto é calculado independentemente do mecanismo, em N·m, e as comparações usam seu "
       "módulo, τ⟨sub⟩g⟨/sub⟩.", notas=["C: ajuste de redação"])
    ed("p189", "3.7", "reescrever", "em que M é a massa do conjunto, g = 9,80665",
       "em que M é a massa do conjunto e x⟨sub⟩g⟨/sub⟩, em milímetros, o braço horizontal do centro de massa; o módulo "
       "desconsidera o sentido do torque, que só se inverte no início da faixa (seção 4.8).",
       notas=["C: valor de g já dado na abertura do capítulo"])
    ed("p191", "3.7", "reescrever", "O conjunto reúne o membro humano e o braço",
       "O conjunto reúne o membro humano e o braço do exoesqueleto (elemento 8), cujo centro de massa é referido ao "
       "eixo da articulação 20 pela posição desse eixo no CAD (Tabela 6).", notas=["C: remissões redundantes retiradas"])

    # ------------------------------------------------------------------ 3.8
    ed("p195", "3.8", "reescrever", "Nos três mecanismos, o equilíbrio estático é escrito",
       "Nos três mecanismos, o equilíbrio estático é escrito pelo princípio dos trabalhos virtuais. Com vínculos "
       "ideais, as reações não realizam trabalho, e, num giro virtual δq do conjunto em torno de O, só realizam "
       "trabalho a força elástica, o peso do conjunto e o torque τ⟨sub⟩u⟨/sub⟩ que o usuário aplica ao braço. O "
       "trabalho da força elástica pode ser calculado pelo momento dela em relação a O ou pela variação do comprimento "
       "do caminho elástico; igualados, os dois dão o braço de momento como a derivada desse comprimento em relação a q, "
       "relação puramente geométrica que verifica a cinemática.", notas=["M: formulação mantida"])
    ed("p196", "3.8", "reescrever", "No exoesqueleto 1, o giro virtual δq é igual a δθ*",
       "No exoesqueleto 1, δq = δθ* (Equação (2)), e a força do cabo, f = −F u(φ), atua em T, extremidade do vetor b "
       "das Equações (15) a (17), de módulo b e a um ângulo β da linha do elo. Como o elo é rígido e gira em torno de "
       "O, o trabalho virtual dessa força é o do seu momento em relação a O, a componente z de b × f:",
       notas=["M: formulação mantida"])
    ed("p197", "3.8", "reescrever", "O produto vetorial retém só a componente de f",
       "O produto vetorial retém só a componente de f perpendicular a b, e, na faixa de operação, f aponta quase para o "
       "pivô: φ + β − q difere de 180° em no máximo 4,623°. Por isso, −b sin(φ + β − q), que coincide com o braço m da "
       "Equação (18), não passa de |B| = 22,919 mm, e tomar F b como torque, sem a projeção, superestimaria o resultado "
       "mais de 12 vezes.", notas=["M: valores mantidos"])
    ed("p198", "3.8", "reescrever", "O mesmo trabalho virtual pode ser calculado do lado da mola",
       "Do lado da mola, com o cabo inextensível, o giro δq estende a mola de δℓ = (dℓ/dq) δq, com ℓ da Equação (35), e "
       "a força F = K δ, que se opõe à extensão, realiza o trabalho −F δℓ/1000. Como as duas expressões valem para todo "
       "δq, (b × f)⟨sub⟩z⟨/sub⟩ = −F dℓ/dq, isto é, dℓ/dq = m, a Equação (36): a força se cancela, e a igualdade depende "
       "só da geometria, não de K, X⟨sub⟩pose⟨/sub⟩ nem s⟨sub⟩0⟨/sub⟩. É ela que fixa como o arco entra no caminho do "
       "cabo: das formulações ℓ = s, ℓ = s + Rψ e ℓ = s − Rψ, só a última a satisfaz (seção 4.3).",
       notas=["M: dedução mantida"])
    ed("p199", "3.8", "reescrever", "O peso deriva do potencial Vg",
       "O peso deriva do potencial V⟨sub⟩g⟨/sub⟩ = M g y⟨sub⟩G⟨/sub⟩/1000: num giro δq, o centro de massa sobe "
       "x⟨sub⟩g⟨/sub⟩ δq, com x⟨sub⟩g⟨/sub⟩ da Equação (48), e o peso realiza τ⟨sub⟩g,s⟨/sub⟩ δq, com "
       "τ⟨sub⟩g,s⟨/sub⟩ = −M g x⟨sub⟩g⟨/sub⟩/1000, o torque gravitacional com sinal, de módulo τ⟨sub⟩g⟨/sub⟩ "
       "(Equação (49)). Somados os três trabalhos, o princípio exige, para todo δq,", notas=["M: dedução mantida"])
    ed("p200", "3.8", "reescrever", "em que τu é o torque que o usuário precisa exercer",
       "em que τ⟨sub⟩u⟨/sub⟩ é o torque que o usuário exerce para manter o braço parado. Como τ está em u.p. e "
       "τ⟨sub⟩g,s⟨/sub⟩ em N·m, a soma só tem valor físico se u.p. corresponder a N·m, e a seção 4.8 compara apenas "
       "forma e ângulos de τ e τ⟨sub⟩g⟨/sub⟩.", notas=["N: ressalva de unidade mantida"])
    ed("p201", "3.8", "reescrever", "No exoesqueleto 2, o giro δq é igual a δθel",
       "No exoesqueleto 2, δq = δθ⟨sub⟩el⟨/sub⟩ (Equação (5)), e, com o elemento 78 pontual e sem atrito, o contato é "
       "um vínculo ideal. O vetor b vai de O ao ponto de aplicação da força do trecho ligado a A, com módulo b e a um "
       "ângulo β de OP, e f = −F u(ψ); como esse ponto é fixo na alavanca em cada regime, b e β são constantes:",
       notas=["M: formulação mantida"])
    ed("p203", "3.8", "reescrever", "Do lado do elástico, o giro δq muda s",
       "Do lado do elástico, δq muda s de (ds/dq) δq, e a força realiza −F δs/1000; como o contato não realiza "
       "trabalho, igualar as duas expressões dá (b × f)⟨sub⟩z⟨/sub⟩ = −F ds/dq, a Equação (41). O peso realiza "
       "τ⟨sub⟩g,s⟨/sub⟩ δq, com τ⟨sub⟩g,s⟨/sub⟩ = −M g x⟨sub⟩G⟨/sub⟩/1000 e x⟨sub⟩G⟨/sub⟩ = d cos(θ⟨sub⟩el⟨/sub⟩ − 90° "
       "+ a⟨sub⟩CG⟨/sub⟩), de módulo τ⟨sub⟩g⟨/sub⟩ (Equação (50)), e o princípio exige, para todo δq,",
       notas=["M: dedução mantida"])
    ed("p205", "3.8", "reescrever", "No exoesqueleto 3, num giro δq, em radianos",
       "No exoesqueleto 3, num giro δq, em radianos, o apoio de braço gira δΘ = −δq (Equação (7)), e a força elástica "
       "que realiza trabalho é a tração F⟨sub⟩a⟨/sub⟩ do cabo 560, em T (seção 3.4). Com a primária presa ao chassi, δq "
       "mudaria o vão S de m⟨sub⟩a⟨/sub⟩ δq; como o cabo 560 é inextensível e preso em A, a primária gira "
       "δθ⟨sub⟩p⟨/sub⟩ = −m⟨sub⟩a⟨/sub⟩ δq/R em relação ao chassi, e a mola estende-se de δx = −r δθ⟨sub⟩p⟨/sub⟩. "
       "Igualados os trabalhos virtuais das forças do cabo 560 e da mola,", notas=["M: dedução mantida"])
    ed("p206", "3.8", "reescrever", "que é a Equação (43): as duas vias dão o mesmo torque",
       "que é a Equação (43), com a diferença numérica entre as duas vias conferida na seção 4.3. O peso entra com "
       "τ⟨sub⟩g,s⟨/sub⟩, de sinal oposto ao de τ e módulo τ⟨sub⟩g⟨/sub⟩ (Equação (51)); como os três torques são "
       "positivos no sentido de Θ crescente e δΘ = −δq, o princípio exige, para todo δq,", notas=["M: dedução mantida"])
    ed("p208", "3.8", "reescrever", "A rotação das polias também sai do enrolamento",
       "A rotação das polias também sai do enrolamento: com o cabo 560 inextensível, S + R w é constante, com w o arco "
       "enrolado de T ao ponto 561, onde o cabo se prende à primária, e o giro absoluto das polias é φ − S/R mais uma "
       "constante, a única grandeza que depende do ponto 561 e do comprimento total do cabo, fixada pelo giro do came "
       "medido na Figura 14D da patente (seção 4.1).", notas=["M: relação mantida"])

    # ------------------------------------------------------------------ 3.9
    ed("p210", "3.9", "reescrever", "No exoesqueleto 1, a referência de comparação é a curva",
       "A Tabela 1 resume, para os três mecanismos, a curva usada, os dados extraídos e os parâmetros identificados. "
       "No exoesqueleto 1, a referência é a curva torque × ângulo da Figura 62 da US 9.889.554 B2 (Figura 8a), da qual "
       "foram extraídos 29 pontos, registrados em θ*.", notas=["C: ajuste de redação"])
    ed("p214", "3.9", "reescrever", "A patente não informa rigidez, pré-carga",
       "A patente não informa rigidez, pré-carga, comprimento livre nem posição exata da ancoragem. Os parâmetros não "
       "publicados, θ⟨sub⟩off⟨/sub⟩, h, X⟨sub⟩pose⟨/sub⟩ e K, foram identificados por mínimos quadrados contra os 29 "
       "pontos e congelados; como o procedimento original e a restrição de projeto considerada para h não estão "
       "disponíveis, só a parte descrita a seguir pôde ser reproduzida (seção 4.4).",
       notas=["N: limite da reprodução mantido"])
    ed("p216", "3.9", "reescrever", "Com h e θoff fixados, Xpose foi reidentificado",
       "Com h e θ⟨sub⟩off⟨/sub⟩ fixados, X⟨sub⟩pose⟨/sub⟩ foi reidentificado por varredura unidimensional, em passo de "
       "0,001 mm, com K dado pela Equação (58) em cada valor. O ajuste é avaliado pela raiz do erro quadrático médio "
       "(RMSE), pelo erro absoluto médio (MAE), pelo erro máximo e pelo coeficiente de determinação R⟨sup⟩2⟨/sup⟩, com "
       "o resíduo dado pelo torque calculado na convenção da patente, −τ, menos o valor extraído.",
       notas=["N: procedimento e indicadores mantidos"])
    ed("p217", "3.9", "reescrever", "O RMSE mede a aderência à curva extraída",
       "O RMSE mede a aderência à curva extraída, e não a validade física: duas formulações só são comparadas por ele "
       "depois de ambas satisfazerem as verificações físicas da seção 3.11.", notas=["N: critério mantido"])
    ed("p218", "3.9", "reescrever", "No exoesqueleto 2, as Figuras 16 e 17 da EP",
       "No exoesqueleto 2, as Figuras 16 e 17 da EP 3 504 033 B1 são apresentadas como representações exemplares das "
       "curvas de força que o dispositivo pode aplicar ao braço, sem informar se foram medidas ou calculadas nem a "
       "configuração que as gerou. A abscissa, a anteversão de 0° a 180°, tem grade a cada 20°, e a ordenada, sem "
       "rótulo nem valores, cinco divisões acima da linha de razão nula e uma abaixo.",
       notas=["C: ajuste de redação"])
    ed("p219", "3.9", "reescrever", "Segundo a patente, a ordenada da Figura 16",
       "Segundo a patente, a ordenada da Figura 16 da patente é o torque causado pelo peso próprio do braço e pela "
       "força peso, sem indicação do corpo a que esta se refere, dividido pelo torque aplicado pelo dispositivo. Com "
       "essa definição, a razão seria infinita onde o dispositivo não aplica torque, mas as curvas partem de zero perto "
       "de 14° e crescem com o ângulo; adotou-se, por isso, a razão inversa, torque do dispositivo dividido pelo do "
       "peso, a única coerente com a figura, inclusive com a subida das curvas tracejada e contínua perto de 180°, onde "
       "o torque do peso tende a zero.", notas=["N: justificativa da interpretação mantida"])
    ed("p220", "3.9", "reescrever", "Segundo a patente, as três curvas da Figura 16",
       "As três curvas da Figura 16 da patente foram geradas, segundo o documento, com um único atuador passivo e "
       "pré-tensões diferentes: quase nula na pontilhada e crescente na tracejada e na contínua. A Figura 17 da patente "
       "mantém a pré-tensão e desloca o ponto de ataque do atuador, cuja distância ao eixo da articulação cresce da "
       "curva pontilhada para a contínua, e sua ordenada é descrita só como a força aplicável ao braço.",
       notas=["N: dados da patente mantidos"])
    ed("p221", "3.9", "reescrever", "Os pontos das três curvas foram extraídos",
       "Os pontos das três curvas, extraídos neste trabalho, estão no arquivo fig16_curvas.csv; a leitura vertical foi "
       "dividida por 21,1311 para dar a razão em divisões da grade, e o erro mediano de sobreposição ficou abaixo de "
       "0,5 px, isto é, 0,024 divisão na ordenada e 0,38° na abscissa, sem avaliação independente da incerteza da "
       "extração.", notas=["N: dados da extração mantidos"])
    ed("p222", "3.9", "reescrever", "A Figura 16 da patente informa s0 de duas maneiras",
       "A Figura 16 da patente informa s⟨sub⟩0⟨/sub⟩ de duas maneiras independentes da escala da ordenada, o "
       "espaçamento entre as três curvas e o fim da curva pontilhada; o ajuste da forma de cada curva, com "
       "s⟨sub⟩0⟨/sub⟩ e escala livres, dá uma terceira estimativa, que depende também do braço de momento e do torque "
       "do peso do modelo. A primeira foi adotada, a segunda serve de verificação independente, e a terceira é mantida "
       "como resultado secundário (seção 4.5).", notas=["N: hierarquia das estimativas mantida"])
    ed("p225", "3.9", "reescrever", "Salvo indicação em contrário, os procedimentos desta seção",
       "Salvo indicação em contrário, usam-se só os pontos com 20° < θ⟨sub⟩el⟨/sub⟩ < 165°: abaixo de 24,55°, o modelo "
       "está no regime II e depende da posição do elemento 78, e a faixa de 40° a 150° da seção 4.4 mostra o efeito de "
       "excluir os pontos entre 20° e esse ângulo; perto de 180°, τ⟨sub⟩g⟨/sub⟩ tende a zero e a razão varia "
       "rapidamente com o ângulo.", notas=["N: faixa e justificativa mantidas"])
    ed("p233", "3.9", "reescrever", "Para expressar o torque em N·m, K foi fixado",
       "Para expressar o torque em N·m, K foi fixado por hipótese de projeto, e não identificado. O alvo, hipótese deste "
       "trabalho, é 40% do torque do peso em θ⟨sub⟩el⟨/sub⟩ = 90°, menor valor da alegação comercial de que o IX "
       "Shoulder Air reduz em 40% ou mais a sobrecarga no ombro no trabalho acima da cabeça (suitX, [202-]); a alegação "
       "não consta da patente, não informa as condições da medida e não foi verificada neste trabalho. O valor "
       "correspondente é", notas=["N: origem e limites da hipótese K40 mantidos"])
    ed("p235", "3.9", "reescrever", "No exoesqueleto 3, a Figura 16 da US 9.737.374 B2 foi digitalizada",
       "No exoesqueleto 3, a Figura 16 da US 9.737.374 B2 foi digitalizada com um ponto por grau de Θ = −75° a 30° nas "
       "três curvas. Cada curva tem 27 marcadores, de Θ = −74° a 30°, a cada 4°, ligados por linhas; os valores nos "
       "marcadores, que são os dados publicados, foram lidos no mesmo traçado e conferidos pelos símbolos encontrados "
       "na imagem e pelo fechamento RM = AASM + AWM. As marcas da figura atribuem à zona Z12 a faixa de Θ = −56,4° a "
       "−40,3° e à Z11, de −23,8° a 4,0°.", notas=["C: ajuste de redação"])
    ed("p236", "3.9", "reescrever", "A falta de unidade impede identificar a rigidez",
       "Sem unidade, a AASM sozinha não dá a rigidez em valor físico, mas a figura traz uma referência: a AWM é o "
       "momento do peso do braço, um cosseno de amplitude A, e igualar A ao torque do peso do membro de referência na "
       "horizontal (seção 3.2) leva a unidade da figura a N·m. Nessa escala, o torque da mola linear da Equação (43) é "
       "linear em k e em k x⟨sub⟩0⟨/sub⟩, ajustados por mínimos quadrados nos pontos de Θ = −75° até o limite de "
       "subida:", notas=["N: fundamento da escala mantido"])

    # ------------------------------------------------------------------ 3.10
    ed("p239", "3.10", "reescrever", "Em cada mecanismo, o parâmetro geométrico que pode ser",
       "Em cada mecanismo, o parâmetro geométrico pré-configurável no uso foi varrido com os demais congelados "
       "(Tabela 2). A varredura é um diagnóstico, e não uma otimização: nenhum parâmetro do modelo é substituído pelo "
       "resultado, e cada valor é testado por critérios de validade física que não usam a curva da patente.",
       notas=["N: natureza da varredura mantida"])
    ed("p242", "3.10", "reescrever", "No exoesqueleto 1, a varredura de h separa",
       "No exoesqueleto 1, a varredura de h separa o que a curva extraída informa sobre h do que a geometria impõe. K "
       "não é reidentificado em cada h, e s⟨sub⟩0⟨/sub⟩(h), Equação (37), é recalculado para manter X⟨sub⟩pose⟨/sub⟩ "
       "e, com ela, a pré-tensão de montagem, o que isola o efeito de h do da montagem; como a cota do CAD já é um nó da "
       "malha (Tabela 2), o acréscimo de H⟨sub⟩CAL⟨/sub⟩ e H⟨sub⟩CAD⟨/sub⟩ resulta em 10.402 valores distintos.",
       notas=["N: escolha de modelagem e malha mantidas"])
    ed("p243", "3.10", "reescrever", "Para cada h são calculados o RMSE",
       "Para cada h, calculam-se o RMSE contra os 29 pontos e três critérios de validade física: (i) tração, extensão "
       "da mola não negativa em toda a faixa, calculada sem a limitação da Equação (38), para que o afrouxamento do cabo "
       "apareça como extensão negativa; (ii) fechamento, tangente ao tambor (ρ > R) em toda a faixa; e (iii) trabalho "
       "virtual, resíduo da Equação (36) inferior a 10⟨sup⟩−6⟨/sup⟩ mm/rad. O torque gravitacional não entra em nenhum "
       "critério.", notas=["N: critérios mantidos"])
    ed("p245", "3.10", "reescrever", "No exoesqueleto 2, varreu-se ec",
       "No exoesqueleto 2, varreu-se e⟨sub⟩c⟨/sub⟩, a excentricidade do ponto de aplicação, parâmetro de ajuste "
       "previsto na patente e variado na Figura 17 da patente; com s⟨sub⟩0⟨/sub⟩ e K congelados, o elástico é o mesmo "
       "em toda a varredura.", notas=["F: a definição geométrica de ec está na Tabela 5"])
    ed("p246", "3.10", "reescrever", "No exoesqueleto 3, varreu-se o giro do came",
       "No exoesqueleto 3, varreu-se o giro do came em relação à primária, pré-configurável na montagem, grandeza menos "
       "certa da cadeia, porque os dois desenhos discordam (seção 4.1), e que decide em que zona o cabo da mola sai em "
       "cada Θ. Em cada giro, repetiu-se o ajuste da seção 3.9; só valem os giros em que o cabo da mola sai do canal em "
       "toda a faixa do ajuste, entre as duas pontas do rebaixo onde fica a âncora 573, e as marcas das zonas na Figura "
       "16 da US 9.737.374 B2 servem só de conferência.", notas=["N: critério de validade mantido"])
    ed("p247", "3.10", "reescrever", "Além do giro contínuo, foram testadas as montagens",
       "Foram testadas também as montagens que os furos permitem. Nas Figuras 14C e 14D da patente, cinco furos "
       "pequenos num arco em torno do pino 572 acompanham o came de uma figura para a outra; admitido, por hipótese, "
       "que a polia externa tenha furos correspondentes, o came pode ser fixado girado de j passos em relação ao "
       "desenho, com j de −4 a +4, positivo no sentido anti-horário na vista dessas figuras, e 5 − |j| pares de furos "
       "coincidem.", notas=["Q: figuras da patente qualificadas", "N: hipótese dos furos mantida"])

    # ------------------------------------------------------------------ 3.11
    ed("p250", "3.11", "reescrever", "No exoesqueleto 1, a cadeia de cálculo é conferida",
       "No exoesqueleto 1, seis verificações automáticas com tolerância declarada, que interrompem a execução se "
       "violadas, conferem a cadeia de cálculo a cada execução (resíduos na Tabela 9); o resíduo do trabalho virtual, "
       "Equação (36), é calculado por diferenças finitas centradas, com passo de 10⟨sup⟩−4⟨/sup⟩ grau, em 2.001 pontos. "
       "Testes com o pytest conferem ainda, entre outros pontos, a linearidade do torque em K e que s − Rψ é a única "
       "formulação testada que satisfaz o trabalho virtual.", notas=["U: fundido com p251"])
    ed("p251", "3.11", "excluir", "Testes automatizados, executados com o pytest", notas=["U: conteúdo em p250"])
    ed("p252", "3.11", "reescrever", "No exoesqueleto 2, as verificações são asserções",
       "No exoesqueleto 2, asserções com tolerância declarada, executadas a cada cálculo, interrompem-no se violadas e "
       "conferem, além do fechamento e do trabalho virtual, a continuidade na troca de regime e o caso limite p = 0. No "
       "exoesqueleto 3, os scripts conferem, com tolerância declarada, o fechamento com as grandezas do CAD, o caminho "
       "inverso, o trabalho virtual e a rotação das polias pelo enrolamento, e as massas e o came contra as figuras da "
       "patente.", notas=["U: fundido com p253"])
    ed("p253", "3.11", "excluir", "No exoesqueleto 3, os scripts executam verificações", notas=["U: conteúdo em p252"])

    # ------------------------------------------------------------------ legenda da Figura 13
    ed("l153", "3.4", "trocar", "Figura 13 – Circuito do cabo de ancoragem",
       trocas=[("contorno do came da Figura 15A ajustado", "contorno do came da Figura 15A da patente ajustado")],
       wt=True, notas=["Q: figura da patente qualificada"])
