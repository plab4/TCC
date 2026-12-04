# Comparação antes e depois: redução do texto descritivo

Segunda revisão editorial, sobre a versão visual pós-defesa. O objetivo foi tirar dos capítulos 2 e 3 o texto que narra o que as figuras já mostram (componentes, caminho dos cabos, circuitos vetoriais, ancoragens, polias, alavancas e came) e as repetições entre seções, sem cortar deduções, equações, hipóteses, critérios ou resultados.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `TCC_Modelagem_de_mecanismos_passivos_versao_enxuta.docx` | versão nova, limpa, 94 páginas na renderização do LibreOffice (a versão visual tem 96) |
| `TCC_Modelagem_de_mecanismos_passivos_versao_enxuta_com_marcas.docx` | a mesma revisão como marcas de revisão do Word sobre a versão visual, com autor “Claude”; aceitar todas as marcas reproduz a versão enxuta |
| `TCC_Modelagem_de_mecanismos_passivos_versao_visual.docx` | versão anterior, preservada sem alteração |
| `Previa_das_paginas_alteradas_versao_enxuta.pdf` | as 31 páginas da versão enxuta em que houve mudança de texto ou de figura (páginas 16 a 20, 23 a 26, 28 a 34, 36 a 38, 40, 42, 44, 45, 47, 48, 50 a 52, 60, 73 e 76), na renderização do LibreOffice, que deixa as equações em branco |
| `scripts_enxuta/` | scripts que aplicam as edições, geram as marcas e redesenham as Figuras 6 e 7, com o registro de cada edição (`log_enxuto.json`) |

## O que mudou

1. **62 parágrafos editados**: 33 reescritos, 16 com trechos substituídos, 12 removidos (conteúdo fundido em outro parágrafo ou transferido para figura, legenda ou tabela) e 1 com troca de estilo (o primeiro parágrafo da seção 4.7). Os capítulos 1 e 5, as seções 2.4, 2.5, 2.10, 3.6, 4.1, 4.3 a 4.6, 4.8 e 4.9, as tabelas e as equações não foram alterados.
2. **Figura 6** (componentes do exoesqueleto 3): a chave passou a seguir o caminho da força, da mola 636 ao ponto de ancoragem 562, com as fixações descritas (636 presa ao chassi, 573 do cabo 634 no came, 561 do cabo 560 na primária, 562 no suporte) e a primária identificada como solidária ao came. O numeral 561, citado na seção 3.8 sem definição, entrou na chave; o 505 (conjunto de apoio do braço) saiu, porque não participa do mecanismo modelado e continua na chave da Figura 1. A coluna da Figura 15B ficou mais estreita, sem mudar o tamanho do desenho, para a chave caber.
3. **Figura 7** (caminho da força): no painel (c), entraram o rótulo da polia primária (564), o rótulo do cabo 634 e uma seta de giro com a indicação “braço desce”, que mostra o sentido em que o par de polias gira (horário, δθ<sub>p</sub> = −m<sub>a</sub> δq/R); os rótulos do came, da mola e de F<sub>a</sub> foram afastados das linhas. No painel (b), a barra que sai de O passou a se chamar “elemento distanciador (8)”: na EP 3 504 033 B1, o Armstützelement 6 é formado pelo Abstandselement 8 e pela Armschale 10, e a figura anterior chamava o 8 de “elemento de apoio do braço”.
4. **Notas das Figuras 6, 7, 11 e 12**: receberam as informações de leitura do desenho que estavam no texto (sentido do movimento dos cabos, pose e cotas usadas para desenhar o vetor B, anteversões e pontos de alinhamento das sobreposições).
5. **Correções de redação feitas junto com os cortes**: a seção 2.9 dizia que a ordenada das curvas é “rotulada apenas como torque”; na US 9.737.374 B2 o rótulo é “Moment”, e na EP 3 504 033 B1 não há rótulo, como diz o quadro da Figura 8. A seção 2.8 passou a ligar os dois nomes do teorema (eixos paralelos e Steiner). Figuras de patente citadas nos trechos editados passaram a ser qualificadas (“Figura 42 da patente”, “Figura 14D da patente”).

## Medidas

A contagem é de palavras, com o texto de cada parágrafo como o Word o exibe. “Texto corrido” são os parágrafos de corpo (estilos Normal e Primeiro parágrafo, fora de tabelas); “legendas e notas” são as legendas e as linhas de fonte e nota das figuras e tabelas.

| Conjunto | Antes | Depois | Variação |
|---|---:|---:|---:|
| Parágrafos de texto corrido alterados, capítulos 2 e 3 (o texto descritivo redundante) | 3.832 | 2.892 | −24,5% |
| Parágrafos de texto corrido alterados, capítulo 4 (repetições dos métodos) | 460 | 342 | −25,7% |
| Texto corrido inteiro, capítulo 2 | 2.104 | 1.938 | −7,9% |
| Texto corrido inteiro, capítulo 3 | 8.356 | 7.582 | −9,3% |
| Texto corrido inteiro, capítulos 2 e 3 | 10.460 | 9.520 | −9,0% |
| Legendas e notas, capítulos 2 e 3 | 1.210 | 1.344 | +134 palavras |
| Texto corrido do documento (capítulos 1 a 5) | 18.982 | 17.924 | −5,6% |

A meta de 15% a 25% foi aplicada ao texto descritivo redundante, isto é, aos parágrafos que o continham: neles, a redução foi de 24,5%. Sobre o texto corrido inteiro dos capítulos 2 e 3, que inclui deduções, revisão de literatura e procedimentos que não foram cortados, a redução foi de 9,0%. As legendas e notas cresceram 134 palavras porque receberam parte das descrições.

Por seção (só as que mudaram):

| Seção | Texto corrido antes | depois | variação | Legendas e notas antes | depois |
|---|---:|---:|---:|---:|---:|
| 2.1 | 146 | 122 | −16,4% | 91 | 91 |
| 2.2 | 264 | 240 | −9,1% | 35 | 35 |
| 2.3 | 331 | 263 | −20,5% | 0 | 0 |
| 2.6 | 358 | 337 | −5,9% | 423 | 485 |
| 2.7 | 258 | 245 | −5,0% | 0 | 0 |
| 2.8 | 149 | 125 | −16,1% | 0 | 0 |
| 2.9 | 141 | 149 | +5,7% | 92 | 92 |
| Capítulo 3, abertura | 163 | 152 | −6,7% | 18 | 18 |
| 3.1 | 632 | 357 | −43,5% | 0 | 0 |
| 3.2 | 255 | 223 | −12,5% | 0 | 0 |
| 3.3 | 698 | 647 | −7,3% | 37 | 37 |
| 3.4 | 1344 | 1141 | −15,1% | 388 | 460 |
| 3.5 | 825 | 787 | −4,6% | 48 | 48 |
| 3.7 | 305 | 289 | −5,2% | 0 | 0 |
| 3.8 | 1024 | 1023 | −0,1% | 0 | 0 |
| 3.9 | 1660 | 1643 | −1,0% | 59 | 59 |
| 3.10 | 722 | 607 | −15,9% | 19 | 19 |
| 3.11 | 355 | 340 | −4,2% | 0 | 0 |
| 4.2 | 499 | 439 | −12,0% | 0 | 0 |
| 4.7 | 1336 | 1278 | −4,3% | 370 | 370 |

A seção 2.9 cresceu porque recebeu a descrição dos eixos das curvas publicadas, que saiu da seção 2.3. As seções 3.8 e 3.9 quase não mudaram: são deduções e procedimentos de identificação, sem descrição de desenho.

## Classes de mudança

- **R**: descrição redundante eliminada.
- **F**: descrição transferida para figura ou legenda.
- **T**: explicação técnica preservada e sintetizada.
- **M**: conteúdo matemático preservado.
- **N**: conteúdo que não pôde ser reduzido por ser necessário à reprodução do modelo.

## A “seção 3.3.4”: circuito vetorial do exoesqueleto 3

O documento não tem títulos de terceiro nível; o trecho correspondente é a parte do exoesqueleto 3 da seção 3.4 (edições E41 a E43). A separação ficou assim:

| O que é | Onde está agora |
|---|---|
| Caminho dos cabos 560 e 634 pelas polias 564, 570 e 630, fixações 561, 562 e 573, mola 636 presa ao chassi | chave da Figura 6 (na ordem do caminho da força) e esquema da Figura 7c |
| Sentido do movimento (cabo 560 desenrola, par gira no sentido horário, cabo 634 enrola, mola estende) | Nota da Figura 6 e seta “braço desce” da Figura 7c |
| Extremidades de cada vetor (A → O, O → D, D → T, T → A) | legenda da imagem da Figura 13 e, no texto, as próprias relações O − A = C<sub>1</sub> u(γ), D − O = C<sub>2</sub> u(180° − q), T − D = R u(φ), A − T = S u(θ) |
| Correspondência entre pontos e numerais (O = 584, A = 562, D = 572, T = saída do cabo da primária) | texto, numa frase |
| Referencial do CAD, fechamento, grau de liberdade, incógnitas S e φ, tangência θ = φ + σ 90° com σ = −1, solução fechada, existência da tangente, caminho inverso e ramo, torque e segunda forma do braço | texto e Equações (29) a (33), sem corte |

A tangência estava escrita duas vezes, antes e depois da Figura 13; ficou uma vez, com σ. A Figura 13 não foi redesenhada: a legenda já traz as extremidades dos vetores, e marcar nela os ângulos γ, φ, θ e 180° − q misturaria dois referenciais, porque a figura está no referencial do desenho da patente e os ângulos do texto estão no do CAD, girado de 180°.

## Antes e depois, por seção

Os textos estão como no DOCX; itálico, subscrito e sobrescrito foram preservados. Cada mudança traz a classe e, quando a informação saiu do parágrafo, onde ela ficou.

### 2.1 Carga do ombro no trabalho acima da cabeça

**E1**, parágrafo reescrito: 65 → 41 palavras

*Antes:*

> O torque exigido do ombro depende do ângulo de elevação, θ (Figura 2). Sob condições estáticas ou semiestáticas, o momento gravitacional sobre o conjunto braço-antebraço varia proporcionalmente ao seno do ângulo articular, com pico quando o segmento fica perpendicular ao vetor da gravidade, a 90° de elevação (Grazi et al., 2020; Palazzi et al., 2022). É esse perfil que qualquer dispositivo de apoio precisa acompanhar.

*Depois:*

> Em condição estática ou semiestática, o momento gravitacional sobre o conjunto braço-antebraço é proporcional ao seno da elevação θ (Figura 2) e atinge o pico a 90°, com o segmento perpendicular à gravidade (Grazi et al., 2020; Palazzi et al., 2022).

- **T**, explicação técnica preservada e sintetizada: A dependência do torque com θ, a proporcionalidade ao seno e o pico a 90° ficam numa frase, com as mesmas citações.
- **R**, descrição redundante eliminada: Saem a frase de abertura, que antecipava o que a Figura 2 mostra, e a de fecho (“É esse perfil que qualquer dispositivo de apoio precisa acompanhar”), retomada como requisito de projeto na seção 2.6 (curva τ(θ)).

