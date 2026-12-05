"""Edições dos capítulos 4 e 5. Ficam os valores decisivos, os resultados negativos e as limitações; saem as
repetições de valores que estão nas tabelas e a narração do que as figuras mostram."""
from editar3_base import ed


def registrar():
    # ------------------------------------------------------------------ abertura do capítulo 4
    ed("p259", "4", "reescrever", "Salvo indicação em contrário, os números do exoesqueleto 1",
       "Salvo indicação em contrário, os resultados usam os parâmetros congelados das Tabelas 11 a 13: no exoesqueleto "
       "1, K = 174,68, H⟨sub⟩CAL⟨/sub⟩ = 22,701 mm e X⟨sub⟩pose⟨/sub⟩ = 37,383 mm; no exoesqueleto 2, a geometria do "
       "CAD, com e⟨sub⟩c⟨/sub⟩ = 34,785 mm, s⟨sub⟩0⟨/sub⟩ = 300,750 mm e K = K⟨sub⟩40⟨/sub⟩ = 2,55 N/mm; e, no "
       "exoesqueleto 3, a geometria do CAD, R20 = 32,035 mm, o giro do came medido na Figura 14D da US 9.737.374 B2 e a "
       "escala de 0,1349 N·m por unidade da figura, que iguala a AWM ao torque do peso do membro de referência.",
       notas=["F: a origem de cada parâmetro está nas Tabelas 11 a 13"])

    # ------------------------------------------------------------------ 4.1
    ed("p261", "4.1", "reescrever", "No exoesqueleto 1, a reconstrução da vista em corte",
       "No exoesqueleto 1, a reconstrução da vista em corte do gerador de torque forneceu as grandezas da Tabela 3, e o "
       "transporte dos momentos ao eixo da junta, a composição inercial da Tabela 4, cuja consistência foi conferida: "
       "I⟨sub⟩cm⟨/sub⟩ + M d⟨sup⟩2⟨/sup⟩ = 0,127111 + 0,321116 = 0,448227 kg·m⟨sup⟩2⟨/sup⟩, o momento de inércia no "
       "eixo da junta (Equação (1)), e M g d = 11,1619 N·m coincide com o pico do torque gravitacional da Equação (49) "
       "(seção 4.8).", notas=["U: fundido com p262 e p263", "M: verificação de Steiner mantida"])
    ed("p262", "4.1", "excluir", "A composição inercial do conjunto braço-exoesqueleto", notas=["U: conteúdo em p261"])
    ed("p263", "4.1", "excluir", "A consistência interna da Tabela 4", notas=["U: conteúdo em p261"])
    ed("p268", "4.1", "trocar", "Nota: d é a distância do centro de massa ao eixo da junta.",
       trocas=[(", e a amplitude do momento gravitacional é M g d = 11,1619 N·m.", ".")],
       notas=["U: M g d está no texto (p261)"])
    ed("p269", "4.1", "reescrever", "No exoesqueleto 2, a Tabela 5 reúne as grandezas",
       "No exoesqueleto 2, a Tabela 5 reúne as grandezas medidas no CAD e as derivadas, com a origem de cada uma. Na "
       "pose do CAD, o circuito dá s = 359,7679 mm até a ponta da peça de fixação do elástico, que difere do "
       "s⟨sub⟩pose⟨/sub⟩ medido em 1,4 × 10⟨sup⟩−4⟨/sup⟩ mm, menos que a resolução da medida, e o elemento 78 está a "
       "p = 7,754 mm do eixo da articulação, e não sobre ele, como a patente prefere (seção 4.8).",
       notas=["U: fundido com p273"])
    ed("p273", "4.1", "excluir", "Na pose do CAD, o circuito dá s = 359,7679", notas=["U: conteúdo em p269"])
    ed("p274", "4.1", "reescrever", "No modelo em CAD, o braço do exoesqueleto (elemento 8)",
       "O braço do exoesqueleto (elemento 8) tem, no CAD, 163,951 g e centro de massa a 47,362 mm do eixo da "
       "articulação 20, estimativas da geometria reconstruída com náilon 6/6 em peça oca, material atribuído segundo a "
       "planilha, e não propriedades do produto; ele desloca o centro de massa do conjunto em 0,194° em relação ao eixo "
       "do braço (Tabela 6), e a alavanca, o elemento 78 e a braçadeira não são corpos separados no modelo.",
       notas=["F: a massa acrescentada ao conjunto está na Tabela 6"])
    ed("p278", "4.1", "reescrever", "A consistência foi conferida pelo teorema de Steiner: para o membro humano",
       "Pelo teorema de Steiner, I⟨sub⟩cm⟨/sub⟩ + M d⟨sup⟩2⟨/sup⟩ = 0,113765 + 0,320911 = 0,434676 "
       "kg·m⟨sup⟩2⟨/sup⟩ no membro humano e 0,125134 + 0,310876 = 0,436010 kg·m⟨sup⟩2⟨/sup⟩ no conjunto, e a "
       "amplitude do momento gravitacional é M g d = 10,550 N·m no membro e 10,617 N·m no conjunto.",
       notas=["M: verificação de Steiner mantida"])
    ed("p279", "4.1", "reescrever", "No exoesqueleto 3, a Tabela 7 reúne as grandezas",
       "No exoesqueleto 3, as grandezas do CAD na pose de referência estão na Tabela 7, e o fechamento com elas, na "
       "Tabela 10.", notas=["C: ajuste de redação"])
    ed("p282", "4.1", "excluir", "Com esses valores, o fechamento tem resíduo de 0,0006 mm",
       notas=["F: resíduos de fechamento, de S e φ e de b na Tabela 10"])
    ed("p283", "4.1", "reescrever", "Na Figura 14D, q = 61,19°, contra 61,724° no CAD",
       "Na Figura 14D da patente, q = 61,19°, contra 61,724° no CAD, que reproduz, portanto, a pose dessa figura; na "
       "Figura 14C da patente, q = −36,99°, isto é, Θ = 10,25°.",
       notas=["Q: figuras da patente qualificadas", "F: a distância de A ao 562 desenhado está na Tabela 10"])
    ed("p284", "4.1", "reescrever", "O came desenhado nas duas figuras é o contorno externo",
       "O came desenhado nas duas figuras é o contorno externo da Figura 15A da patente; ajustado por escala e giro, "
       "ele dá R20 = 31,96 mm e 32,11 mm nas Figuras 14C e 14D da patente, e adotou-se a média, R20 = 32,035 mm "
       "(R20/R = 1,21). De uma figura para a outra, o giro absoluto medido do came é de 61,3°, e a cinemática do cabo "
       "560 com A e D desenhados prevê 76,8°: os dois desenhos discordam em 15,5°.",
       notas=["Q: figuras da patente qualificadas", "N: discordância entre os desenhos mantida"])
    ed("p285", "4.1", "reescrever", "A Tabela 8 reúne as propriedades de massa",
       "A Tabela 8 traz as propriedades de massa do conjunto que gira em torno do pivô 584.",
       notas=["F: a origem dos dados está na fonte da Tabela 8"])
    ed("p289", "4.1", "reescrever", "A consistência foi conferida pelo teorema de Steiner: para o conjunto",
       "Pelo teorema de Steiner, I⟨sub⟩cm⟨/sub⟩ + M d⟨sup⟩2⟨/sup⟩ = 0,140841 + 0,309480 = 0,450320 "
       "kg·m⟨sup⟩2⟨/sup⟩ no conjunto, e M g d = 10,55 N·m no membro e 11,45 N·m no conjunto. No CAD, a capa é de náilon "
       "6/6 e a mola, de aço, e o centro de massa do apoio de braço desloca o do conjunto em 0,77° em relação ao eixo "
       "maior.", notas=["U: fundido com p290", "F: massas e posição do centro de massa do apoio na Tabela 8"])
    ed("p290", "4.1", "excluir", "No CAD, o apoio de braço tem 0,796 kg", notas=["U: conteúdo em p289 e na Tabela 8"])

    # ------------------------------------------------------------------ 4.2
    ed("p292", "4.2", "reescrever", "No exoesqueleto 1, os 29 pontos extraídos da curva",
       "No exoesqueleto 1, os 29 pontos extraídos cobrem θ* de 42,909° a 193,017°, isto é, elevação de 180,1° a "
       "30,0°, com espaçamento irregular, de 2,87° a 8,03° em θ*; o maior valor, 147,310 u.p., ocorre em θ* = 123,196° "
       "(elevação de 99,8°), e a média é 81,840 u.p. No artigo de Okabe, Brittes e Brito (2026), a curva baseada nessa "
       "patente tem máximo perto de 70° de elevação; os documentos disponíveis não permitem dizer se a diferença vem da "
       "figura usada ou da leitura do eixo.",
       notas=["U: recebe a comparação com o artigo que estava na antiga seção 2.4"])
    ed("p293", "4.2", "reescrever", "No exoesqueleto 2, foram extraídos da Figura 16",
       "No exoesqueleto 2, foram extraídos da Figura 16 da patente 48 pontos da curva tracejada, 47 da pontilhada e 51 "
       "da contínua (Figura 8b). As três começam com razão ligeiramente negativa, efeito da leitura, e cruzam zero em "
       "14,24° (tracejada), 14,36° (pontilhada) e 14,23° (contínua). A pontilhada tem máximo interior de 1,0777 divisão "
       "entre 81,87° e 96,99° e termina em 0,0134 divisão em 170,82°; a contínua cresce até 4,6319 divisões em "
       "170,28°, e a tracejada, depois de um patamar de 1,37 a 1,40 divisão entre cerca de 100° e 150°, sobe até "
       "2,4432 divisões em 169,80°.", notas=["C: valores da razão negativa inicial retirados; o efeito fica registrado"])
    ed("p294", "4.2", "reescrever", "No exoesqueleto 3, a RM foi mantida em 101",
       "No exoesqueleto 3, a RM foi mantida em 101 dos 106 pontos extraídos de cada curva, onde fecha com AASM + AWM "
       "com diferença de no máximo 0,94 unidade. A AASM tem máximo de 75,55 em Θ = 1° e fica acima de 95% dele de −20° "
       "a 9°, o trecho de sustentação quase constante que a patente atribui à Z11; vale 16,25 em −75° e 20,78 em 30°. "
       "A AWM é um cosseno puro, −78,22 cos Θ.", notas=["U: a razão AASM/|AWM| na horizontal está na seção 4.8"])
    ed("p295", "4.2", "reescrever", "Nos marcadores da Figura 16 da patente (seção 3.9)",
       "Nos marcadores, 76 dos 80 com leitura têm o símbolo encontrado na imagem junto ao valor lido, com desvio RMS de "
       "0,36 unidade; a AWM é um cosseno de amplitude 78,11, contra 78,22 na curva grau a grau, e a RM é negativa em "
       "todos, de −1,48, em Θ = −14°, a −37,34, em Θ = 26°: a figura nunca mostra o peso do braço todo sustentado. Os 3 "
       "últimos marcadores ficam acima do limite de subida do modelo, Θ = 22,0°, e não entram nos ajustes.",
       notas=["C: ajuste de redação"])
    ed("p296", "4.2", "trocar", "Do came, a Figura 15B dá o perfil",
       trocas=[("Do came, a Figura 15B dá", "Do came, a Figura 15B da patente dá")],
       notas=["Q: figura da patente qualificada"])

    # ------------------------------------------------------------------ 4.3
    ed("p298", "4.3", "reescrever", "As verificações descritas na seção 3.11 acompanham",
       "As verificações da seção 3.11 acompanham o cálculo nos três modelos. No exoesqueleto 1, os resíduos (Tabela 9) "
       "são da ordem do erro de arredondamento da aritmética de ponto flutuante, exceto o do trabalho virtual, limitado "
       "pelo truncamento da diferença finita.", notas=["U: fundido com p299"])
    ed("p299", "4.3", "excluir", "No exoesqueleto 1, os resíduos estão na Tabela 9", notas=["U: conteúdo em p298"])
    ed("p302", "4.3", "reescrever", "A verificação do trabalho virtual decidiu a formulação",
       "A verificação do trabalho virtual decidiu a formulação do caminho do cabo: o resíduo da Equação (36) é de "
       "1,7129 mm/rad com a extensão acompanhando só o vão livre s, de 3,4258 mm/rad com s + Rψ e de 4,7 × "
       "10⟨sup⟩−8⟨/sup⟩ mm/rad só com ℓ = s − Rψ, Equação (35). Um resíduo da ordem de 1 mm/rad significa torque sem a "
       "correspondente variação da energia da mola, o que viola a conservação de energia num mecanismo sem atrito.",
       notas=["M: os três resíduos mantidos"])
    ed("p304", "4.3", "reescrever", "No exoesqueleto 3, as verificações da seção 3.11 resultaram",
       "No exoesqueleto 3, os resíduos (Tabela 10) são da ordem do erro de arredondamento, exceto os limitados pela "
       "diferença finita ou pela resolução da medida, como indica a nota da tabela. Nas peças do apoio de braço, as "
       "distâncias entre eixos diferem do desenho em até 1,36 mm e os ângulos em menos de 2°, e a hipótese de came "
       "espelhado é rejeitada pelas duas medidas do giro.",
       notas=["F: o eixo da mola sobre a mola 636 está na Tabela 10"])

    # ------------------------------------------------------------------ 4.4
    ed("p309", "4.4", "reescrever", "No exoesqueleto 1, a Tabela 11 reúne os parâmetros",
       "No exoesqueleto 1, os parâmetros não publicados estão na Tabela 11.", notas=["C: ajuste de redação"])
    ed("p313", "4.4", "reescrever", "Com h = 22,701 mm e θoff congelados",
       "Com h = 22,701 mm e θ⟨sub⟩off⟨/sub⟩ congelados, a varredura de X⟨sub⟩pose⟨/sub⟩, com K da Equação (58), "
       "reproduz o par identificado, X⟨sub⟩pose⟨/sub⟩ = 37,383 mm e K = 174,676, com RMSE de 1,8305 u.p. A origem de "
       "H⟨sub⟩CAL⟨/sub⟩, ao contrário, não pôde ser reproduzida: com X⟨sub⟩pose⟨/sub⟩ e K reidentificados para cada h, "
       "o RMSE tem mínimo interior de 1,682 u.p. em h ≈ 24,0 mm e fica abaixo de 2 vezes esse mínimo de h = 19,25 a "
       "31,00 mm, de modo que, com K e a extensão na pose livres, a curva não determina h. H⟨sub⟩CAL⟨/sub⟩ é mantido "
       "como parâmetro congelado de origem não reproduzida porque o par (K, X⟨sub⟩pose⟨/sub⟩) foi identificado nesse "
       "valor e porque o ponto morto correspondente, na elevação de 30,5°, fica a 0,5° do início da zona neutra "
       "indicado na patente.", notas=["N: resultado negativo e justificativa mantidos"])
    ed("p314", "4.4", "reescrever", "A formulação sem o arco alcança RMSE",
       "A formulação sem o arco alcança RMSE de 1,152 u.p. no mesmo h, contra 1,830 u.p. com o caminho completo: ajusta "
       "melhor a curva, mas viola a conservação de energia (seção 4.3) e não foi adotada, porque o menor RMSE não é "
       "critério de validade física.", notas=["N: critério mantido"])
    ed("p315", "4.4", "reescrever", "No exoesqueleto 2, a Tabela 12 resume",
       "No exoesqueleto 2, os parâmetros não publicados estão na Tabela 12.", notas=["C: ajuste de redação"])
    ed("p318", "4.4", "reescrever", "Identificado pelo espaçamento entre as curvas, pela Equação (61)",
       "Pelo espaçamento entre as curvas, Equação (61), s⟨sub⟩0⟨/sub⟩ vale 311,148 mm na curva pontilhada, 300,750 mm "
       "na tracejada e 291,956 mm na contínua, com RMSE de 0,194 mm nas 234 equações. A ordem é a das pré-tensões "
       "descritas na patente, porque menor s⟨sub⟩0⟨/sub⟩ significa maior extensão em qualquer ângulo, e os passos entre "
       "curvas, 10,40 e 8,79 mm, são da mesma ordem. Adotou-se o s⟨sub⟩0⟨/sub⟩ da tracejada, de pré-tensão "
       "intermediária, como referência; a seção 4.8 mostra o efeito de adotar o das outras duas.",
       notas=["M: valores mantidos"])
    ed("p325", "4.4", "reescrever", "No exoesqueleto 3, a Tabela 13 resume",
       "No exoesqueleto 3, os parâmetros não publicados estão na Tabela 13. Com o giro do came da Figura 14D da "
       "patente, o ajuste da Equação (64) nos 97 pontos de Θ = −75° a 21°, abaixo do limite de subida, dá k = 0,492 "
       "N/mm e x⟨sub⟩0⟨/sub⟩ = 323,6 mm, e a mola trabalha de 158 N em −75° a 114 N em 21°; com o peso do apoio de "
       "braço somado ao alvo, k = 0,610 N/mm e x⟨sub⟩0⟨/sub⟩ = 293,6 mm. A Tabela 14 resume esses ajustes, refeitos só "
       "nos marcadores, e, para comparação, o da escala do artigo de Okabe, Brittes e Brito (2026).",
       notas=["U: fundido com p326", "Q: figura da patente qualificada"])
    ed("p326", "4.4", "excluir", "Com o giro do came da Figura 14D, o ajuste da Equação (64)",
       notas=["U: conteúdo em p325"])
    ed("p332", "4.4", "reescrever", "Nos marcadores, a qualidade do ajuste é praticamente",
       "Nos marcadores, a qualidade do ajuste é praticamente a mesma, mas a divisão entre k e x⟨sub⟩0⟨/sub⟩ muda, com "
       "força na pose quase igual (Tabela 14). Com x⟨sub⟩0⟨/sub⟩ fixado e só k ajustado, o R⟨sup⟩2⟨/sup⟩ fica a menos "
       "de 0,01 do máximo de x⟨sub⟩0⟨/sub⟩ = 241 a 537 mm na curva e de 254 a 685 mm nos marcadores, faixas em que a "
       "força na pose só varia de 147 a 170 N e de 144 a 168 N. A curva fixa, assim, o nível da força da mola, mas não "
       "separa a rigidez do alongamento: k e x⟨sub⟩0⟨/sub⟩ são identificados como par, e adotou-se o de maior "
       "R⟨sup⟩2⟨/sup⟩ na curva grau a grau.", notas=["F: k, x0 e força na pose dos dois ajustes na Tabela 14"])

    # ------------------------------------------------------------------ 4.5
    ed("p334", "4.5", "reescrever", "No exoesqueleto 1, a Figura 16 sobrepõe o torque",
       "No exoesqueleto 1, o ajuste aos 29 pontos está na Figura 16 e na Tabela 15.",
       notas=["F: a figura e a tabela mostram a sobreposição e os indicadores"])
    ed("p335", "4.5", "reescrever", "A forma do perfil é reproduzida com fidelidade",
       "A forma do perfil é reproduzida, com duas ressalvas: os quatro parâmetros não publicados foram identificados "
       "contra os mesmos 29 pontos da avaliação, de modo que a aderência não é validação independente, e a incerteza "
       "da extração não é conhecida. Os resíduos, ordenados por θ*, formam três zonas extensas de sinal alternado, com "
       "25 dos 29 pontos: o modelo superestima o torque acima de 155° de elevação e entre 45° e 94° e o subestima entre "
       "100° e 150°, o que sugere diferença sistemática de forma, e não só dispersão de digitalização. No último ponto, "
       "além do ponto morto calculado (θ*⟨sub⟩pm⟨/sub⟩ = 192,5°), o modelo prevê −1,71 u.p., com sinal invertido, e a "
       "curva registra 0,44 u.p., diferença coerente com a ausência da protuberância no modelo.",
       notas=["N: ressalvas e resíduos sistemáticos mantidos"])
    ed("p342", "4.5", "reescrever", "No exoesqueleto 2, com os valores de s0 identificados",
       "No exoesqueleto 2, com os s⟨sub⟩0⟨/sub⟩ do espaçamento, o fator G lido na Figura 16 da patente e a forma "
       "m/(1000 τ⟨sub⟩g⟨/sub⟩) prevista pelo modelo diferem (Figura 15b): normalizada em 90°, a razão entre os dois "
       "vale 0,26 em 20°, 0,79 em 60°, 1,34 em 120° e 2,94 em 165°. Por isso, a razão calculada não reproduz a Figura "
       "16 da patente: com escala comum às três curvas, o coeficiente de determinação é −0,417 (pontilhada), −1,529 "
       "(tracejada) e −0,620 (contínua). Como o s implícito na figura concorda com o do CAD, com diferença de 0,84 mm "
       "RMS, a causa não é s nem, como causa principal, o braço de momento, que depende da derivada de s; ela aponta "
       "para o torque do peso usado pela patente ou para a definição da ordenada, que a patente não permite separar.",
       notas=["N: resultado negativo mantido"])
    ed("p343", "4.5", "reescrever", "O ajuste de forma, que deixa s0 e a escala livres",
       "O ajuste de forma, com s⟨sub⟩0⟨/sub⟩ e escala livres em cada curva, absorve essa diferença em s⟨sub⟩0⟨/sub⟩: "
       "294,34 mm na pontilhada, 213,40 mm na tracejada e 0,00 mm, limite inferior da busca, na contínua, valores "
       "afastados dos do espaçamento, com escalas por curva que contrariam o atuador único da patente; são, por isso, "
       "resultado secundário (Figura 17a). Com escala comum (Figura 17b), o ajuste ordena os comprimentos de referência "
       "como as pré-tensões, mas não reproduz a forma da curva pontilhada, de menor pré-tensão.",
       notas=["N: resultado secundário mantido"])
    ed("p348", "4.5", "reescrever", "No exoesqueleto 3, com o giro do came da Figura 14D, o ajuste tem",
       "No exoesqueleto 3, com o giro do came da Figura 14D da patente, uma mola linear acompanha a forma geral da curva "
       "AASM (Figura 18a; Tabelas 14 e 16), mas não o início da subida nem o patamar, porque a força que reproduziria a "
       "curva não é linear no alongamento (Figura 18b). O ajuste contra a mesma curva reproduz a forma sem constituir "
       "validação independente.", notas=["F: R², RMSE e erro máximo nas Tabelas 14 e 16", "Q: figura qualificada"])
    ed("p353", "4.5", "reescrever", "Nos 24 marcadores abaixo do limite de subida, que são",
       "Nos 24 marcadores abaixo do limite de subida, os dados que a patente efetivamente publica, o ajuste tem a mesma "
       "qualidade que na curva (Tabela 16); os dois superestimam a AASM em média, e o erro máximo ocorre perto do limite "
       "de subida.", notas=["F: indicadores dos dois ajustes na Tabela 16"])
    ed("p357", "4.5", "reescrever", "O resíduo nos marcadores, modelo menos patente",
       "Nos marcadores, o resíduo forma três trechos de sinal alternado (Figura 19b): o modelo fica acima da AASM de "
       "Θ = −74° a −38°, abaixo de −34° a 10° e acima de 14° a 18°; a mola linear sobe antes da AASM, não alcança o "
       "patamar, mais curto e mais tardio no modelo (Tabela 16), e cai mais devagar perto do limite.",
       notas=["C: ajuste de redação"])

    # ------------------------------------------------------------------ 4.6
    ed("p364", "4.6", "reescrever", "No exoesqueleto 1, a Tabela 17 caracteriza",
       "No exoesqueleto 1, a Tabela 17 caracteriza o mecanismo na faixa de operação, de 30° a 180,1° de elevação. A "
       "extensão da mola permanece positiva, e o cabo, tracionado, em todos os pontos avaliados; a razão de 1,01 entre "
       "a extensão máxima e o comprimento livre significa que a mola precisaria ser estendida a cerca do dobro de seu "
       "comprimento livre. O braço de momento cresce de 12,5 mm em θ* = 42,917° até o teto |OA| = 22,9 mm em θ* = "
       "97,9° e depois decresce, anulando-se no ponto morto, em θ* = 192,5° (elevação de 30,5°).",
       notas=["U: fundido com p365", "F: extensões e comprimento livre na Tabela 17"])
    ed("p365", "4.6", "excluir", "Na faixa de operação, a extensão da mola vai de 12,0", notas=["U: conteúdo em p364"])
    ed("p369", "4.6", "reescrever", "A força máxima K δmáx vale 9.516,5",
       "Se a ordenada da patente estivesse em N·m, K estaria em N/mm, a tração máxima no cabo, K δ⟨sub⟩máx⟨/sub⟩ "
       "(Tabela 17), chegaria a 9,5 kN, e o pico do torque do cabo, 147,07 N·m, seria 13,2 vezes o pico gravitacional "
       "do conjunto, que o maior braço disponível equilibraria com cerca de 487 N. Como essa leitura dá valores "
       "implausíveis para um dispositivo vestível, a curva publicada é tratada como qualitativa quanto à magnitude: o "
       "modelo reproduz a forma do torque, mas não sua escala física.",
       notas=["N: argumento de plausibilidade mantido"])
    ed("p370", "4.6", "reescrever", "No exoesqueleto 2, na faixa de 0° a 180° de anteversão",
       "No exoesqueleto 2, o regime II ocupa θ⟨sub⟩el⟨/sub⟩ de 0° a 24,549° (q* = 87,1°, com s = 375,9 mm no "
       "contato). O braço de momento é positivo em toda a faixa, sem ponto morto, de 6,142 mm na transição a 34,785 mm "
       "em θ⟨sub⟩el⟨/sub⟩ = 109,2°, igual a |OP|, porque no regime I a linha de ação passa por P (valores na Tabela "
       "21).", notas=["C: ajuste de redação"])
    ed("p371", "4.6", "reescrever", "Com s0 = 300,750 mm, a extensão do elástico vai",
       "Com s⟨sub⟩0⟨/sub⟩ = 300,750 mm, a extensão vai de 78,10 mm com o braço pendente a 7,20 mm em 180°, sem "
       "afrouxamento, e a deformação máxima equivale a 26,0% do comprimento de referência; com K = K⟨sub⟩40⟨/sub⟩, a "
       "força vai de 199,15 N a 18,35 N.", notas=["C: ajuste de redação"])
    ed("p372", "4.6", "reescrever", "No exoesqueleto 3, a Figura 20a mostra o vão S",
       "No exoesqueleto 3, o vão S diminui à medida que o braço sobe e se anula em Θ = 22,01° (seção 3.6), e o braço "
       "de momento m⟨sub⟩a⟨/sub⟩ cresce e fica positivo em toda a faixa (Figura 20a; Tabela 18).",
       notas=["F: valores na Tabela 18 e na Figura 20a"])
    ed("p375", "4.6", "reescrever", "Com o giro do came da Figura 14D, o cabo da mola sai",
       "Com o giro do came da Figura 14D da patente, o cabo da mola sai na Z12 na pose, no canto entre Z12 e Z11 de "
       "Θ = −85,9° a −47,0°, na Z11 de −47,0° a −18,6° e na Z10 de −2,4° a 18,0° (Figura 20b). O raio efetivo coincide "
       "com ρ na Z10 e se afasta dele no canto antes da Z11: em Θ = −75°, r = 13,57 mm e ρ = 17,60 mm.",
       notas=["Q: figura qualificada", "F: os valores extremos de r estão na Tabela 18"])
    ed("p376", "4.6", "reescrever", "A transmissão τ/Fs = (r/R) C1 sin(γ − θ)",
       "A transmissão τ/F⟨sub⟩s⟨/sub⟩ = (r/R) C⟨sub⟩1⟨/sub⟩ sin(γ − θ), em N·mm por N, cresce até 77,79 mm em "
       "Θ = 9,6° e cai perto do limite de subida (Figura 20c); de Θ = −75° à horizontal, é multiplicada por 4,4, com r "
       "de 13,57 para 32,08 mm no came e o braço do cabo de ancoragem de 33,94 para 63,26 mm (Tabela 18). Da pose até o "
       "limite de subida, a mola encurta 93,1 mm.", notas=["C: ajuste de redação"])
    ed("p377", "4.6", "reescrever", "Com a mola adotada, a força cai de 159 N",
       "Com a mola adotada, a força cai de 159 N na pose a 113 N no limite de subida, com alongamento mínimo de 230,6 "
       "mm, enquanto a tração no cabo 560, F⟨sub⟩a⟨/sub⟩ = F⟨sub⟩s⟨/sub⟩ r/R, cresce de 63 N na pose a 159 N em "
       "Θ = −7,3° e cai a 137 N no limite: é o crescimento da transmissão, e não o da força, que faz o torque subir. Da "
       "pose ao limite, a mola libera 12,68 J, igual ao trabalho do torque calculado, como pede o princípio dos "
       "trabalhos virtuais, e devolve 80% dos 15,87 J que o peso exige para erguer o conjunto.",
       notas=["M: balanço de energia mantido"])

    # ------------------------------------------------------------------ 4.7
    ed("p382", "4.7", "reescrever", "No exoesqueleto 1, a família de curvas para sete valores",
       "No exoesqueleto 1, a família de curvas para sete valores de h (Figura 21) não se abre de modo uniforme: o "
       "espalhamento, máximo menos mínimo em cada θ*, tem nós em θ* = 68,03° (9,35 u.p.) e 185,71° (0,18 u.p.) e máximo "
       "de 106,79 u.p. em θ* = 130,38°. Os pontos próximos dos nós quase não informam sobre h, cuja discriminação se "
       "concentra de θ* = 100° a 160°, isto é, de 63° a 123° de elevação.", notas=["C: ajuste de redação"])
    ed("p387", "4.7", "reescrever", "Com K e Xpose congelados, a curva extraída determina h",
       "Com K e X⟨sub⟩pose⟨/sub⟩ congelados, a curva determina h dentro de 0,145 mm a 1% do RMSE mínimo, o que não é "
       "identificação independente: K e X⟨sub⟩pose⟨/sub⟩ foram identificados no próprio H⟨sub⟩CAL⟨/sub⟩, e a "
       "proximidade do mínimo é esperada por construção. O trio (K, X⟨sub⟩pose⟨/sub⟩, H⟨sub⟩CAL⟨/sub⟩) é internamente "
       "consistente, e o ajuste é muito sensível a h, mas isso não substitui a medição da ancoragem no dispositivo "
       "real.", notas=["N: ressalva mantida"])
    ed("p391", "4.7", "reescrever", "Os critérios de validade física não usam os pontos extraídos",
       "Os critérios de validade física não usam os pontos extraídos, embora o de tração dependa da extensão na pose, "
       "identificada contra eles. Fechamento e trabalho virtual foram atendidos em todos os 10.402 valores de h, este "
       "com resíduo máximo de 7,4 × 10⟨sup⟩−8⟨/sup⟩ mm/rad. O critério decisivo é a tração: com X⟨sub⟩pose⟨/sub⟩ "
       "congelada, aumentar h aumenta o curso do cabo e rebaixa a extensão mínima, sempre em θ* = 42,917°, onde a "
       "demanda gravitacional é de só 1,2% do pico, e a extensão mínima se anula na fronteira de tração, h = 32,886 mm. "
       "Os valores viáveis formam o intervalo contíguo de 8,000 mm, borda inferior da grade, a 32,885 mm, com 4.979 "
       "valores, e a cota do CAD, H⟨sub⟩CAD⟨/sub⟩ = 34,785 mm, fica fora dele: o cabo afrouxaria no início da faixa, "
       "com extensão mínima de −2,257 mm, e o RMSE seria de 43,48 u.p. (R⟨sup⟩2⟨/sup⟩ = 0,093).",
       notas=["N: resultado negativo (cota do CAD inviável) mantido"])
    ed("p393", "4.7", "reescrever", "No exoesqueleto 2, dos três critérios de validade física",
       "No exoesqueleto 2, o fechamento dos dois regimes (s > 0 e s − x > 0) e o trabalho virtual foram atendidos em "
       "todos os valores de e⟨sub⟩c⟨/sub⟩, com resíduo máximo de 7,5 × 10⟨sup⟩−8⟨/sup⟩ mm/rad, mas a extensão não "
       "negativa do elástico só em 446 dos 602, com e⟨sub⟩c⟨/sub⟩ ≤ 42,20 mm: acima disso, com o s⟨sub⟩0⟨/sub⟩ "
       "adotado, o elástico afrouxa perto de 180°, como na curva de e⟨sub⟩c⟨/sub⟩ = 45 mm, frouxa de 170,43° a 180°. A "
       "transição de regime vai de θ⟨sub⟩el⟨/sub⟩ = 30,56° (e⟨sub⟩c⟨/sub⟩ = 20 mm) a 21,74° (e⟨sub⟩c⟨/sub⟩ = 50 mm), "
       "e a Tabela 19 e a Figura 23 mostram a família de curvas para cinco valores de e⟨sub⟩c⟨/sub⟩.",
       notas=["C: ajuste de redação"])
    ed("p397", "4.7", "reescrever", "Nos ângulos abaixo de cerca de 144°",
       "Abaixo de cerca de 144°, onde as curvas dos valores extremos de e⟨sub⟩c⟨/sub⟩ se cruzam, o torque aumenta com "
       "e⟨sub⟩c⟨/sub⟩, e, acima, diminui; o pico se desloca para ângulos menores com e⟨sub⟩c⟨/sub⟩ crescente (Tabela "
       "19), e o espalhamento entre as curvas de τ/K tem nós em 22,4° e 144,0° e máximo em 73,5°.",
       notas=["F: posições do pico (82,4° a 77,0°) na Tabela 19"])
    ed("p398", "4.7", "reescrever", "A Figura 17 da patente não foi digitalizada",
       "A comparação com a Figura 17 da patente, não digitalizada, é visual: nela, as três curvas partem de perto de "
       "14°, e a de maior excentricidade atinge o máximo perto de 100° e cruza as outras entre cerca de 155° e 160°. No "
       "modelo, as curvas de τ/τ⟨sub⟩g⟨/sub⟩ têm máximo entre 62,4° e 69,3°, mais cedo quanto maior e⟨sub⟩c⟨/sub⟩, e "
       "se cruzam perto de 144°: a sequência de máximo, vale e subida perto de 180° é reproduzida, com o máximo e o "
       "cruzamento mais cedo que na patente.", notas=["N: divergência com a patente mantida"])
    ed("p402", "4.7", "reescrever", "No exoesqueleto 3, o cabo da mola sai do canal em toda",
       "No exoesqueleto 3, o cabo da mola sai do canal em toda a faixa do ajuste para giros do came entre −86° e +40° "
       "(Figura 24a); abaixo de −86°, chegaria à ponta de baixo do rebaixo. Nessa faixa, o melhor ajuste com k e "
       "x⟨sub⟩0⟨/sub⟩ positivos ocorre com o came girado de −49°: R² = 0,953, RMSE de 0,63 N·m, k = 2,053 N/mm e "
       "x⟨sub⟩0⟨/sub⟩ = 121,2 mm (Figura 24b). Com esse giro, a Z11 do modelo vai de −22,7° a 2,4° e a saída na Z12, de "
       "−53,2° a −51,2°, dentro das marcas da patente, que não entram no ajuste; essa concordância sugere que a curva da "
       "patente corresponde a uma montagem diferente da desenhada nas Figuras 14C e 14D da patente, com o came girado "
       "em relação à primária ou com a âncora em outra posição.", notas=["N: interpretação como sugestão mantida"])
    ed("p407", "4.7", "reescrever", "Com a mesma mola e o mesmo cabo, a troca de furo",
       "Com a mesma mola e o mesmo cabo, a troca de furo desloca o máximo do torque de Θ = −24,4° a 17,4° (Tabela 20), "
       "e a força da mola fica entre 98,3 e 165,5 N (Figura 25a): os giros horários atrasam a subida do torque e o "
       "concentram perto do limite de subida, e os anti-horários a antecipam e reduzem o torque com o braço erguido. "
       "Nenhuma montagem reproduz a curva da patente com essa mola melhor que a desenhada, para a qual a mola foi "
       "ajustada (Tabela 20).", notas=["F: máximos e R² de cada montagem na Tabela 20"])
    ed("p408", "4.7", "reescrever", "Com outra mola ajustada a cada montagem (Figura 25b)",
       "Com outra mola ajustada a cada montagem (Figura 25b), as montagens horárias dão R² de 0,887 a 0,953, todas com "
       "k e x⟨sub⟩0⟨/sub⟩ positivos; entre as anti-horárias, a de +1 furo chega a R² = 0,916 com k = 0,008 N/mm e "
       "x⟨sub⟩0⟨/sub⟩ de 15,2 m, isto é, com força quase constante, e as de +2 a +4 furos só melhoram o ajuste com "
       "rigidez negativa, sem mola física. A curva da patente é, assim, compatível com o came girado de dois furos no "
       "sentido horário, a −50,62°, a 1,6° do melhor giro contínuo, e com uma mola de cerca de 2,1 N/mm na escala "
       "adotada; a patente não diz em que furo o came estava quando a Figura 16 da US 9.737.374 B2 foi gerada.",
       notas=["F: R² de cada montagem horária na Tabela 20"])

    # ------------------------------------------------------------------ 4.8
    ed("p419", "4.8", "reescrever", "No exoesqueleto 1, o torque gravitacional do conjunto, calculado",
       "No exoesqueleto 1, o torque gravitacional do conjunto, Equação (49), tem máximo de 11,16 N·m na elevação de "
       "89,4°, e, como as magnitudes não são comparáveis, confronta-se só a forma dos perfis normalizados pelos picos "
       "(Figura 26), que não informa a fração do torque gravitacional compensada.", notas=["C: ajuste de redação"])
    ed("p420", "4.8", "reescrever", "O pico do torque do cabo ocorre na elevação de 97,5°",
       "O pico do torque do cabo, na elevação de 97,5°, fica 8,0° acima do gravitacional: a assistência máxima ocorre "
       "acima da posição de maior demanda. As curvas normalizadas cruzam-se em 93,96° e, entre 105° e 150°, diferem em "
       "no máximo 0,027; abaixo de 94°, a diferença é negativa e cresce em módulo até −0,520 em 30°, e, no ponto morto, "
       "o torque gravitacional ainda vale 5,76 N·m, 51,6% do pico, enquanto o do cabo se anula, característica da "
       "arquitetura, e não deficiência do ajuste (seção 2.3).", notas=["M: valores mantidos"])
    ed("p425", "4.8", "reescrever", "O confronto ilustra a limitação apontada por Nasr",
       "É a limitação apontada por Nasr, Ferguson e McPhee (2022): com torque determinado para cada ângulo, o ajuste "
       "favorável numa faixa implica desvio em outra, e aqui o compromisso privilegia a faixa acima da horizontal, onde "
       "se concentra o risco documentado por van der Molen et al. (2017) e Seidler et al. (2020), à custa de "
       "subcompensação na faixa inferior.", notas=["C: ajuste de redação; as três citações ficam"])
    ed("p426", "4.8", "reescrever", "No exoesqueleto 2, a forma do torque do elástico pode ser comparada",
       "No exoesqueleto 2, a forma normalizada pelo pico independe de K (Figura 27): com o s⟨sub⟩0⟨/sub⟩ adotado, o "
       "pico do elástico ocorre em θ⟨sub⟩el⟨/sub⟩ = 79,1°, contra 89,8° do peso, dentro da faixa de 70° a 120° em que "
       "a patente prefere a força máxima, e a forma do elástico fica ligeiramente acima da do peso entre 48,40° e "
       "83,74°, com no máximo +0,039, e abaixo entre 83,74° e 177,02°, com até −0,272 em 139,2°.",
       notas=["M: valores mantidos"])
    ed("p431", "4.8", "reescrever", "Em N·m, a comparação só é possível sob a hipótese",
       "Em N·m, a comparação só existe sob a hipótese K = K⟨sub⟩40⟨/sub⟩, e a Figura 28 e a Tabela 21 descrevem um "
       "cenário de projeto, e não o dispositivo comercial: o torque do elástico atinge 4,38 N·m em θ⟨sub⟩el⟨/sub⟩ = "
       "79,1°, 10,7° abaixo do pico de τ⟨sub⟩g⟨/sub⟩, e, abaixo da transição, continua positivo, porque o elemento 78 "
       "está a 7,754 mm do eixo, enquanto a Figura 16 da patente mostra razão nula abaixo de cerca de 14°.",
       notas=["N: natureza de cenário mantida"])
    ed("p432", "4.8", "reescrever", "Com o s0 das outras duas curvas, K40 vai a",
       "Com o s⟨sub⟩0⟨/sub⟩ das outras duas curvas, K⟨sub⟩40⟨/sub⟩ vai a 3,21 e 2,17 N/mm, e o pico de τ, a 4,52 N·m "
       "em 75,5° e 4,32 N·m em 81,7°: a distribuição angular da assistência depende da curva de referência. No modelo, "
       "a subcompensação recai sobre a faixa acima da horizontal, outra forma da limitação apontada por Nasr, Ferguson "
       "e McPhee (2022); como essa forma depende da geometria do CAD, que não reproduz a Figura 16 da patente, a "
       "leitura vale para o modelo.", notas=["N: ressalva mantida"])
    ed("p441", "4.8", "reescrever", "Na escala adotada, a AWM é o torque do peso do membro",
       "Na escala adotada, a AWM é o torque do peso do membro de referência, e a curva da patente se compara com ele "
       "nos próprios marcadores: AASM/|AWM| vai de 0,31, em Θ = 30°, a 0,98, em Θ = −14°, passa de 90% em 11 "
       "marcadores, de −30° a 10°, trecho de sustentação quase constante da Z11, e vale 96% na horizontal. A RM, o que "
       "o usuário ainda sustenta, vai de 0,20 N·m, em Θ = −14°, a 5,04 N·m, em Θ = 26°, e cresce nas duas pontas da "
       "faixa (Figura 29a).", notas=["C: ajuste de redação"])
    ed("p442", "4.8", "reescrever", "Com o apoio de braço, o peso a sustentar cresce",
       "Com o apoio de braço, a AASM cobre de 51%, em Θ = −58°, a 90%, em Θ = −14°, do torque do peso do conjunto nos "
       "24 marcadores abaixo do limite de subida, com média de 74% e 89% na horizontal, e deixa ao usuário de 1,00 N·m, "
       "em Θ = −74°, a 3,59 N·m, em Θ = 18°; de Θ = −75° ao limite de subida, realiza 11,9 J, 77% dos 15,4 J que o peso "
       "do conjunto exige. O modelo com a mola adotada cobre de 71%, em Θ = −42°, a 87%, em Θ = −6°, com média de 78%, "
       "e realiza 12,2 J, 79% do trabalho do peso: sustenta menos que a patente perto da horizontal e mais nas pontas.",
       notas=["M: valores mantidos"])
    ed("p443", "4.8", "reescrever", "Normalizadas pelos picos (Figura 29b), as formas",
       "Normalizadas pelos picos (Figura 29b), as formas da AASM e de τ⟨sub⟩g⟨/sub⟩ quase coincidem de Θ = −22,2° a "
       "3,3°, com diferença de no máximo 0,013: o pico da AASM, em Θ = 1° (91° de elevação), fica 1,6° acima do de "
       "τ⟨sub⟩g⟨/sub⟩, em Θ = −0,6° (89,4°), e o do modelo, em Θ = −4,6°, 4,0° abaixo. Fora desse trecho, a AASM cresce "
       "mais devagar abaixo de −22,2°, com diferença de até −0,255 em Θ = −50°, e cai mais cedo acima de 3,3°, até "
       "−0,315 em Θ = 21°, perto do limite de subida.", notas=["M: valores mantidos"])
    ed("p448", "4.8", "reescrever", "Nas duas poses que a patente desenha",
       "Nas poses desenhadas na patente (seção 4.1), a comparação muda de natureza. Na pose da Figura 14C da patente "
       "(Θ = 10,25°), dentro da faixa da curva, o peso do conjunto vale 11,25 N·m (10,38 N·m do membro e 0,86 N·m do "
       "apoio), e a AASM, com 9,49 N·m, e o modelo, com 9,40 N·m, sustentam 84% dele. Na pose da Figura 14D da patente, "
       "Θ = −87,93°, com o braço quase pendente, a curva da patente não chega, porque começa em Θ = −75°; extrapolado "
       "com a mesma mola, o modelo dá ali 1,67 N·m, 3,0 vezes os 0,57 N·m do peso. Modelo e peso se igualam em "
       "Θ = −78,6°: abaixo desse ângulo, a mola supera o peso, e o braço solto, no modelo sem atrito, sobe até ele, "
       "posição de repouso do conjunto (Figura 30).", notas=["Q: figuras da patente qualificadas", "M: valores mantidos"])
    ed("p449", "4.8", "reescrever", "A fração sustentada depende da montagem",
       "A fração sustentada depende da montagem e do alvo do ajuste: com o came dois furos no sentido horário e a mola "
       "ajustada a essa montagem, o modelo cobre de 60%, em Θ = −50°, a 102%, em Θ = −74°, do peso do conjunto nos "
       "marcadores, com média de 79%, iguala o peso em Θ = −73,5°, já dentro da faixa da curva, e dá 2,62 N·m na pose "
       "da Figura 14D da patente, 4,6 vezes o peso; com o peso do apoio somado ao alvo, cobre de 79% a 97%, com média "
       "de 87%, e iguala o peso em Θ = −75,3°. Em todas as configurações ajustadas à curva, a assistência fica abaixo "
       "do peso em quase toda a faixa e só o supera perto da posição pendente, abaixo de Θ = −78,6° a −73,5°, conforme "
       "a configuração.", notas=["Q: figura qualificada", "M: valores mantidos"])
    ed("p454", "4.8", "reescrever", "O artigo de Okabe, Brittes e Brito (2026) adotou outra escala",
       "Na escala do artigo de Okabe, Brittes e Brito (2026), com o máximo da AASM em 30 N·m, 2,94 vezes a adotada "
       "aqui, a AWM valeria 2,9 vezes o torque do peso do membro de referência e 2,6 vezes o do membro do próprio "
       "artigo, de 11,97 N·m, e a AASM, de 1,51 a 2,64 vezes o torque do peso do conjunto nos marcadores: a assistência "
       "excederia o peso em toda a faixa. O ajuste nessa escala tem o mesmo x⟨sub⟩0⟨/sub⟩ e o mesmo R² (Tabela 14).",
       notas=["F: k do ajuste nessa escala na Tabela 14"])
    ed("p456", "4.8", "reescrever", "A Figura 31 e a Tabela 22 reúnem os três confrontos",
       "A Figura 31 e a Tabela 22 reúnem os três confrontos; entre os mecanismos, comparam-se ângulos dos picos e forma "
       "normalizada, e não magnitudes, pelas razões dadas no início desta seção.",
       notas=["C: repetição das bases de magnitude (dadas em p418) retirada"])

    # ------------------------------------------------------------------ 4.9
    ed("p465", "4.9", "reescrever", "No exoesqueleto 1, o modelo não inclui a protuberância",
       "No exoesqueleto 1, o modelo não inclui a protuberância que, no dispositivo real, impede a inversão do torque "
       "além do ponto morto, em 30,5° de elevação, a 0,5° do início da zona neutra indicado na patente, ressalva que "
       "atinge só esse trecho final e o último ponto extraído. Sem unidade na ordenada da patente, o torque não pode ser "
       "convertido para N·m; a origem de θ⟨sub⟩off⟨/sub⟩ e de H⟨sub⟩CAL⟨/sub⟩ não foi reconstituída; os quatro "
       "parâmetros foram identificados e avaliados contra os mesmos 29 pontos, de incerteza de extração não "
       "documentada; e a cota do CAD, H⟨sub⟩CAD⟨/sub⟩, viola o critério de tração.",
       notas=["N: todas as limitações mantidas"])
    ed("p466", "4.9", "trocar", "No exoesqueleto 2, o modelo não reproduz a forma da Figura 16",
       trocas=[("(suitX, [2026])", "(suitX, [202-])")],
       notas=["Q: data da citação corrigida para a da referência, [202-]"])
    ed("p467", "4.9", "trocar", "No exoesqueleto 3, a curva fixa o nível da força da mola",
       trocas=[("as Figuras 14C e 14D discordam", "as Figuras 14C e 14D da patente discordam"),
               ("na pose da Figura 14D e", "na pose da Figura 14D da patente e")],
       notas=["Q: figuras da patente qualificadas"])

    # ------------------------------------------------------------------ legendas, notas e células (figuras de patente)
    ed("t329", "4.4", "trocar", "Tabela 14 – Mola linear ajustada",
       trocas=[("com o came como na Figura 14D", "com o came como na Figura 14D da patente")], wt=True,
       notas=["Q: figura da patente qualificada"])
    ed("l350", "4.5", "trocar", "Figura 18 – Curva AASM contra o modelo",
       trocas=[("o giro do came da Figura 14D (a)", "o giro do came da Figura 14D da patente (a)")], wt=True,
       notas=["Q: figura da patente qualificada"])
    ed("l450", "4.8", "trocar", "Figura 30 – Fração do peso do conjunto",
       trocas=[("da pose da Figura 14D ao limite", "da pose da Figura 14D da patente ao limite")], wt=True,
       notas=["Q: figura da patente qualificada"])
    ed("n356", "4.5", "trocar", "Nota: AASM na escala da AWM; resíduo = modelo − patente",
       trocas=[("came como na Figura 14D.", "came como na Figura 14D da patente.")], wt=True,
       notas=["Q: figura da patente qualificada"])
    ed("n411", "4.7", "trocar", "Nota: giro positivo no sentido anti-horário",
       trocas=[("na vista das Figuras 14C e 14D;", "na vista das Figuras 14C e 14D da patente;")], wt=True,
       notas=["Q: figura da patente qualificada"])
    ed("n453", "4.8", "trocar", "Nota: modelos com o came e a mola de cada configuração",
       trocas=[("poses das Figuras 14D e 14C;", "poses das Figuras 14D e 14C da patente;")], wt=True,
       notas=["Q: figura da patente qualificada"])
    for id_, sec, pref, velho in [
            ("c058a", "4.1", "Documental, Figuras 14C e 14D", "Documental, Figuras 14C e 14D"),
            ("c061a", "4.3", "Ponto A do CAD contra o 562 desenhado", "Figuras 14C e 14D"),
            ("c061b", "4.3", "Distância entre os pinos 572 e 632", "CAD contra Figura 14D"),
            ("c061c", "4.3", "Giro do came em relação à reta de 572 a 632", "CAD contra Figura 14D"),
            ("c061d", "4.3", "Eixo da mola do CAD sobre a mola 636", "mola 636 da Figura 14D"),
            ("c064a", "4.4", "Medido nas Figuras 14C e 14D", "Medido nas Figuras 14C e 14D"),
            ("c064b", "4.4", "Como na Figura 14D", "Como na Figura 14D"),
            ("c064c", "4.4", "Derivada da Figura 14D e de C2", "Derivada da Figura 14D")]:
        ed(id_, sec, "trocar", pref, trocas=[(velho, velho + " da patente")], wt=True,
           notas=["Q: figura da patente qualificada (célula de tabela)"])

    # ------------------------------------------------------------------ capítulo 5
    ed("p472", "5", "reescrever", "Este trabalho reconstruiu, a partir das patentes",
       "Este trabalho reconstruiu em CAD, a partir dos desenhos das patentes, três mecanismos passivos de apoio ao "
       "braço, compôs as propriedades de massa do conjunto que gira com o braço com os parâmetros de de Leva (1996) e "
       "formulou, para cada mecanismo, a cinemática de circuito fechado em forma fechada e o torque estático em função "
       "do ângulo, confrontado com o torque gravitacional e com a curva publicada na patente. Os parâmetros que as "
       "patentes não publicam foram identificados sob restrições declaradas, e, nos três modelos, as relações de "
       "circuito e o princípio dos trabalhos virtuais fecham dentro da precisão numérica ou da resolução das medidas.",
       notas=["U: síntese do método, na ordem dos objetivos a) a d)",
              "o papel do trabalho virtual no exoesqueleto 1 passou para p473"])
    ed("p473", "5", "reescrever", "No exoesqueleto 1, com os parâmetros congelados",
       "No exoesqueleto 1, o princípio dos trabalhos virtuais fixou a extensão da mola no caminho completo do cabo, "
       "ℓ = s − Rψ, rejeitando a formulação sem o arco, que ajusta melhor a curva, e separou o braço de momento, de no "
       "máximo 22,9 mm, da distância de cerca de 283 mm até o ponto de tangência, cuja confusão superestimaria o torque "
       "mais de 12 vezes. O modelo reproduz a forma da curva publicada, com R⟨sup⟩2⟨/sup⟩ = 0,998 nos mesmos 29 "
       "pontos usados para fixar os parâmetros, dois deles de origem não reproduzida, mas não sua escala física; o cabo "
       "só fica tracionado com h ≤ 32,886 mm, o que exclui a cota do CAD, e, com K e a extensão na pose livres, a curva "
       "não determina h. O pico do torque do cabo, a 97,5° de elevação, fica 8,0° acima do gravitacional, de 11,16 N·m "
       "a 89,4°, e o ponto morto, a 30,5°, libera o braço nas posturas de não trabalho, à custa de subcompensação abaixo "
       "de 94°.", notas=["U: recebe o resultado do trabalho virtual que estava em p472", "N: resultados negativos mantidos"])
    ed("p474", "5", "reescrever", "No exoesqueleto 2, o espaçamento entre as três curvas",
       "No exoesqueleto 2, o espaçamento entre as três curvas da Figura 16 da patente determina os comprimentos de "
       "referência do elástico, 311,15, 300,75 e 291,96 mm, sem depender da escala da ordenada nem da rigidez, resultado "
       "confirmado pelo fim da curva pontilhada, e o início das curvas, perto de 14°, fica a 0,9° do contato calculado "
       "com o elemento de encosto sobre o eixo, configuração preferida pela patente. A forma do torque prevista com a "
       "geometria do CAD, porém, não reproduz as curvas, provavelmente pelo torque do peso ou pela definição da "
       "ordenada usados na patente, e a rigidez não é identificável pela figura. Sob a hipótese de 40% do torque do peso "
       "em 90°, o torque atinge 4,38 N·m em 79,1°, dentro da faixa de 70° a 120° preferida pela patente, e fica abaixo "
       "do peso, em forma normalizada, acima de 83,74°; o elástico só fica tracionado em toda a faixa com "
       "e⟨sub⟩c⟨/sub⟩ ≤ 42,20 mm.", notas=["C: redação condensada", "N: resultados negativos mantidos"])
    ed("p475", "5", "reescrever", "No exoesqueleto 3, o came e o cabo de ancoragem moldam",
       "No exoesqueleto 3, o came e o cabo de ancoragem moldam juntos o torque: de Θ = −75° à horizontal, a transmissão "
       "entre a força da mola e o torque no ombro é multiplicada por 4,4, e o braço da mola é o raio efetivo do came, e "
       "não o cotado, que superestimaria o momento em até 49% na Z12. Na escala da AWM da própria patente, uma mola "
       "linear de k = 0,492 N/mm reproduz a curva AASM com R⟨sup⟩2⟨/sup⟩ = 0,901, e 0,906 nos marcadores, fixando o "
       "nível da força da mola, mas não k e x⟨sub⟩0⟨/sub⟩ separados; girado de −49°, ou montado dois furos no sentido "
       "horário, o came eleva o R⟨sup⟩2⟨/sup⟩ a 0,953 e põe as zonas Z11 e Z12 dentro das marcas da patente, que "
       "parece corresponder a outra montagem. Na horizontal, a AASM sustenta 96% do peso do membro e 89% do peso do "
       "conjunto, e, na faixa da curva, realiza 77% do trabalho do peso e deixa mais torque ao usuário nas pontas; a "
       "ancoragem desenhada limita a subida a Θ = 22,0°.",
       notas=["C: redação condensada", "a posição de repouso extrapolada (Θ = −78,6°) fica na seção 4.8"])
    ed("p476", "5", "reescrever", "Comparados os três (Figura 31 e Tabela 22)",
       "Comparados os três (Figura 31 e Tabela 22), o pico de assistência fica 8,0° acima do pico gravitacional no "
       "primeiro, 10,7° abaixo no segundo e quase coincide com ele no terceiro, 91° contra 89,4°; a faixa sem torque com "
       "o braço baixado vem de uma protuberância no primeiro e do elemento de encosto no segundo, e o terceiro não a tem "
       "no curso analisado. A comparação fica respondida quanto aos ângulos e à forma dos perfis, mas não quanto à "
       "magnitude: o primeiro fica na unidade da patente, o segundo chega a N·m só pela hipótese K = "
       "K⟨sub⟩40⟨/sub⟩, e o terceiro, pela escala da AWM da própria patente.", notas=["C: redação condensada"])
    ed("p477", "5", "reescrever", "Não dependem da escala do torque os ângulos",
       "Não dependem da escala do torque os ângulos dos picos, dos pontos mortos e das transições, a forma normalizada "
       "dos perfis, os comprimentos de referência do elástico e as verificações de fechamento e de trabalho virtual; "
       "dependem dela os valores em N·m, e todos dependem da geometria reconstruída de desenhos sem cotas. Os resultados "
       "referem-se a três dispositivos, ao indivíduo de referência e ao membro estendido sem ferramenta na mão, numa "
       "análise estática e plana; outros percentis, configurações de cotovelo ou carga na mão exigem refazer o "
       "procedimento com os parâmetros correspondentes.", notas=["N: limitações fundamentais mantidas"])