### 2.2 Exoesqueletos de membro superior

**E2**, parágrafo reescrito: 74 → 50 palavras

*Antes:*

> Quanto à fonte de energia (Figura 3), esses dispositivos são ativos, com atuadores, sensores e malhas de controle (Perry; Rosen; Burns, 2007; Rahman et al., 2015), passivos, que armazenam e restituem energia em elementos elásticos, ou semipassivos, que regulam mecanicamente o nível de assistência sem injetar energia no movimento (Grazi et al., 2020). No apoio ao ombro em contexto ocupacional, predominam os passivos, cujo estado da arte é sistematizado por Reyes et al. (2023).

*Depois:*

> Quanto à fonte de energia, os exoesqueletos são ativos (Perry; Rosen; Burns, 2007; Rahman et al., 2015), passivos ou semipassivos (Grazi et al., 2020), classes caracterizadas na Figura 3. No apoio ao ombro em contexto ocupacional, predominam os passivos, cujo estado da arte é sistematizado por Reyes et al. (2023).

- **F**, transferida para figura, legenda ou tabela: A caracterização de cada classe (atuadores, sensores e malha de controle; elemento elástico que armazena e restitui energia; regulação mecânica sem injetar energia) está nos três quadros da Figura 3.
- **T**, explicação técnica preservada e sintetizada: As citações continuam ligadas às mesmas classes.

### 2.3 Compensação de gravidade em mecanismos passivos

**E3**, parágrafo reescrito: 90 → 74 palavras

*Antes:*

> A US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018) descreve um arranjo desse tipo (Figura 4, seção 2.6): um elo proximal, solidário a uma base fixada ao tronco, articula-se com um elo distal que acompanha o braço, e um gerador de força de tração, formado por mola e cabo tensionado sobre uma polia, produz o torque de apoio. Abaixo de um ângulo de transição (<i>toggle angle</i>), uma protuberância junto à junta restringe o gerador de força, o torque cai a um valor residual e o braço recupera a liberdade de movimento.

*Depois:*

> Na US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), o torque de apoio vem de um gerador de força de tração, uma mola que traciona um cabo sobre uma polia do elo que acompanha o braço (Figura 4, seção 2.6). Abaixo de um ângulo de transição (<i>toggle angle</i>), uma protuberância junto à junta restringe o gerador de força, e o torque cai a um valor residual, o que devolve ao braço a liberdade de movimento.

- **F**, transferida para figura, legenda ou tabela: A ligação do elo proximal à base do tronco e a articulação com o elo distal estão na chave da Figura 4 (150, 151, 152) e no esquema da Figura 7a.
- **T**, explicação técnica preservada e sintetizada: Ficam o princípio (mola, cabo e polia no elo do braço) e o mecanismo do ângulo de transição, com a queda do torque a um valor residual.

**E4**, parágrafo reescrito: 110 → 95 palavras

*Antes:*

> A EP 3 504 033 B1 (Mizera et al., 2023) trata o mesmo problema por outro caminho (Figura 5, seção 2.6): a força de um atuador passivo é transmitida por um elemento rígido apoiado na pelve, e o elemento elástico atua diretamente sobre uma alavanca solidária ao braço, sem cabo nem polia. A faixa sem torque com o braço baixado vem de um elemento de encosto junto à articulação, em que o elástico passa a se apoiar a partir de um ângulo ajustável; com esse elemento sobre o eixo de rotação, as forças dos dois trechos do elástico passam pelo eixo e não produzem torque, embora o elástico continue tracionado.

*Depois:*

> Na EP 3 504 033 B1 (Mizera et al., 2023), o elemento elástico liga uma barra apoiada na pelve diretamente a uma alavanca solidária ao braço, sem cabo nem polia (Figura 5, seção 2.6). A faixa sem torque com o braço baixado vem de um elemento de encosto junto à articulação, no qual o elástico se apoia a partir de um ângulo ajustável: na posição preferida pela patente, com esse elemento sobre o eixo de rotação, as forças dos dois trechos do elástico passam pelo eixo e não produzem torque, embora o elástico continue tracionado.

- **R**, descrição redundante eliminada: Sai “trata o mesmo problema por outro caminho” e a descrição do elemento rígido como transmissor, que repetia “barra apoiada na pelve”.
- **T**, explicação técnica preservada e sintetizada: Entra aqui “na posição preferida pela patente”, informação que estava no parágrafo do elemento 78 da seção 3.1, removido.
- **T**, explicação técnica preservada e sintetizada: A explicação física do torque nulo (forças dos dois trechos pelo eixo, elástico ainda tracionado) fica inteira.

**E5**, parágrafo reescrito: 57 → 20 palavras

*Antes:*

> Nenhum dos dois documentos, contudo, permite quantificar o torque: as curvas publicadas (Figura 8) têm a abscissa em graus, mas a ordenada não tem unidade declarada na US 9.889.554 B2 e não tem sequer valores na EP 3 504 033 B1. Isso inviabiliza o aproveitamento direto dos dados publicados e motiva a reconstrução geométrica adotada neste trabalho.

*Depois:*

> Nenhum dos dois documentos, contudo, permite quantificar o torque (seção 2.9), o que motiva a reconstrução geométrica adotada neste trabalho.

- **R**, descrição redundante eliminada: A descrição dos eixos das curvas publicadas repetia a seção 2.9 e a Figura 8.
- **T**, explicação técnica preservada e sintetizada: Abscissa em graus, ordenada sem unidade e, na EP, sem valores: passou para a seção 2.9, que agora cobre as três patentes.

### 2.6 Arquiteturas passivas de apoio ao ombro

**E6**, trecho substituído: 76 → 73 palavras

*Antes:*

> Três arquiteturas comerciais consolidaram soluções distintas para esse problema. As patentes não citam os nomes comerciais, e a associação de cada produto à sua patente não pôde ser conferida (seção 3.1); as Figuras 4 a 6 reproduzem os desenhos das patentes, e não os produtos. O shoulderX, desenvolvido na Universidade da Califórnia em Berkeley, usa o gerador de mola, cabo e polia da US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), mecanismo do exoesqueleto 1 (Figura 4).

*Depois:*

> Três arquiteturas comerciais consolidaram soluções distintas para esse problema. As patentes não citam os nomes comerciais, e a associação de cada produto à sua patente não pôde ser conferida (seção 3.1); as Figuras 4 a 6 reproduzem os desenhos das patentes, e não os produtos. O shoulderX, desenvolvido na Universidade da Califórnia em Berkeley, usa o gerador de torque da US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), mecanismo do exoesqueleto 1 (Figura 4).

- **R**, descrição redundante eliminada: “de mola, cabo e polia” repetia a seção 2.3 e a chave da Figura 4.

**E7**, parágrafo reescrito (nota de figura): 44 → 84 palavras

*Antes:*

> Nota: o funcionamento e o caminho dos cabos estão descritos na seção 3.1. O circuito do cabo de ancoragem e o contorno do came sobre a Figura 14D da patente estão na Figura 13, e o fundo do canal do came, na Figura 14.

*Depois:*

> Nota: na chave, os numerais de 636 a 562 seguem o caminho da força, da mola ao suporte do tronco; ao baixar o braço, o cabo 560 desenrola-se da polia primária, o par de polias gira, e o cabo 634 enrola-se no came, estendendo a mola. O esquema da transmissão está na Figura 7c; o circuito do cabo de ancoragem e o contorno do came sobre a Figura 14D da patente, na Figura 13; e o fundo do canal do came, na Figura 14.

- **F**, transferida para figura, legenda ou tabela: O caminho dos cabos (560 de 562 à primária 564, fixado em 561; 634 do came, em 573, pela polia 630 até a mola 636, presa ao chassi) passou para a chave da Figura 6, agora ordenada pelo caminho da força e com o ponto 561.
- **F**, transferida para figura, legenda ou tabela: O sentido do movimento, que estava no parágrafo do exoesqueleto 3 da seção 3.1, passou para esta nota e para a seta de giro da Figura 7c.

**E8**, trecho substituído: 53 → 35 palavras

*Antes:*

> As três soluções buscam o mesmo objetivo funcional: sintetizar, com a geometria e um único elemento elástico, um perfil de torque que acompanhe o momento gravitacional do membro superior ao longo da elevação. A Figura 7 compara, nos três mecanismos, o caminho da força, da origem no elemento elástico ao torque no ombro.

*Depois:*

> As três soluções buscam o mesmo objetivo funcional: sintetizar, com a geometria e um único elemento elástico, um perfil de torque que acompanhe o momento gravitacional do membro superior ao longo da elevação (Figura 7).

- **R**, descrição redundante eliminada: A frase sobre a Figura 7 repetia a legenda (“Caminho da força nos três mecanismos, do elemento elástico ao torque no ombro”).

**E9**, trecho substituído (nota de figura): 53 → 75 palavras

*Antes:*

> Nota: esquemas sem escala, com a topologia dos modelos da seção 3.4. As setas verdes indicam o sentido em que o torque eleva o braço; no exoesqueleto 1, esse torque é −τ, na convenção da seção 3.3. No exoesqueleto 2, abaixo de 24,55° de anteversão, o elástico apoia-se no elemento 78 (regime II).

*Depois:*

> Nota: esquemas sem escala, com a topologia dos modelos da seção 3.4. As setas verdes indicam o sentido em que o torque eleva o braço; no exoesqueleto 1, esse torque é −τ, na convenção da seção 3.3. No exoesqueleto 2, abaixo de 24,55° de anteversão, o elástico apoia-se no elemento 78 (regime II). No exoesqueleto 3, a seta cinza indica o sentido em que o par de polias gira quando o braço desce (seção 3.8).

- **F**, transferida para figura, legenda ou tabela: Acréscimo: a nota explica a seta de giro nova da Figura 7c; a Figura 7b passou a nomear o elemento 8 como elemento distanciador, como na EP.

### 2.7 Balanceamento estático por molas

**E10**, parágrafo reescrito: 81 → 68 palavras

*Antes:*

> No dispositivo da EP 3 504 033 B1, o elástico liga diretamente a barra à alavanca, sem o arranjo de cabo e polia que, segundo Herder (2001), aproxima a mola da condição de comprimento livre nulo. O perfil de torque resulta da variação simultânea do comprimento do elástico e do braço de alavanca com o ângulo, e o contato com o elemento de encosto introduz uma segunda configuração geométrica, de torque nulo ou reduzido, na faixa de braço baixado (Figura 7b).

*Depois:*

> No exoesqueleto 2, não há o arranjo de cabo e polia que, segundo Herder (2001), aproxima a mola da condição de comprimento livre nulo: o perfil de torque resulta da variação simultânea do comprimento do elástico e do braço de alavanca com o ângulo, e o contato com o elemento de encosto acrescenta, com o braço baixado, uma segunda configuração geométrica, de torque nulo ou reduzido (Figura 7b).

- **R**, descrição redundante eliminada: “o elástico liga diretamente a barra à alavanca” repetia a seção 2.3.
- **T**, explicação técnica preservada e sintetizada: A consequência para o balanceamento (sem comprimento livre nulo; perfil pela variação conjunta de comprimento e braço; segunda configuração no contato) fica inteira.

### 2.8 Parâmetros inerciais do membro superior e transporte de eixos

**E11**, trecho substituído: 57 → 33 palavras

*Antes:*

> Como tais parâmetros são fornecidos no centro de massa de cada segmento, sua transposição ao eixo da junta do exoesqueleto demanda o teorema dos eixos paralelos, segundo o qual o momento de inércia em eixo paralelo corresponde à soma do momento no centro de massa com o produto da massa pelo quadrado da distância entre os eixos.

*Depois:*

> Como tais parâmetros são fornecidos no centro de massa de cada segmento, sua transposição ao eixo da junta do exoesqueleto demanda o teorema dos eixos paralelos, ou de Steiner (Equação (1), seção 3.2).

- **M**, conteúdo matemático preservado: O enunciado verbal do teorema repetia a Equação (1) e as definições de I<sub>O</sub>, I<sub>cm</sub>, M e d da seção 3.2.
- **T**, explicação técnica preservada e sintetizada: O texto liga os dois nomes do teorema, usados nas seções 2.8 (eixos paralelos) e 3.2 e 4.1 (Steiner).

### 2.9 Identificação de parâmetros a partir de curvas publicadas

**E12**, parágrafo reescrito: 58 → 66 palavras

*Antes:*

> Quando os parâmetros construtivos não são divulgados pelo fabricante, resta identificá-los a partir daquilo que a patente efetivamente publica. As curvas de torque dessas fontes são, em geral, qualitativas (Figura 8): a ordenada aparece rotulada apenas como torque, sem unidade declarada, circunstância que permite ajustar a forma do perfil, mas não convertê-lo em newton-metro sem dado adicional documentado.

*Depois:*

> Quando os parâmetros construtivos não são divulgados pelo fabricante, resta identificá-los a partir daquilo que a patente efetivamente publica. Nas três patentes, a abscissa das curvas está em graus, mas a ordenada não tem unidade declarada e, na EP 3 504 033 B1, não tem sequer valores (Figura 8): as curvas permitem ajustar a forma do perfil, mas não convertê-lo em newton-metro sem dado adicional documentado.

- **T**, explicação técnica preservada e sintetizada: Recebe a informação que saiu da seção 2.3 e corrige a generalização anterior (“rotulada apenas como torque”): a ordenada é “Torque” na US 9.889.554 B2, “Moment” na US 9.737.374 B2 e não tem rótulo na EP 3 504 033 B1, como diz o quadro da Figura 8.

### Capítulo 3, abertura

**E13**, parágrafo reescrito: 59 → 48 palavras

*Antes:*

> O trabalho é teórico-computacional. O procedimento parte da reconstrução geométrica do mecanismo e chega ao torque estático que ele entrega em função do ângulo, passando pela identificação dos parâmetros que a patente não publica. Cada seção deste capítulo é uma etapa do procedimento (Figura 9) e trata dos exoesqueletos 1, 2 e 3, nessa ordem, como o capítulo 4.

*Depois:*

> O trabalho é teórico-computacional: as seções deste capítulo seguem as etapas da Figura 9, da reconstrução geométrica ao torque estático em função do ângulo, passando pela identificação dos parâmetros que a patente não publica, e tratam dos exoesqueletos 1, 2 e 3, nessa ordem, como o capítulo 4.

- **R**, descrição redundante eliminada: Três frases viram uma; a sequência das etapas é a da Figura 9.

### 3.1 Reconstrução geométrica em CAD

**E14**, parágrafo reescrito: 114 → 104 palavras

*Antes:*

> No exoesqueleto 1, a geometria do gerador de torque da US 9.889.554 B2 foi reconstruída no Autodesk Fusion sobre os desenhos da patente, em especial a vista em corte do gerador de torque (Figura 42 da patente, reproduzida na Figura 4b), e escalada a partir de uma estimativa de medida antropométrica. Da reconstrução saem as constantes geométricas, a pose de referência, e a massa, o centro de massa e o momento de inércia de cada peça (seção 4.1). Por dependerem do fator de escala, da interpretação de desenhos não cotados e do material atribuído a cada peça, essas grandezas são classificadas como “medidas em CAD”, e não como dimensões ou propriedades do dispositivo comercial.

*Depois:*

> No exoesqueleto 1, o gerador de torque foi reconstruído no Autodesk Fusion sobre os desenhos da US 9.889.554 B2, sobretudo a vista em corte da Figura 42 da patente (Figura 4b), e escalado a partir de uma estimativa de medida antropométrica. A reconstrução fornece as constantes geométricas, a pose de referência e a massa, o centro de massa e o momento de inércia de cada peça (seção 4.1). Como dependem do fator de escala, da interpretação de desenhos não cotados e do material atribuído a cada peça, essas grandezas são classificadas como “medidas em CAD”, e não como dimensões ou propriedades do dispositivo comercial.

- **N**, não reduzível: necessário à reprodução do modelo: Ferramenta, desenho de origem, escala e a classificação “medidas em CAD” com sua justificativa são necessários para reproduzir e qualificar os dados; o parágrafo só foi enxugado.

**E15**, parágrafo reescrito: 102 → 87 palavras

*Antes:*

> No exoesqueleto 2, os componentes da EP 3 504 033 B1 (Mizera et al., 2023), da Ottobock, estão identificados na Figura 5: o elemento de apoio do braço liga-se pela articulação 20 à barra 18, elemento de transmissão de força apoiado num cinto pélvico. O atuador passivo, uma mola de tração na Figura 1 da patente e um cabo ou fio elástico na Figura 18 da patente, tem uma extremidade presa à barra 18, e a outra atua sobre um elemento de alavanca do elemento distanciador 8, de modo que a força é aplicada excentricamente em relação ao eixo da articulação 20.

*Depois:*

> No exoesqueleto 2, o circuito do mecanismo da EP 3 504 033 B1 (Mizera et al., 2023), cujos componentes estão na Figura 5, foi fechado no modelo em CAD, com as grandezas da Tabela 5 (seção 4.1); o elemento 78, Anlageelement na patente, é chamado aqui de elemento de encosto. A planilha de composição inercial identifica o modelo como Ottobock IX Shoulder Air; como a patente não nomeia o produto, a correspondência entre esse produto, o modelo em CAD e os desenhos da patente não está documentada.

- **F**, transferida para figura, legenda ou tabela: Ligações entre componentes (6 formado por 8 e 10, articulação 20, barra 18, cinto pélvico 16) e tipo de atuador (mola de tração na Figura 1 da patente, cabo ou fio elástico na Figura 18): Nota da Figura 5, que já trazia essas informações.
- **R**, descrição redundante eliminada: “da Ottobock” repetia a seção 2.6. A força aplicada fora do eixo da articulação está na seção 2.3 (alavanca solidária ao braço), na seção 3.4 (alavanca OP de comprimento <i>e</i>) e na seção 3.10 (<i>e</i><sub>c</sub> como excentricidade).
- **T**, explicação técnica preservada e sintetizada: Do parágrafo do elemento 78, removido: o nome Anlageelement e o termo adotado ficam aqui; o contato a partir de um ângulo, na seção 2.3 e na Figura 5b; a posição preferida sobre o eixo, na seção 2.3.
- **N**, não reduzível: necessário à reprodução do modelo: A ressalva sobre a correspondência entre produto, modelo em CAD e patente fica inteira.

**E16**, parágrafo removido: 113 → 0 palavras

*Antes:*

> O elemento 78, chamado na patente de Anlageelement e aqui de elemento de encosto, fica junto à articulação 20 e encosta no elemento elástico a partir de um ângulo predeterminado entre o elemento de apoio do braço e a barra (Figura 22 da patente, reproduzida na Figura 5b). A patente prefere o elemento 78 sobre o eixo da articulação 20. O circuito foi fechado no modelo em CAD, cujas grandezas estão na Tabela 5 (seção 4.1). A planilha de composição inercial identifica o modelo como Ottobock IX Shoulder Air; como a patente não nomeia o produto, a correspondência entre esse produto, o modelo em CAD e os desenhos da patente não está documentada.

*Depois:* parágrafo removido.

- **T**, explicação técnica preservada e sintetizada: Conteúdo redistribuído: ver E15 e E4.

**E17**, parágrafo reescrito: 135 → 119 palavras

*Antes:*

> No exoesqueleto 3, nas Figuras 14C e 14D da US 9.737.374 B2 (Doyle, 2017), da Levitate, reproduzidas na Figura 6a, o chassi 580 do apoio de braço gira em torno do pivô horizontal do ombro, 584. O cabo de ancoragem 560 sai do ponto 562, preso ao suporte do tronco, enrola-se na polia primária 564 e prende-se a ela. A polia secundária 570 é solidária à primária, e as duas giram em torno do pino 572, no chassi. O cabo da mola 634 prende-se à secundária no ponto 573, passa pela polia de reversão 630, no pino 632, e chega à mola 636, cuja outra ponta fica presa ao chassi. Ao baixar o braço, o cabo 560 desenrola-se da primária, o par de polias gira, e o cabo 634 enrola-se na secundária, estendendo a mola.

*Depois:*

> No exoesqueleto 3, a US 9.737.374 B2 (Doyle, 2017) não traz cotas do mecanismo nem a rigidez e o comprimento livre da mola: os desenhos das Figuras 14C, 14D, 15A e 15B da patente são a única fonte geométrica, e a Figura 16 da patente traz, sem unidade na ordenada, o momento do dispositivo (AASM), o do peso do braço (AWM) e o resultante (RM) em função do ângulo Θ do apoio de braço (Figura 8c; seção 3.3). A polia secundária 570, solidária à primária 564, é o came (Figura 6b), cujo canal a patente divide em três zonas: na Z10, o raio é constante; na Z11, ele diminui continuamente; e na Z12, o canal forma um trecho reto.

- **F**, transferida para figura, legenda ou tabela: O caminho dos cabos 560 e 634 pelas polias 564, 570 e 630 até a mola 636, com as fixações 561, 562 e 573 e o pino 572, ficou na chave da Figura 6 (ordenada pelo caminho da força) e no esquema da Figura 7c; o sentido do movimento, na Nota da Figura 6 e na seta da Figura 7c.
- **R**, descrição redundante eliminada: “da Levitate” repetia a seção 2.6; a definição de Θ (eixo maior com a horizontal, positivo acima) repetia a seção 3.3, onde continua.
- **N**, não reduzível: necessário à reprodução do modelo: Ausência de cotas, rigidez e comprimento livre, desenhos que servem de fonte, curvas AASM, AWM e RM e a definição de cada zona do came ficam no texto: delimitam o que o modelo pode identificar.
- **T**, explicação técnica preservada e sintetizada: Os parágrafos do caminho dos cabos e do came foram fundidos num só.

**E18**, parágrafo removido: 117 → 0 palavras

*Antes:*

> A secundária 570 é o came (Figura 6b). A patente divide o canal em três zonas: na Z10, o raio é constante; na Z11, ele diminui continuamente; e na Z12, o canal forma um trecho reto (Doyle, 2017). A Figura 16 da US 9.737.374 B2 traz o momento do dispositivo (AASM), o do peso do braço (AWM) e o resultante (RM) em função do ângulo Θ do eixo maior do apoio de braço com a horizontal, positivo acima dela, sem unidade na ordenada (Figura 8c). O documento não traz cotas do mecanismo nem a rigidez e o comprimento livre da mola: os desenhos das Figuras 14C, 14D, 15A e 15B são a única fonte geométrica da patente.

*Depois:* parágrafo removido.

- **T**, explicação técnica preservada e sintetizada: Fundido em E17.

**E19**, parágrafo reescrito: 51 → 47 palavras

*Antes:*

> O modelo é plano e representa só a rotação do apoio de braço em torno do eixo do pivô 584. O circuito do mecanismo foi fechado no modelo em CAD deste trabalho, cuja pose é a da Figura 14D, e as grandezas medidas nesse modelo estão na Tabela 7 (seção 4.1).

*Depois:*

> O modelo é plano e representa só a rotação do apoio de braço em torno do eixo do pivô 584. O circuito do mecanismo foi fechado no modelo em CAD deste trabalho, na pose da Figura 14D da patente, com as grandezas da Tabela 7 (seção 4.1).

- **N**, não reduzível: necessário à reprodução do modelo: Hipótese de modelo plano, pose de referência e origem das grandezas ficam no texto.

### 3.2 Parâmetros inerciais e transporte ao eixo

**E20**, parágrafo reescrito: 76 → 57 palavras

*Antes:*

> No exoesqueleto 2, o membro humano é o de referência (seção 3), em série a partir de O. O momento de inércia de cada segmento no centro de massa é M<sub>s</sub> (k L)<sup>2</sup>, com k o raio de giração transversal em fração do comprimento L, e o transporte ao eixo da articulação 20 usa o teorema de Steiner. A Tabela 6, na seção 4.1, reúne os resultados, que coincidem com os da planilha de composição inercial.

*Depois:*

> No exoesqueleto 2, o membro de referência fica em série a partir de O, e o momento de inércia de cada segmento no centro de massa é M<sub>s</sub> (k L)<sup>2</sup>, com k o raio de giração transversal em fração do comprimento L. Os resultados, na Tabela 6 (seção 4.1), coincidem com os da planilha de composição inercial.

- **R**, descrição redundante eliminada: “o transporte ao eixo da articulação 20 usa o teorema de Steiner” repetia a primeira frase da seção 3.2, que vale para os três modelos.
- **M**, conteúdo matemático preservado: A expressão M<sub>s</sub> (k L)<sup>2</sup> e a definição de k e L ficam.

**E21**, parágrafo reescrito: 82 → 69 palavras

*Antes:*

> No exoesqueleto 3, o membro superior é o de referência (seção 3), alinhado ao eixo maior do apoio de braço, com o centro do ombro admitido no eixo do pivô 584 e o transporte ao eixo pelo teorema de Steiner. O artigo de Okabe, Brittes e Brito (2026), que usa a curva desta patente numa simulação multicorpos, adota massas que correspondem às frações de de Leva (1996) para 82,8 kg de massa corporal; esse membro entra só na comparação da seção 4.8.

*Depois:*

> No exoesqueleto 3, o membro de referência fica alinhado ao eixo maior do apoio de braço, com o centro do ombro admitido no eixo do pivô 584. O artigo de Okabe, Brittes e Brito (2026), que usa a curva desta patente numa simulação multicorpos, adota massas que correspondem às frações de de Leva (1996) para 82,8 kg de massa corporal; esse membro entra só na comparação da seção 4.8.

- **R**, descrição redundante eliminada: Sai a repetição do teorema de Steiner (primeira frase da seção 3.2).
- **N**, não reduzível: necessário à reprodução do modelo: As hipóteses de alinhamento e de centro do ombro no pivô 584 ficam.

### 3.3 Referenciais e convenções angulares e de sinal

**E22**, parágrafo reescrito: 67 → 61 palavras

*Antes:*

> Os três mecanismos são tratados como planos, com origem O no eixo de rotação do braço. Os ângulos são medidos a partir de +x, no sentido anti-horário, com u(x) = (cos x, sin x); os comprimentos estão em milímetros, e os ângulos entram em graus, com uma única conversão para radianos dentro das contas. A Figura 10 resume as convenções angulares de cada mecanismo, detalhadas a seguir.

*Depois:*

> Os três mecanismos são tratados como planos, com origem O no eixo de rotação do braço e as convenções angulares da Figura 10. Os ângulos são medidos a partir de +x, no sentido anti-horário, com u(x) = (cos x, sin x); os comprimentos estão em milímetros, e os ângulos entram em graus, com uma única conversão para radianos dentro das contas.

- **R**, descrição redundante eliminada: A frase final, que anunciava a Figura 10, foi incorporada à primeira.
- **M**, conteúdo matemático preservado: A definição de u(x) fica aqui e passa a ser a única do capítulo (ver E35).

**E23**, parágrafo reescrito: 29 → 18 palavras

*Antes:*

> No exoesqueleto 1, a origem O fica no eixo da junta (pivô). A variável independente do modelo é q, o ângulo interno θ\* entre os elos referido ao desenho:

*Depois:*

> No exoesqueleto 1, a variável independente é q, o ângulo interno θ\* entre os elos referido ao desenho:

- **R**, descrição redundante eliminada: “a origem O fica no eixo da junta (pivô)” repetia a primeira frase da seção 3.3 e a Nota da Figura 11.

**E24**, parágrafo reescrito: 33 → 130 palavras

*Antes:*

> No exoesqueleto 2, a origem O fica no eixo da articulação 20, admitido coincidente com o centro do ombro, com eixo x anterior e eixo y para cima, nas convenções da seção 3.

*Depois:*

> No exoesqueleto 2, O fica no eixo da articulação 20, com eixo x anterior e eixo y para cima, e a variável independente é q, a direção da alavanca OP, de comprimento <i>e</i> (seção 3.4). A anteversão do braço, θ<sub>el</sub>, de 0° com o braço pendente e 90° com o braço horizontal à frente, é a abscissa das Figuras 16 e 17 da patente e dispensa conversão em elevação anatômica. O modelo iguala o giro do elemento de apoio do braço em relação à barra 18 à anteversão, o que supõe o eixo da articulação 20 no centro do ombro e a barra 18 fixa em relação ao tronco; a patente não garante essa condição, e as comparações angulares com as Figuras 16 e 17 da patente dependem dessa hipótese.

- **T**, explicação técnica preservada e sintetizada: Três parágrafos curtos viram um; “admitido coincidente com o centro do ombro” estava repetido na hipótese da última frase, que fica.
- **N**, não reduzível: necessário à reprodução do modelo: Referencial, variável independente, definição de θ<sub>el</sub> e a hipótese com seu limite de validade ficam.

**E25**, parágrafo removido: 55 → 0 palavras

*Antes:*

> A variável independente é q, a direção da alavanca, representada pelo segmento OP, de comprimento <i>e</i> (seção 3.4). A anteversão do braço, θ<sub>el</sub>, com 0° para o braço pendente e 90° para o braço horizontal à frente, é a abscissa das Figuras 16 e 17 da patente e não precisa ser convertida em elevação anatômica.

*Depois:* parágrafo removido.

- **T**, explicação técnica preservada e sintetizada: Fundido em E24.

**E26**, parágrafo removido: 63 → 0 palavras

*Antes:*

> O modelo admite que o giro do elemento de apoio do braço em relação à barra 18 seja igual à anteversão, o que supõe o eixo da articulação 20 no centro do ombro e a barra 18 fixa em relação ao tronco. A patente não garante essa condição, e as comparações angulares com as Figuras 16 e 17 da patente dependem dessa hipótese.

*Depois:* parágrafo removido.

- **T**, explicação técnica preservada e sintetizada: Fundido em E24.

**E27**, parágrafo reescrito: 25 → 70 palavras

*Antes:*

> em que q<sub>pose</sub> é a direção de OP na pose do CAD e θ<sub>b,pose</sub> o ângulo do braço com a horizontal nessa pose, positivo acima.

*Depois:*

> em que q<sub>pose</sub> é a direção de OP na pose do CAD e θ<sub>b,pose</sub> = 7,962°, o ângulo do braço com a horizontal nessa pose, positivo acima dela, com o sinal conferido no CAD (Tabela 5). O torque τ é positivo no sentido anti-horário, o de θ<sub>el</sub> crescente, e τ &gt; 0 assiste a subida do braço; o torque do peso tem sinal oposto na faixa de 0° a 180°.

- **M**, conteúdo matemático preservado: Definições de q<sub>pose</sub> e θ<sub>b,pose</sub>, valor e sinal conferido, e a convenção de sinal do torque ficam; três parágrafos viram um.

**E28**, parágrafo removido: 35 → 0 palavras

*Antes:*

> O torque τ é positivo no sentido anti-horário, que é o de θ<sub>el</sub> crescente; τ &gt; 0 assiste a subida do braço. O torque do peso tem sinal oposto na faixa de 0° a 180°.

*Depois:* parágrafo removido.

- **T**, explicação técnica preservada e sintetizada: Fundido em E27.

**E29**, parágrafo removido: 19 → 0 palavras

*Antes:*

> O ângulo θ<sub>b,pose</sub> = 7,962° é positivo, como conferido no CAD: na pose, o braço fica acima da horizontal.

*Depois:* parágrafo removido.

- **T**, explicação técnica preservada e sintetizada: Fundido em E27.

**E30**, parágrafo removido: 32 → 0 palavras

*Antes:*

> No exoesqueleto 3, a origem O fica no eixo do pivô 584, no referencial do CAD, que é o das Figuras 14C e 14D girado de 180°, nas convenções da seção 3.

*Depois:* parágrafo removido.

- **T**, explicação técnica preservada e sintetizada: Fundido em E31.

**E31**, parágrafo reescrito: 104 → 130 palavras

*Antes:*

> A variável independente é q, o ângulo entre C<sub>2</sub> e a horizontal, 61,724° na pose do CAD; q cresce quando o braço desce. A abscissa da Figura 16 da US 9.737.374 B2 é Θ, o ângulo do eixo maior do apoio de braço com a horizontal, positivo acima dela; a elevação a partir do braço pendente é Θ + 90°. A comparação com o peso do membro supõe o braço alinhado ao eixo maior e o centro do ombro no pivô 584. No CAD, o eixo maior do apoio de braço fica 26,741° além de C<sub>2</sub>, no sentido em que q cresce, e, portanto,

*Depois:*

> No exoesqueleto 3, O fica no eixo do pivô 584, no referencial do CAD, que é o das Figuras 14C e 14D da patente girado de 180°, e a variável independente é q, o ângulo entre C<sub>2</sub> (seção 3.4) e a horizontal, de 61,724° na pose do CAD, que cresce quando o braço desce. A abscissa da Figura 16 da patente é Θ, o ângulo do eixo maior do apoio de braço com a horizontal, positivo acima dela; a elevação a partir do braço pendente é Θ + 90°, e a comparação com o peso do membro supõe o braço alinhado ao eixo maior e o centro do ombro no pivô 584. No CAD, o eixo maior fica 26,741° além de C<sub>2</sub>, no sentido em que q cresce, e, portanto,

- **M**, conteúdo matemático preservado: Referencial, q, Θ, a relação Θ + 90° e a defasagem de 26,741° que leva à Equação (7) ficam.
- **N**, não reduzível: necessário à reprodução do modelo: A hipótese da comparação com o peso (braço no eixo maior, ombro no pivô 584) fica.

**E32**, parágrafo reescrito: 41 → 72 palavras

*Antes:*

> e a pose do CAD está em Θ = −88,465°. As propriedades de massa da seção 3.2 estão em outro referencial, o da peça, que é o da Figura 14D girado; os ângulos a<sub>i</sub> são medidos a partir do eixo maior.

*Depois:*

> e a pose do CAD está em Θ = −88,465°. As propriedades de massa da seção 3.2 estão em outro referencial, o da peça, que é o da Figura 14D da patente girado, e os ângulos a<sub>i</sub> são medidos a partir do eixo maior. O torque τ é positivo no sentido anti-horário, o de Θ crescente, e τ &gt; 0 assiste a subida do braço; o torque do peso tem sinal oposto.

- **M**, conteúdo matemático preservado: Convenção de sinal fundida ao parágrafo anterior, sem mudança.

**E33**, parágrafo removido: 29 → 0 palavras

*Antes:*

> O torque τ é positivo no sentido anti-horário, que é o de Θ crescente; τ &gt; 0 assiste a subida do braço. O torque do peso tem sinal oposto.

*Depois:* parágrafo removido.

- **T**, explicação técnica preservada e sintetizada: Fundido em E32.

### 3.4 Fechamento do circuito vetorial e braço de momento

**E34**, parágrafo reescrito: 72 → 55 palavras

*Antes:*

> No exoesqueleto 1, a cinemática do gerador de torque é descrita por um circuito vetorial fechado, percorrido do pivô O até a ancoragem A do cabo, de A até o ponto de tangência T ao longo do vão livre do cabo, de T até o centro D do tambor e de D de volta a O ao longo do elo. O vetor fixo do pivô à ancoragem, no referencial do desenho, é

*Depois:*

> No exoesqueleto 1, o circuito vetorial do gerador de torque passa pelo pivô O, pela ancoragem A do cabo, pelo ponto T em que o cabo tangencia o tambor e pelo centro D do tambor e volta a O pelo elo (Figura 11). O vetor fixo de O a A, no referencial do desenho, é

- **M**, conteúdo matemático preservado: Pontos e ordem do circuito ficam; os trechos (s de A a T, R, C) são definidos logo após a Equação (9), como antes.
- **R**, descrição redundante eliminada: “a cinemática é descrita por um circuito vetorial fechado, percorrido…” vira “o circuito passa por…”.

**E35**, trecho substituído: 81 → 74 palavras

*Antes:*

> em que h e p são as componentes desse vetor no referencial do elo proximal. A posição da ancoragem h é o parâmetro geométrico mais incerto do mecanismo e permanece explícita em todas as equações; a cota lida no CAD, H<sub>CAD</sub> = 34,785 mm, é uma medida em CAD, distinta do valor adotado no modelo, H<sub>CAL</sub> = 22,701 mm (seção 3.9). Com u(x) = (cos x, sin x) e u<sub>⊥</sub>(x) = (−sin x, cos x), o fechamento do circuito se escreve

*Depois:*

> em que h e p são as componentes desse vetor no referencial do elo proximal. A posição da ancoragem h é o parâmetro geométrico mais incerto do mecanismo e permanece explícita em todas as equações; a cota lida no CAD, H<sub>CAD</sub> = 34,785 mm, é uma medida em CAD, distinta do valor adotado no modelo, H<sub>CAL</sub> = 22,701 mm (seção 3.9). Com u<sub>⊥</sub>(x) = (−sin x, cos x), o fechamento do circuito se escreve

- **M**, conteúdo matemático preservado: u(x) já está definido na seção 3.3; fica só a definição nova, u<sub>⊥</sub>.

**E36**, parágrafo removido: 82 → 0 palavras

*Antes:*

> A Figura 11 sobrepõe esse circuito à Figura 42 da US 9.889.554 B2, na pose de referência, alinhado pelo pivô 151, que faz o papel de O, e pelo centro do tambor 183, que faz o papel de D. O vetor B foi desenhado com a cota do CAD, h = H<sub>CAD</sub> = 34,785 mm, medida de 151 ao longo do 150 até antes do 176, e com p = 3,155 mm, a 90°, até o 176, onde fica a ancoragem A.

*Depois:* parágrafo removido.

- **F**, transferida para figura, legenda ou tabela: Alinhamento pelo pivô 151 e pelo centro do tambor 183, pose de referência e cotas usadas para desenhar B (h = H<sub>CAD</sub> = 34,785 mm, de 151 ao longo do 150 até antes do 176; p = 3,155 mm, a 90°, até o 176): Nota da Figura 11, que já trazia o alinhamento; p também está na Tabela 3.

**E37**, parágrafo reescrito (nota de figura): 107 → 143 palavras

*Antes:*

> Nota: desenho da patente em cinza. O é o pivô, A a ancoragem do cabo, D o centro do tambor e T o ponto de tangência; as componentes h e p de B estão tracejadas. O desenho foi alinhado pelo pivô 151 (O) e pelo centro do tambor 183 (D), que por isso coincidem por construção; a posição de A no 176 é o que a sobreposição testa. Com h = H<sub>CAL</sub> = 22,701 mm, valor adotado no modelo, A fica 12,084 mm abaixo, sobre a perna h. O painel da direita amplia a região do pivô, onde se distinguem o vetor B e o braço m.

*Depois:*

> Nota: desenho da patente em cinza, na pose de referência. O é o pivô, A a ancoragem do cabo, D o centro do tambor e T o ponto de tangência. O vetor B foi desenhado com h = H<sub>CAD</sub> = 34,785 mm, medida de 151 ao longo do 150 até antes do 176, e p = 3,155 mm, a 90°, até o 176, onde fica A; as duas componentes estão tracejadas. O desenho foi alinhado pelo pivô 151 (O) e pelo centro do tambor 183 (D), que por isso coincidem por construção; a posição de A no 176 é o que a sobreposição testa. Com h = H<sub>CAL</sub> = 22,701 mm, valor adotado no modelo, A fica 12,084 mm abaixo, sobre a perna h. O painel da direita amplia a região do pivô, onde se distinguem o vetor B e o braço m.

- **F**, transferida para figura, legenda ou tabela: Recebe a pose e as cotas usadas para desenhar B, que estavam no texto (E36).

**E38**, parágrafo reescrito: 124 → 119 palavras

*Antes:*

> No exoesqueleto 2, a ancoragem A do elástico fica na barra 18, e o ponto P, no pino do rasgo da alavanca solidária ao braço. No CAD, o elástico prende-se a uma peça de C<sub>3</sub> = 14,907 mm, articulada nesse pino e desenhada girada de β<sub>c</sub> = −49,647°. Por ser articulada, a peça se alinha ao elástico, e a força age no pino, como na Figura 22 da patente. A alavanca é, assim, o segmento OP, de comprimento <i>e</i> = e<sub>c</sub> = 34,785 mm e direção q; a peça só entra para fechar o circuito com o comprimento do elástico medido no CAD (seção 4.1). O vetor fixo de A a O e as posições de P e do centro do elemento 78 são

*Depois:*

> No exoesqueleto 2, a ancoragem A do elástico fica na barra 18, e P, no pino do rasgo da alavanca solidária ao braço (Figura 12). No CAD, o elástico prende-se a uma peça articulada nesse pino (C<sub>3</sub> e β<sub>c</sub> na Tabela 5); por ser articulada, a peça se alinha ao elástico, e a força age no pino, como na Figura 22 da patente. A alavanca é, assim, o segmento OP, de comprimento <i>e</i> = e<sub>c</sub> = 34,785 mm e direção q, e a peça só entra para fechar o circuito com o comprimento do elástico medido no CAD (seção 4.1). O vetor fixo de A a O e as posições de P e do centro do elemento 78 são

- **F**, transferida para figura, legenda ou tabela: C<sub>3</sub> = 14,907 mm e β<sub>c</sub> = −49,647° ficam na Tabela 5, já citada.
- **N**, não reduzível: necessário à reprodução do modelo: A justificativa de a força agir no pino (peça articulada) e o papel da peça no fechamento ficam, porque definem o ponto de aplicação usado no modelo.

**E39**, parágrafo removido: 68 → 0 palavras

*Antes:*

> A Figura 12 sobrepõe esses circuitos à Figura 22 da patente, com o braço elevado e com o braço baixado. Em cada desenho, o modelo foi calculado na anteversão lida na figura, θ<sub>el</sub> = 96,5° e −2,2°, e alinhado pelo centro da articulação 20, que faz o papel de O, e pela extremidade inferior do elástico desenhado, junto à braçadeira da barra 18, onde fica a ancoragem A.

*Depois:* parágrafo removido.

- **R**, descrição redundante eliminada: A primeira frase repetia a legenda da Figura 12.
- **F**, transferida para figura, legenda ou tabela: As anteversões lidas no desenho (96,5° e −2,2°) e os pontos de alinhamento (centro da articulação 20 e extremidade inferior do elástico junto à braçadeira da barra 18) foram para a Nota da Figura 12.

**E40**, trecho substituído (nota de figura): 149 → 185 palavras

*Antes:*

> Nota: desenho da patente em cinza, girado para a orientação de leitura. Regime I, com o braço elevado: circuito fechado C<sub>1</sub>, C<sub>2</sub>, <i>e</i> e s. Regime II, com o braço baixado: circuito fechado C<sub>1</sub>, C<sub>2</sub>, p e s − x, e triângulo <i>e</i>, p e x; o elemento 78, na ponta de p, só entra depois do contato. As linhas pontilhadas indicam o eixo do braço. À direita, ampliação da região do pivô. Em cada pose, O e A coincidem por construção, porque o desenho foi alinhado por esses dois pontos; só P e o elemento 78 testam o modelo. O P do modelo fica a 1,8 mm do pino do elástico desenhado com o braço elevado e a 4,7 mm com o braço baixado; com o braço baixado, o centro do elemento 78 do CAD fica a 22,7 mm do ponto em que o elástico desenhado se dobra.

*Depois:*

> Nota: desenho da patente em cinza, girado para a orientação de leitura. Regime I, com o braço elevado: circuito fechado C<sub>1</sub>, C<sub>2</sub>, <i>e</i> e s. Regime II, com o braço baixado: circuito fechado C<sub>1</sub>, C<sub>2</sub>, p e s − x, e triângulo <i>e</i>, p e x; o elemento 78, na ponta de p, só entra depois do contato. As linhas pontilhadas indicam o eixo do braço. À direita, ampliação da região do pivô. Em cada pose, o modelo foi calculado na anteversão lida no desenho, θ<sub>el</sub> = 96,5° com o braço elevado e −2,2° com o braço baixado, e alinhado pelo centro da articulação 20 (O) e pela extremidade inferior do elástico desenhado, junto à braçadeira da barra 18 (A); esses dois pontos coincidem por construção, e só P e o elemento 78 testam o modelo. O P do modelo fica a 1,8 mm do pino do elástico desenhado com o braço elevado e a 4,7 mm com o braço baixado; com o braço baixado, o centro do elemento 78 do CAD fica a 22,7 mm do ponto em que o elástico desenhado se dobra.

- **F**, transferida para figura, legenda ou tabela: Recebe as anteversões e os pontos de alinhamento que estavam no texto (E39).

**E41**, parágrafo reescrito: 125 → 117 palavras

*Antes:*

> No exoesqueleto 3, o cabo 560 fecha um circuito vetorial com o suporte e o chassi (Figura 13), pelos pontos O, o pivô 584; A, o ponto de ancoragem 562; D, o pino 572; e T, o ponto em que o cabo deixa a polia primária. Os vetores são C<sub>1</sub>, de A a O, fixo no suporte, na direção γ; C<sub>2</sub>, de O a D, solidário ao chassi, na direção 180° − q do referencial do CAD; R, de D a T, o raio da polia primária, na direção φ; e S, de T a A, o vão livre do cabo, na direção θ. O circuito fechado, S u(θ) + R u(φ) + C<sub>2</sub> u(180° − q) + C<sub>1</sub> u(γ) = 0, tem as componentes

*Depois:*

> No exoesqueleto 3, o cabo 560 fecha o circuito da Figura 13, em que O é o pivô 584, A o ponto de ancoragem 562, D o pino 572 e T o ponto em que o cabo deixa a polia primária. No referencial do CAD, os vetores do circuito são O − A = C<sub>1</sub> u(γ), fixo no suporte; D − O = C<sub>2</sub> u(180° − q), solidário ao chassi; T − D = R u(φ), com R o raio da primária; e A − T = S u(θ), com S o vão livre do cabo. O circuito fechado, S u(θ) + R u(φ) + C<sub>2</sub> u(180° − q) + C<sub>1</sub> u(γ) = 0, tem as componentes

- **M**, conteúdo matemático preservado: As extremidades e o sentido de cada vetor passam a ser dados pela própria relação vetorial (O − A, D − O, T − D, A − T), no lugar de “de A a O”, “de O a D”…; a legenda da Figura 13 traz as mesmas extremidades.
- **R**, descrição redundante eliminada: “fecha um circuito vetorial com o suporte e o chassi” e a lista dos pontos em frases separadas foram condensados.
- **N**, não reduzível: necessário à reprodução do modelo: Correspondência entre pontos e numerais, referencial do CAD e direção de cada vetor ficam: sem eles o circuito não se reproduz.

**E42**, parágrafo reescrito: 51 → 71 palavras

*Antes:*

> O mecanismo tem um grau de liberdade: a variável primária é q, e as secundárias são S e φ, porque o cabo sai tangente à polia, com θ = φ − 90°, e a tangência elimina uma incógnita, não uma equação. Com d = A − D, a solução é fechada:

*Depois:*

> O mecanismo tem um grau de liberdade: a variável primária é q, e as secundárias são S e φ, porque o cabo sai tangente à polia, com θ = φ + σ 90°, e a tangência elimina uma incógnita, não uma equação; o lado σ = −1, isto é, θ = φ − 90°, é o confirmado na pose do CAD. Com d = A − D, a solução é fechada:

- **M**, conteúdo matemático preservado: A condição de tangência estava em dois parágrafos (antes e depois da Figura 13); agora fica num só, com σ e o lado confirmado no CAD.

**E43**, parágrafo reescrito: 43 → 7 palavras

*Antes:*

> O cabo 560 deixa a polia primária tangente a ela, com θ = φ + σ 90°; o lado σ = −1, isto é, θ = φ − 90°, é o confirmado na pose do CAD. O vetor de O a T é

*Depois:*

> O vetor de O a T é

- **M**, conteúdo matemático preservado: A tangência θ = φ + σ 90° e o lado σ = −1 foram para E42.

### 3.5 Caminho do elemento elástico, lei da mola e torque

**E44**, parágrafo reescrito: 80 → 63 palavras

*Antes:*

> No exoesqueleto 1, a mola é tracionada pelo cabo, que vai da ancoragem até o tambor, onde se enrola. Admitido cabo inextensível, a extensão da mola acompanha a variação do caminho total do cabo, composto pelo vão livre s e pelo arco enrolado no tambor, cujo comprimento varia com o ângulo porque o vão livre gira em relação ao elo distal. Sendo ψ o ângulo entre a direção do cabo e a direção do elo, reduzido ao intervalo (−π, π),

*Depois:*

> No exoesqueleto 1, admitido o cabo inextensível, a extensão da mola acompanha a variação do caminho total do cabo, soma do vão livre s com o arco enrolado no tambor, que varia com o ângulo porque o vão livre gira em relação ao elo distal. Sendo ψ o ângulo entre a direção do cabo e a do elo, reduzido ao intervalo (−π, π),

- **F**, transferida para figura, legenda ou tabela: “a mola é tracionada pelo cabo, que vai da ancoragem até o tambor, onde se enrola” é o que mostram a Figura 7a e a chave da Figura 4.
- **N**, não reduzível: necessário à reprodução do modelo: A hipótese de cabo inextensível, a composição do caminho e a definição de ψ ficam.

**E45**, parágrafo reescrito: 78 → 65 palavras

*Antes:*

> No exoesqueleto 3, a força da mola chega ao cabo 560 pelo par de polias. O cabo da mola 634 sai da secundária 570 e segue até a polia de reversão 630, e o par gira sem atrito em torno de D. Com F<sub>s</sub> a tração no cabo da mola e r o raio efetivo da secundária, isto é, a distância de D à linha do cabo 634, o equilíbrio do par dá F<sub>a</sub> R = F<sub>s</sub> r.

*Depois:*

> No exoesqueleto 3, a força da mola chega ao cabo 560 pelo par de polias, que gira sem atrito em torno de D. Com F<sub>s</sub> a tração no cabo da mola e r o raio efetivo da secundária, isto é, a distância de D à linha do cabo 634, o equilíbrio de momentos do par em torno de D dá F<sub>a</sub> R = F<sub>s</sub> r.

- **F**, transferida para figura, legenda ou tabela: O trajeto do cabo 634, da secundária à polia 630, está na chave da Figura 6 e na Figura 7c.
- **M**, conteúdo matemático preservado: A hipótese sem atrito, a definição de r e o equilíbrio F<sub>a</sub> R = F<sub>s</sub> r ficam.

**E46**, trecho substituído: 65 → 57 palavras

*Antes:*

> Por simplificação, a polia de reversão 630 fica fora da varredura: o cabo 634 é tomado na direção de 572 para 632, medida na Figura 14D, como se a polia estivesse no infinito; numa geometria de teste, essa simplificação muda r em até 0,031 R20. A mola, cuja rigidez e cujo comprimento livre a patente não informa, entra como mola linear, e o torque fica

*Depois:*

> Por simplificação, a polia de reversão 630 fica fora da varredura: o cabo 634 é tomado na direção de 572 para 632, medida na Figura 14D da patente, como se a polia estivesse no infinito; numa geometria de teste, essa simplificação muda r em até 0,031 R20. A mola entra como mola linear, e o torque fica

- **R**, descrição redundante eliminada: Que a patente não informa rigidez nem comprimento livre está na seção 3.1.

### 3.7 Torque gravitacional

**E47**, parágrafo reescrito: 72 → 56 palavras

*Antes:*

> No exoesqueleto 1, o torque estático do peso do conjunto braço-exoesqueleto em relação ao pivô é calculado de forma independente da cadeia do cabo: não usa K, X<sub>pose</sub> nem h. O centro de massa (x<sub>cm</sub>, y<sub>cm</sub>), dado na pose de referência no referencial do desenho (Tabela 4), gira com o elo, e o desenho gira ainda α + 90° − θ<sub>off</sub> = −22,589° para alinhar sua vertical com a da configuração calibrada:

*Depois:*

> No exoesqueleto 1, o cálculo não usa K, X<sub>pose</sub> nem h: o centro de massa (x<sub>cm</sub>, y<sub>cm</sub>) do conjunto braço-exoesqueleto, dado na pose de referência no referencial do desenho (Tabela 4), gira com o elo, e o desenho gira ainda α + 90° − θ<sub>off</sub> = −22,589° para alinhar sua vertical com a da configuração calibrada:

- **R**, descrição redundante eliminada: “calculado de forma independente da cadeia do cabo” repetia a primeira frase da seção 3.7.
- **M**, conteúdo matemático preservado: Os parâmetros que não entram no cálculo, o referencial e o giro de −22,589° ficam.

### 3.8 Formulação pelo princípio dos trabalhos virtuais

**E48**, trecho substituído: 110 → 99 palavras

*Antes:*

> No exoesqueleto 3, o equilíbrio é escrito pelo trabalho virtual num giro δq, em radianos, em que o apoio de braço gira δΘ = −δq (Equação (7)). Realizam trabalho a tração do cabo 560, que atua em T, o peso do conjunto e o torque τ<sub>u</sub> do usuário. Com a primária presa ao chassi, o giro δq mudaria o vão S de m<sub>a</sub> δq; como o cabo 560 é inextensível e preso em A, a primária gira δθ<sub>p</sub> = −m<sub>a</sub> δq/R em relação ao chassi, e a mola estende-se de δx = −r δθ<sub>p</sub>. Os trabalhos virtuais da força do cabo 560 e da força da mola são iguais, e

*Depois:*

> No exoesqueleto 3, num giro δq, em radianos, o apoio de braço gira δΘ = −δq (Equação (7)), e a força elástica que realiza trabalho é a tração F<sub>a</sub> do cabo 560, aplicada em T (seção 3.4). Com a primária presa ao chassi, o giro δq mudaria o vão S de m<sub>a</sub> δq; como o cabo 560 é inextensível e preso em A, a primária gira δθ<sub>p</sub> = −m<sub>a</sub> δq/R em relação ao chassi, e a mola estende-se de δx = −r δθ<sub>p</sub>. Os trabalhos virtuais da força do cabo 560 e da força da mola são iguais, e

- **R**, descrição redundante eliminada: Que o equilíbrio é escrito pelo trabalho virtual e que o peso e τ<sub>u</sub> realizam trabalho está na primeira frase da seção 3.8, que vale para os três mecanismos.
- **M**, conteúdo matemático preservado: δΘ = −δq e o ponto de aplicação da força ficam; a dedução de δθ<sub>p</sub> e δx segue igual.

**E49**, trecho substituído: 68 → 78 palavras

*Antes:*

> A rotação das polias também sai do enrolamento. Com o cabo 560 inextensível, S + R w é constante, em que w é o arco enrolado de T a 561, e o giro absoluto das polias é φ − S/R, mais uma constante. O ponto 561 e o comprimento total do cabo só fixam essa constante, que vem do giro do came medido na Figura 14D (seção 4.1).

*Depois:*

> A rotação das polias também sai do enrolamento. Com o cabo 560 inextensível, S + R w é constante, em que w é o arco enrolado de T ao ponto 561, onde o cabo se prende à primária, e o giro absoluto das polias é φ − S/R, mais uma constante. O ponto 561 e o comprimento total do cabo só fixam essa constante, que vem do giro do came medido na Figura 14D da patente (seção 4.1).

- **T**, explicação técnica preservada e sintetizada: Acréscimo: o numeral 561 aparecia sem definição; que o cabo 560 se prende à primária vinha do parágrafo do caminho dos cabos (E17), e a chave da Figura 6 passou a trazer o 561.

### 3.9 Dados da patente e identificação dos parâmetros

**E50**, trecho substituído: 88 → 79 palavras

*Antes:*

> No exoesqueleto 2, as Figuras 16 e 17 da EP 3 504 033 B1 são apresentadas como representações exemplares das curvas de força que o dispositivo pode aplicar ao braço; o documento não informa se foram medidas ou calculadas, nem a configuração do dispositivo que as gerou. A abscissa é o ângulo de anteversão, com escala de 0° a 180° e grade a cada 20°. A ordenada não tem rótulo nem valores, apenas linhas de grade: há cinco divisões acima da linha de razão nula e uma abaixo.

*Depois:*

> No exoesqueleto 2, as Figuras 16 e 17 da EP 3 504 033 B1 são apresentadas como representações exemplares das curvas de força que o dispositivo pode aplicar ao braço; o documento não informa se foram medidas ou calculadas, nem a configuração do dispositivo que as gerou. A abscissa, a anteversão de 0° a 180°, tem grade a cada 20°, e a ordenada, sem rótulo nem valores, tem cinco divisões acima da linha de razão nula e uma abaixo.

- **N**, não reduzível: necessário à reprodução do modelo: A escala e as divisões da grade são necessárias para reproduzir a digitalização; só a redação foi condensada.

**E51**, trecho substituído: 44 → 36 palavras

*Antes:*

> As três curvas foram geradas com o mesmo atuador e pré-tensões diferentes; admite-se que a geometria e a rigidez sejam as mesmas nas três, hipótese testada pela coincidência dos fatores G<sub>i</sub> (seção 4.4). Com o elástico tracionado, a razão de cada curva i escreve-se

*Depois:*

> Admite-se que as três curvas, de pré-tensões diferentes, tenham a mesma geometria e a mesma rigidez, hipótese testada pela coincidência dos fatores G<sub>i</sub> (seção 4.4). Com o elástico tracionado, a razão de cada curva i escreve-se

- **R**, descrição redundante eliminada: Que as três curvas vêm de um único atuador, com pré-tensões diferentes, está no parágrafo “Segundo a patente, as três curvas…”, da mesma seção.
- **N**, não reduzível: necessário à reprodução do modelo: A hipótese de geometria e rigidez iguais e o teste pela coincidência dos fatores G<sub>i</sub> ficam.

### 3.10 Varredura paramétrica

**E52**, trecho substituído: 71 → 55 palavras

*Antes:*

> Em cada mecanismo, o parâmetro geométrico que pode ser pré-configurado durante o uso foi varrido, com os demais congelados. A varredura é um diagnóstico, e não uma otimização: nenhum parâmetro do modelo é substituído pelo resultado, e cada valor é testado por critérios de validade física que não usam a curva da patente. A Tabela 2 resume o parâmetro varrido, a faixa, as grandezas congeladas e os critérios de cada mecanismo.

*Depois:*

> Em cada mecanismo, o parâmetro geométrico que pode ser pré-configurado durante o uso foi varrido, com os demais congelados (Tabela 2). A varredura é um diagnóstico, e não uma otimização: nenhum parâmetro do modelo é substituído pelo resultado, e cada valor é testado por critérios de validade física que não usam a curva da patente.

- **R**, descrição redundante eliminada: A frase final repetia a legenda da Tabela 2.

**E53**, parágrafo reescrito: 74 → 91 palavras

*Antes:*

> No exoesqueleto 1, para separar o que a curva extraída informa sobre h do que a geometria impõe, h foi varrido de 8 a 60 mm, em passo de 0,005 mm, com o acréscimo dos valores exatos H<sub>CAL</sub> e H<sub>CAD</sub>, num total de 10.402 valores distintos, porque a cota do CAD, 34,785 mm, já pertence à malha. K permanece congelado em 174,68 em todos os valores de h e não é reidentificado por h.

*Depois:*

> No exoesqueleto 1, a varredura de h separa o que a curva extraída informa sobre h do que a geometria impõe. Na malha de h (Tabela 2), a cota do CAD, 34,785 mm, já é um dos nós, e por isso o acréscimo de H<sub>CAL</sub> e H<sub>CAD</sub> resulta em 10.402 valores distintos. K não é reidentificado em cada h, e a referência s<sub>0</sub>(h) da Equação (37) é recalculada para manter X<sub>pose</sub> e, com ela, a pré-tensão de montagem: essa escolha de modelagem isola o efeito de h do efeito da montagem.

- **F**, transferida para figura, legenda ou tabela: Faixa de 8 a 60 mm, passo de 0,005 mm, K = 174,68 e X<sub>pose</sub> = 37,383 mm: Tabela 2.
- **N**, não reduzível: necessário à reprodução do modelo: Objetivo da varredura, motivo de 10.402 valores, regra de recálculo de s<sub>0</sub>(h) e sua justificativa ficam; dois parágrafos viram um.

**E54**, parágrafo removido: 47 → 0 palavras

*Antes:*

> Ao variar h, a referência s<sub>0</sub>(h) da Equação (37) é recalculada de modo que a extensão da mola na pose permaneça X<sub>pose</sub> = 37,383 mm, preservando a pré-tensão de montagem. Essa ancoragem é uma escolha de modelagem, que isola o efeito de h do efeito da montagem.

*Depois:* parágrafo removido.

- **T**, explicação técnica preservada e sintetizada: Fundido em E53.

**E55**, parágrafo reescrito: 89 → 54 palavras

*Antes:*

> No exoesqueleto 2, o comprimento e<sub>c</sub>, do pivô ao pino do rasgo da alavanca, é a excentricidade do ponto de aplicação, um dos parâmetros de ajuste previstos na patente e objeto da Figura 17 da patente. A varredura manteve s<sub>0</sub> = 300,750 mm e K = 2,55 N/mm, isto é, o mesmo elástico, e variou apenas e<sub>c</sub>, de 20 a 50 mm em passo de 0,05 mm, com o acréscimo do valor do CAD, num total de 602 valores. As demais grandezas ficaram congeladas nos valores da Tabela 5.

*Depois:*

> No exoesqueleto 2, varreu-se e<sub>c</sub>, a distância do pivô ao pino do rasgo da alavanca, que é a excentricidade do ponto de aplicação, um dos parâmetros de ajuste previstos na patente e objeto da Figura 17 da patente; com s<sub>0</sub> e K congelados, o elástico é o mesmo em toda a varredura (Tabela 2).

- **F**, transferida para figura, legenda ou tabela: s<sub>0</sub> = 300,750 mm, K = 2,55 N/mm, faixa de 20 a 50 mm, passo de 0,05 mm, 602 valores e as demais grandezas da Tabela 5: Tabela 2.
- **N**, não reduzível: necessário à reprodução do modelo: A justificativa da escolha de e<sub>c</sub> e a consequência de congelar s<sub>0</sub> e K ficam.

**E56**, parágrafo reescrito: 138 → 104 palavras

*Antes:*

> No exoesqueleto 3, o giro do came em relação à primária pode ser pré-configurado na montagem e é a grandeza menos certa da cadeia, porque os dois desenhos discordam (seção 4.1), e é a que decide em que zona o cabo da mola sai em cada Θ; por isso, foi o parâmetro varrido. A varredura repetiu o ajuste da seção 3.9 com o came girado de −120° a +40° em relação ao desenho da Figura 14D, de grau em grau, com as demais grandezas nos valores da Tabela 7. Só valem os giros em que o cabo da mola sai do canal em toda a faixa do ajuste, entre as duas pontas do rebaixo onde fica a âncora 573. As marcas das zonas na Figura 16 da US 9.737.374 B2 não entram no ajuste e servem de conferência.

*Depois:*

> No exoesqueleto 3, varreu-se o giro do came em relação à primária, que pode ser pré-configurado na montagem, é a grandeza menos certa da cadeia, porque os dois desenhos discordam (seção 4.1), e decide em que zona o cabo da mola sai em cada Θ. Em cada giro, repetiu-se o ajuste da seção 3.9; só valem os giros em que o cabo da mola sai do canal em toda a faixa do ajuste, entre as duas pontas do rebaixo onde fica a âncora 573, e as marcas das zonas na Figura 16 da US 9.737.374 B2 não entram no ajuste e servem de conferência.

- **F**, transferida para figura, legenda ou tabela: Faixa de −120° a +40° em relação à Figura 14D da patente, passo de 1° e grandezas da Tabela 7: Tabela 2.
- **N**, não reduzível: necessário à reprodução do modelo: As três justificativas da escolha do parâmetro, o critério de validade e o papel das marcas das zonas ficam.

### 3.11 Verificações, ferramentas e delimitação

**E57**, trecho substituído: 60 → 45 palavras

*Antes:*

> No exoesqueleto 2, as verificações são asserções executadas a cada cálculo, com tolerância declarada, que o interrompem se alguma for violada. Além das equações de fechamento e do trabalho virtual, elas conferem a continuidade na troca de regime e o caso limite p = 0. A identificação pelo espaçamento entre as curvas é conferida pelo teste sintético da seção 3.9.

*Depois:*

> No exoesqueleto 2, as verificações são asserções executadas a cada cálculo, com tolerância declarada, que o interrompem se alguma for violada. Além das equações de fechamento e do trabalho virtual, elas conferem a continuidade na troca de regime e o caso limite p = 0.

- **R**, descrição redundante eliminada: O teste sintético da identificação está descrito na seção 3.9.

### 4.2 Dados extraídos das patentes

**E58**, trecho substituído: 102 → 85 palavras

*Antes:*

> No exoesqueleto 3, foram extraídos 106 pontos de cada curva da Figura 16 da US 9.737.374 B2, um por grau de Θ = −75° a 30°; a RM foi mantida em 101 deles, onde fecha com AASM + AWM com diferença de no máximo 0,94 unidade. A AASM tem máximo de 75,55 em Θ = 1° e fica acima de 95% dele de −20° a 9°, o trecho de sustentação quase constante que a patente atribui à Z11; ela vale 16,25 em −75° e 20,78 em 30°. A AWM é um cosseno puro, −78,22 cos Θ, e AASM/|AWM| vale 0,96 na horizontal.

*Depois:*

> No exoesqueleto 3, a RM foi mantida em 101 dos 106 pontos extraídos de cada curva, onde fecha com AASM + AWM com diferença de no máximo 0,94 unidade. A AASM tem máximo de 75,55 em Θ = 1° e fica acima de 95% dele de −20° a 9°, o trecho de sustentação quase constante que a patente atribui à Z11; ela vale 16,25 em −75° e 20,78 em 30°. A AWM é um cosseno puro, −78,22 cos Θ, e AASM/|AWM| vale 0,96 na horizontal.

- **R**, descrição redundante eliminada: A digitalização, um ponto por grau de Θ = −75° a 30°, está descrita na seção 3.9.
- **T**, explicação técnica preservada e sintetizada: Os resultados da extração ficam inteiros.

**E59**, trecho substituído: 138 → 95 palavras

*Antes:*

> A Figura 16 da US 9.737.374 B2, porém, não é só um traçado: cada curva tem 27 marcadores, de Θ = −74° a 30°, a cada 4°, e a linha entre eles apenas os liga. Os marcadores são os dados que a patente publica; seus valores foram lidos no mesmo traçado, e 76 dos 80 com leitura têm o símbolo encontrado na imagem junto ao valor lido, com desvio RMS de 0,36 unidade. Neles, a AWM é um cosseno de amplitude 78,11, contra 78,22 na curva grau a grau, e a RM é negativa em todos, de −1,48, em Θ = −14°, a −37,34, em Θ = 26°: a figura nunca mostra o peso do braço todo sustentado. Os 3 últimos marcadores ficam acima do limite de subida do modelo, Θ = 22,0°, e não entram nos ajustes.

*Depois:*

> Nos marcadores da Figura 16 da patente (seção 3.9), 76 dos 80 com leitura têm o símbolo encontrado na imagem junto ao valor lido, com desvio RMS de 0,36 unidade. Neles, a AWM é um cosseno de amplitude 78,11, contra 78,22 na curva grau a grau, e a RM é negativa em todos, de −1,48, em Θ = −14°, a −37,34, em Θ = 26°: a figura nunca mostra o peso do braço todo sustentado. Os 3 últimos marcadores ficam acima do limite de subida do modelo, Θ = 22,0°, e não entram nos ajustes.

- **R**, descrição redundante eliminada: Número e posição dos marcadores e o fato de serem os dados publicados estão na seção 3.9.
- **T**, explicação técnica preservada e sintetizada: Os resultados nos marcadores ficam inteiros.

### 4.7 Varredura paramétrica

**E60**, parágrafo removido: 45 → 0 palavras

*Antes:*

> Em cada mecanismo, foi varrido o parâmetro geométrico que pode ser pré-configurado durante o uso, com os demais congelados (seção 3.10): a posição h da ancoragem no exoesqueleto 1, o trecho e<sub>c</sub> da alavanca no exoesqueleto 2 e o giro do came no exoesqueleto 3.

*Depois:* parágrafo removido.

- **R**, descrição redundante eliminada: Repetia a seção 3.10 e a Tabela 2.

**E61**, estilo trocado: 100 → 100 palavras

> No exoesqueleto 1, a família de curvas para sete valores de h (Figura 21) não se abre de modo uniforme. Medido o espalhamento entre as curvas, máximo menos mínimo em cada θ\*, surgem dois nós, em θ\* = 68,03°, com espalhamento de 9,35 u.p., e em θ\* = 185,71°, com 0,18 u.p.; a abertura máxima, de 106,79 u.p., ocorre em θ\* = 130,38°. Os pontos extraídos próximos dos nós quase não carregam informação sobre h, e a capacidade de discriminar h concentra-se na faixa central, aproximadamente de θ\* = 100° a 160°, isto é, de 63° a 123° de elevação.

Estilo: Normal → Primeiro parágrafo.

- **T**, explicação técnica preservada e sintetizada: Passa a ser o primeiro parágrafo da seção 4.7.

**E62**, trecho substituído: 175 → 162 palavras

*Antes:*

> No exoesqueleto 3, o ajuste foi repetido com o came girado de −120° a +40° em relação ao desenho, de grau em grau (Figura 24a), e o cabo da mola sai do canal em toda a faixa entre −86° e +40°; abaixo de −86°, ele chegaria à ponta de baixo do rebaixo, e esses giros foram descartados. Nessa faixa, o melhor resultado com k e x<sub>0</sub> positivos ocorre com o came girado de −49°: R² = 0,953, RMSE de 0,63 N·m, k = 2,053 N/mm e x<sub>0</sub> = 121,2 mm (Figura 24b). Com esse giro, a Z11 do modelo vai de −22,7° a 2,4°, e a saída na Z12 ocorre de −53,2° a −51,2°: as duas ficam dentro das marcas da patente, que não entram no ajuste. O ajuste da mola e as marcas das zonas indicam o mesmo giro, o que sugere que a curva da patente corresponde a uma montagem diferente da desenhada nas Figuras 14C e 14D, com o came girado em relação à primária ou com a âncora em outra posição.

*Depois:*

> No exoesqueleto 3, o cabo da mola sai do canal em toda a faixa do ajuste para giros do came entre −86° e +40° (Figura 24a); abaixo de −86°, ele chegaria à ponta de baixo do rebaixo, e esses giros foram descartados. Nessa faixa, o melhor resultado com k e x<sub>0</sub> positivos ocorre com o came girado de −49°: R² = 0,953, RMSE de 0,63 N·m, k = 2,053 N/mm e x<sub>0</sub> = 121,2 mm (Figura 24b). Com esse giro, a Z11 do modelo vai de −22,7° a 2,4°, e a saída na Z12 ocorre de −53,2° a −51,2°: as duas ficam dentro das marcas da patente, que não entram no ajuste. O ajuste da mola e as marcas das zonas indicam o mesmo giro, o que sugere que a curva da patente corresponde a uma montagem diferente da desenhada nas Figuras 14C e 14D da patente, com o came girado em relação à primária ou com a âncora em outra posição.

- **R**, descrição redundante eliminada: Faixa e passo do giro estão na seção 3.10 e na Tabela 2.
- **T**, explicação técnica preservada e sintetizada: Os resultados ficam inteiros.

## Trechos examinados e mantidos

Os trechos abaixo foram lidos com o mesmo critério e não foram cortados, porque o corte apagaria um fato, uma justificativa ou um dado necessário à reprodução:

- **Seção 2.5, compatibilidade na EP 3 504 033 B1**: descreve componentes, mas como argumento (eixo da articulação fora do eixo de abdução, reação levada à pelve) e com citação.
- **Seção 2.6, histórico comercial**: liga cada produto à patente pela fonte citada e mantém a ressalva de que a ligação não foi conferida; reescrever “emprega um elemento elástico sobre um braço de alavanca” como “usa o mecanismo da EP” afirmaria mais do que as fontes.
- **Seção 3.9, parágrafo dos parâmetros não publicados do exoesqueleto 1**: repete o nome de cada parâmetro, mas é o ponto em que eles são identificados.
- **Seção 3.10, critérios de validade e montagens nos furos**: os cinco furos que acompanham o came de uma figura para a outra são a evidência de que pertencem ao came; o corte apagaria a justificativa da hipótese.
- **Seções 3.6 e 3.8 e o restante da 3.9**: deduções, condições de contorno, critérios de identificação e testes de robustez.
- **Seção 3.11, lista de hipóteses**: repete hipóteses de seções anteriores, mas é o resumo das hipóteses do modelo.

## Validação final

1. **Equações e definições.** As 64 equações (m:oMath) são idênticas byte a byte às da versão visual, na mesma ordem, e a numeração vai de (1) a (64). Toda variável cuja definição saiu de um parágrafo continua definida: u(x) na seção 3.3; s, R e C logo após a Equação (9); C<sub>1</sub>, C<sub>2</sub>, R e S pelas relações vetoriais da seção 3.4; θ<sub>b,pose</sub>, C<sub>3</sub> e β<sub>c</sub> no texto e na Tabela 5; p e H<sub>CAD</sub> na Nota da Figura 11 e na Tabela 3; o ponto 561 passou a ser definido na seção 3.8.
2. **Hipóteses e limitações.** Nenhuma foi eliminada. As que estavam em parágrafos editados: modelo plano (3.1), centro do ombro no pivô 584 e braço alinhado ao eixo maior (3.2 e 3.3), eixo da articulação 20 no centro do ombro e barra 18 fixa ao tronco, com o limite de validade das comparações angulares (3.3), cabo inextensível (3.5), par de polias sem atrito (3.5), mesma geometria e rigidez nas três curvas da EP (3.9), ausência de cotas, rigidez e comprimento livre na US 9.737.374 B2 (3.1), classificação das grandezas do CAD como “medidas em CAD” (3.1) e ressalva sobre a correspondência entre o IX Shoulder Air, o CAD e a patente (3.1). As seções 3.11 e 4.9 não foram alteradas.
3. **Figuras suficientes.** Cada descrição retirada tem destino indicado na lista acima: chave e Nota da Figura 6, Figura 7c, Notas das Figuras 11 e 12, legenda da imagem da Figura 13, Figura 3 e Tabelas 2, 3 e 5. As Figuras 6 e 7 foram redesenhadas para mostrar o que o texto deixou de narrar.
4. **Texto não telegráfico.** Os parágrafos novos mantêm frases completas e conectivos; não há listas novas no texto corrido. Nenhum parágrafo novo tem travessão ou meia-risca (conferido por programa).
5. **Leitura.** A seção 3.1 passou de seis para quatro parágrafos (−43,5% de palavras), sem a narração do caminho dos cabos; na seção 3.3, o exoesqueleto 2 passou de sete parágrafos de texto para três e o exoesqueleto 3 de quatro para dois; a seção 3.4 deixou de descrever em texto as sobreposições, que estão nas notas das figuras, e de repetir a tangência.
6. **Novo DOCX com formatação acadêmica.** O arquivo passa na validação de esquema do pacote do Word, comparado com a versão visual (1.779 → 1.767 parágrafos, as 12 remoções); as 53 legendas, as 32 imagens e as 73 tabelas estão presentes; o parágrafo que abre a seção 4.7 recebeu o estilo Primeiro parágrafo; listas de figuras e tabelas e sumário foram repaginados pela renderização (89 entradas, nenhuma alteração na segunda passagem). A versão com marcas também passa na validação e, com todas as marcas aceitas, tem o corpo idêntico ao da versão enxuta (1.507 parágrafos com texto).
7. **Documento anterior preservado.** A versão visual continua com o mesmo conteúdo (SHA-256 começando por 1f59d180), e o original `tcc/TCC_apenas_exo1.docx` não foi tocado.

## Ao abrir no Word

A renderização usada nas conferências é a do LibreOffice, que não desenha as equações deste documento (nem no original). Ao abrir o arquivo, o Word pergunta se deve atualizar os campos: é preciso aceitar, para que listas e sumário usem a paginação do próprio Word. Na versão com marcas, a troca das imagens das Figuras 6 e 7 não aparece como marca, porque o Word não registra troca de imagem como revisão; as imagens novas já estão nela. As listas de figuras e de tabelas e o sumário da versão com marcas estão com a paginação da versão visual: depois de aceitar as marcas, é preciso atualizar os campos outra vez.

