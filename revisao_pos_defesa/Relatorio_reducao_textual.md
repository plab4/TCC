# Relatório da redução textual: versão superenxuta

Segunda revisão editorial do TCC *Modelagem de mecanismos passivos*: redução do texto corrido dos capítulos 1 a 5, feita diretamente no DOCX.

## 1. Arquivos

| Papel | Arquivo |
|---|---|
| Entrada | `TCC_Modelagem_de_mecanismos_passivos_versao_enxuta.docx` (nesta pasta; SHA-256 `c7a4c227…9dabec`), não alterada |
| Saída | `TCC_Modelagem_de_mecanismos_passivos_versao_superenxuta.docx` (nesta pasta; SHA-256 `71e1d7b3…fd3701`) |
| Registro de cada edição | `scripts_superenxuta/log_superenxuto.json`: texto antes e depois, seção, tipo e justificativa |
| Código e instruções | `scripts_superenxuta/` e `scripts_superenxuta/LEIAME.md` |
| Contexto, na entrada, de cada número retirado | `scripts_superenxuta/sumidos_contexto.txt` |

O pedido indicava o arquivo `TCC_Modelagem_de_mecanismos_passivos_versao_enxuta(1).docx`, que não estava na sessão. Por isso a revisão partiu da versão enxuta deste repositório. O sufixo "(1)" costuma vir de um segundo download do mesmo arquivo, mas não houve como comparar os dois. Se o arquivo "(1)" tiver alterações posteriores à versão do repositório, elas não estão na versão superenxuta.

## 2. O que foi medido

**Texto corrido** é o conjunto dos parágrafos de texto (estilos Normal, Primeiro parágrafo e Item de lista) dos capítulos 1 a 5. As palavras são separadas por espaço. Ficam fora da contagem:
- os títulos;
- as legendas, fontes e notas de figuras e tabelas;
- o conteúdo das tabelas e as equações;
- os elementos pré-textuais e as referências.

As citações e os números dentro dos parágrafos entram na contagem principal. Para mostrar que a redução não veio deles, a seção 3.1 traz uma segunda contagem, sem citações (autor, ano) e sem os tokens que contêm algarismos. As contagens são de `metricas3.py` e `metrica_prosa.py`.

## 3. Resultado

### 3.1 Por capítulo

| Capítulo | Antes | Depois | Diferença | Redução |
|---|---:|---:|---:|---:|
| 1 Introdução | 869 | 609 | −260 | 29,9% |
| 2 Fundamentação teórica | 1.938 | 1.441 | −497 | 25,6% |
| 3 Materiais e métodos | 7.582 | 6.203 | −1.379 | 18,2% |
| 4 Resultados e discussão | 6.834 | 4.523 | −2.311 | 33,8% |
| 5 Conclusão | 985 | 708 | −277 | 28,1% |
| **Total** | **18.208** | **13.484** | **−4.724** | **25,9%** |

Sem as citações e sem os tokens com algarismos:

| Capítulo | Antes | Depois | Redução |
|---|---:|---:|---:|
| 1 | 800 | 546 | 31,8% |
| 2 | 1.763 | 1.295 | 26,5% |
| 3 | 7.114 | 5.788 | 18,6% |
| 4 | 5.984 | 3.957 | 33,9% |
| 5 | 924 | 668 | 27,7% |
| **Total** | **16.585** | **12.254** | **26,1%** |

Demais elementos:

| Elemento | Antes | Depois | Observação |
|---|---:|---:|---|
| Legendas | 1.102 | 1.121 | inclui a legenda da Tabela 1, nova, e a qualificação de figuras de patente |
| Notas de figuras e tabelas | 1.567 | 1.430 | −8,7% |
| Fontes de figuras e tabelas | 603 | 607 | |
| Páginas, na renderização do LibreOffice | 94 | 83 | −11 páginas |

O trabalho foi feito em três etapas:

| Etapa | Edições | Texto corrido | Redução acumulada | Páginas |
|---|---:|---:|---:|---:|
| Entrada | | 18.208 | | 94 |
| 1. Redação | 239 | 15.760 | 13,4% | 89 |
| 2. Aperto | 129 | 14.925 | 18,0% | 86 |
| 3. Segundo aperto | 112 | 13.484 | 25,9% | 83 |

### 3.2 Por seção

**Capítulo 2.** As seções passaram de 10 para 6, por isso a comparação é por grupo de origem.

| Seção nova | Origem | Antes | Depois | Redução |
|---|---|---:|---:|---:|
| 2.1 Carga do ombro e exoesqueletos de membro superior | antigas 2.1 e 2.2 | | 358 | |
| 2.2 Balanceamento estático e perfil de torque | antigas 2.3, 2.4 e 2.7 | | 306 | |
| 2.3 Arquiteturas passivas de apoio ao ombro | antiga 2.6, com as descrições de mecanismo das antigas 2.3 e 2.7 | | 375 | |
| 2.1 a 2.3 juntas | antigas 2.1 a 2.4, 2.6 e 2.7 | 1.407 | 1.039 | 26,2% |
| 2.4 Compatibilidade cinemática e forças de interface | antiga 2.5 | 203 | 168 | 17,2% |
| 2.5 Parâmetros inerciais e identificação a partir de curvas publicadas | antigas 2.8 e 2.9 | 274 | 188 | 31,4% |
| 2.6 Lacuna | antiga 2.10 | 54 | 46 | 14,8% |

**Capítulo 3**

| Seção | Antes | Depois | Redução |
|---|---:|---:|---:|
| Abertura | 152 | 97 | 36,2% |
| 3.1 Reconstrução geométrica em CAD | 357 | 285 | 20,2% |
| 3.2 Parâmetros inerciais e transporte ao eixo | 223 | 165 | 26,0% |
| 3.3 Referenciais e convenções angulares e de sinal | 647 | 355 | 45,1% |
| 3.4 Fechamento do circuito vetorial e braço de momento | 1.141 | 1.007 | 11,7% |
| 3.5 Caminho do elemento elástico, lei da mola e torque | 787 | 690 | 12,3% |
| 3.6 Ponto morto e faixa sem torque | 373 | 345 | 7,5% |
| 3.7 Torque gravitacional | 289 | 258 | 10,7% |
| 3.8 Formulação pelo princípio dos trabalhos virtuais | 1.023 | 897 | 12,3% |
| 3.9 Dados da patente e identificação dos parâmetros | 1.643 | 1.371 | 16,6% |
| 3.10 Varredura paramétrica | 607 | 455 | 25,0% |
| 3.11 Verificações, ferramentas e delimitação | 340 | 278 | 18,2% |

**Capítulo 4**

| Seção | Antes | Depois | Redução |
|---|---:|---:|---:|
| Abertura | 123 | 25 | 79,7% |
| 4.1 Geometria reconstruída e propriedades de massa | 657 | 368 | 44,0% |
| 4.2 Dados extraídos das patentes | 439 | 305 | 30,5% |
| 4.3 Verificação da cadeia de cálculo | 288 | 198 | 31,3% |
| 4.4 Parâmetros do modelo e identificação | 711 | 501 | 29,5% |
| 4.5 Qualidade do ajuste às curvas das patentes | 791 | 476 | 39,8% |
| 4.6 Comportamento do elemento elástico e do mecanismo | 817 | 472 | 42,2% |
| 4.7 Varredura paramétrica | 1.278 | 900 | 29,6% |
| 4.8 Confronto com o torque gravitacional | 1.459 | 1.040 | 28,7% |
| 4.9 Limitações dos resultados | 271 | 238 | 12,2% |

## 4. Como a revisão foi feita

As edições foram aplicadas no XML do DOCX, parágrafo a parágrafo:
- o parágrafo reescrito mantém suas propriedades de parágrafo (estilo, recuo e espaçamento), e o texto novo leva itálico, negrito, subscrito e sobrescrito por marcação, que o script converte em formatação;
- o script recusa reescrever um parágrafo com formatação de caractere fora desse conjunto e recusa reescrever ou excluir um parágrafo com equação, imagem, campo, marcador, hiperlink ou nota;
- as trocas pontuais em parágrafos com campo, como as legendas, mudam só o texto, sem refazer a formatação.

O que não foi tocado:
- as equações;
- as imagens;
- as tabelas, com três exceções: a Tabela 1, nova; a qualificação de figuras de patente em 8 células; e a renumeração de 2 remissões dentro da Tabela 3 ("demais grandezas da Tabela 6" e "grandezas da Tabela 8").

Cada edição tem identificador, seção, tipo, texto antes e depois e justificativa no registro. Nas etapas 1 e 2, cada justificativa traz uma classe:
- C: corte de texto redundante ou genérico;
- F: descrição que a figura, a tabela ou a equação já mostra;
- U: fusão de parágrafos ou seções com conteúdo sobreposto;
- M: conteúdo matemático ou numérico preservado;
- N: trecho mantido por ser necessário à reprodução ou à interpretação;
- Q: correção de remissão.

Na primeira etapa, o campo `secao` do registro segue a numeração de seções da entrada (2.1 a 2.10), e as remissões a tabelas nas notas seguem a numeração de tabelas da entrada, anterior à Tabela 1 nova: some 1 para chegar à da saída. Na segunda e na terceira etapas, tudo segue a numeração da saída.

O que cada etapa fez:
1. **Redação**: 239 edições (174 reescritas, 35 exclusões, 20 trocas pontuais, 6 títulos renomeados e 4 excluídos).
   - O capítulo 2 foi reorganizado.
   - Os objetivos foram agrupados por etapa.
   - As convenções da seção 3.3 passaram para uma tabela nova, a Tabela 1, e os capítulos 4 e 5 foram reescritos.
   - Com a Tabela 1, as tabelas seguintes foram renumeradas (+1): 48 remissões renumeradas e 4 remissões novas à Tabela 1.
2. **Aperto**: 129 edições (123 reescritas e 6 exclusões).
   - Repetições entre seções, frases de transição e conectivos.
3. **Segundo aperto**: 112 edições (105 reescritas e 7 exclusões).
   - Valores que repetiam tabelas.
   - Narração de pontos de curva, cruzamentos e variações secundárias de varredura no capítulo 4.
   - Fusão de parágrafos sobre o mesmo resultado.

A economia de cada etapa foi medida antes da montagem do documento (`medir_etapa.py`).

## 5. Principais cortes

### Capítulo 1 (−29,9%)

- Três pares de parágrafos viraram um parágrafo cada:
  - o contexto ocupacional e os dados de afastamento;
  - os exoesqueletos passivos e o argumento do perfil de torque;
  - o problema, a proposta e a contribuição.
- A descrição do funcionamento de cada mecanismo saiu da introdução. Ela está na seção 2.3 e nas Figuras 1 e 4 a 7.
- Os nove objetivos específicos foram reunidos em quatro, um por etapa:
  - reconstrução e composição inercial;
  - cinemática de circuito fechado;
  - identificação dos parâmetros;
  - confronto com o torque gravitacional e com a curva publicada.

### Capítulo 2 (−25,6%)

- As seções passaram de 10 para 6 (seção 3.2 deste relatório).
- Cada arquitetura é descrita uma vez, na seção 2.3. As descrições de mecanismo que estavam nas antigas 2.3 e 2.7 e na introdução foram para lá.
- Os resultados de Kim et al. (2018a; 2018b) saíram da seção das arquiteturas e foram para a 2.1, junto da revisão de Moeller et al. (2022). A meta-análise de Bär et al. (2021) ficou citada só no capítulo 1.
- A lacuna ficou num parágrafo de formulação direta (seção 2.6).
- Saíram frases de abertura genéricas e definições repetidas entre seções. Todas as referências continuam citadas; as poucas citações repetidas que saíram estão listadas na seção 7.

### Capítulo 3 (−18,2%)

- As convenções angulares e de sinal dos três modelos foram para a Tabela 1, nova. A tabela traz:
  - origem e referencial;
  - variável q e abscissa da curva da patente;
  - elevação e pose do CAD;
  - faixa analisada, sentido positivo do torque e hipótese de giro.
- A seção 3.3 caiu de 647 para 355 palavras e guarda:
  - as relações que levam às Equações (2) a (7);
  - as hipóteses que a tabela não comporta: o giro do apoio do braço igualado à anteversão no exoesqueleto 2 e a defasagem de 26,741° no exoesqueleto 3.
- Saiu a identificação dos pontos O, A, T e D do exoesqueleto 1, que a nota da Figura 11 já traz.
- Saiu o que repetia as Tabelas 2 e 3:
  - curva de referência e número de pontos do exoesqueleto 1;
  - malha da varredura de h, com 10.402 valores;
  - grandezas congeladas na varredura de e<sub>c</sub>;
  - faixa da digitalização da Figura 16 da US 9.737.374 B2;
  - número de equações do sistema do espaçamento (234).
- Saiu a contagem das linhas da grade da Figura 16 da EP 3 504 033 B1, visível na Figura 8b.
- As descrições de verificações e ferramentas (seção 3.11) foram condensadas. Ficaram as tolerâncias, os passos, os pontos de cálculo e os scripts.

### Capítulo 4 (−33,8%)

- **Narração de curvas e varreduras que a figura citada mostra**:
  - máximos, patamares e pontos finais das curvas da Figura 16 da EP 3 504 033 B1;
  - valores da AASM e da RM em unidades da figura;
  - amplitudes do espalhamento nos nós da família de curvas de h;
  - nós do espalhamento de τ/K;
  - limites dos trechos de resíduo e ângulos dos extremos das frações do peso;
  - pontos intermediários da razão entre o fator G e a forma do modelo;
  - faixas de r/ρ por zona do came.

  Os valores estão na seção 6.
- **Valores repetidos de tabelas**:
  - faixa de elevação dos pontos (Tabela 1);
  - maior valor extraído e seu θ* (Tabela 16);
  - máximo da AASM em N·m (Tabela 17);
  - giros das nove montagens, posição do máximo de cada uma, R² das montagens horárias e k da montagem de +1 furo (Tabela 21);
  - picos gravitacional e do cabo (Tabela 23);
  - H<sub>CAD</sub> (Tabelas 3 e 4);
  - razão de 1,0095 entre extensão máxima e comprimento livre (Tabela 18).
- **Fusões de parágrafos sobre o mesmo resultado**, na terceira etapa (as duas primeiras fizeram outras, listadas no registro):
  - 4.1: elemento 8 e teorema de Steiner no exoesqueleto 2; pose do CAD e came no exoesqueleto 3;
  - 4.2: curvas e marcadores do exoesqueleto 3;
  - 4.5: ajuste e ressalvas do exoesqueleto 1; posição das zonas do exoesqueleto 3;
  - 4.8: forma normalizada e pico do exoesqueleto 1;
  - 4.9: limitações do exoesqueleto 3 e de escopo.
- A abertura do capítulo passou de 123 para 25 palavras.

### Capítulo 5 (−28,1%)

A conclusão ficou nesta ordem:
1. síntese do método;
2. um parágrafo por exoesqueleto, que responde aos objetivos;
3. comparação entre os três;
4. limitações fundamentais;
5. trabalhos futuros.

Saíram da conclusão três valores que o capítulo 4 traz: k = 0,492 N/mm (Tabelas 14 e 15), os três s<sub>0</sub> (seção 4.4 e Tabela 23) e a distância de cerca de 283 mm do pivô ao ponto de tangência (Tabela 18). A comparação entre os três remete à Figura 31 e à Tabela 23.

## 6. Valores numéricos que saíram do texto

Todos os números dos capítulos 1 a 5 (texto, tabelas e notas) foram comparados entre as duas versões.

A saída só tem um número que não está na entrada: 98, que é a razão 0,98 da entrada escrita como 98% (seção 4.8). Nenhum valor novo foi criado.

Setenta e quatro números distintos da entrada não aparecem mais nos capítulos 1 a 5. O trecho da entrada em que cada um aparecia está em `scripts_superenxuta/sumidos_contexto.txt`. Eles se dividem em cinco grupos:

**a) Continuam no documento, numa tabela, com mais casas decimais, ou em outra forma (19)**

| Valor retirado | Onde está |
|---|---|
| 0,796 kg; 0,564 kg; 0,105 kg | Tabela 9: 0,7962; 0,5636; 0,1046 kg |
| 0,0006 mm (fechamento do exoesqueleto 3) | Tabela 11: 5,9 × 10⁻⁴ mm |
| 78,291 mm (b recalculado) | Tabela 8 (b = 78,292 mm) e Tabela 11 (resíduo de 4,6 × 10⁻⁴ mm) |
| 0,6 e 0,3 mm (ponto A contra o desenho) | Tabela 11: 0,63 e 0,33 mm |
| 12,0 e 54,5 mm (extensão); 54,0 mm (comprimento livre); 1,01 | Tabela 18: 12,044 a 54,479 mm; 53,967 mm; 1,0095 |
| 192,5° (ponto morto) | Tabela 18: 192,532° |
| 283 mm | Tabela 18: 282,503 a 284,363 mm |
| 30,0° (extremo da elevação coberta pelos pontos) e 150,1° (amplitude da faixa) | Tabela 1: elevação de 30° a 180,1°; a amplitude é a diferença |
| 0,31; 0,98; 0,96 | seção 4.8, como 31%, 98% e 96% |
| 78,22 | seção 4.2, como −78,22 cos Θ |

**b) Deriváveis de valores mantidos (7)**

| Valor retirado | Como se obtém |
|---|---|
| 0,309480; 0,310876; 0,320911; 0,321116 kg·m² | parcelas M d² do teorema de Steiner: cada uma é I<sub>O</sub> − I<sub>cm</sub> nas Tabelas 5, 7 e 9 (a primeira sai como 0,309479, pelo arredondamento na sexta casa); o texto mantém que as composições satisfazem o teorema |
| 10,40 e 8,79 mm | diferenças entre os três s<sub>0</sub> dados na seção 4.4 |
| q* = 87,1° | θ<sub>el</sub> = 24,549° somado à defasagem constante entre q e θ<sub>el</sub> (Tabela 22) |

**c) Narração de curvas, cruzamentos e variações secundárias de varredura, visíveis nas figuras citadas (37)**

| Valores retirados | Figura | O que ficou no texto |
|---|---|---|
| −0,0067 e −0,0134 (início das curvas); 1,0777 entre 81,87° e 96,99°; 4,6319 em 170,28°; patamar de 1,37 a 1,40; 2,4432 em 169,80° | 8b | número de pontos, cruzamentos de zero e fim da curva pontilhada |
| 75,55 (máximo da AASM); 16,25 e 20,78 (AASM nas pontas); −1,48 e −37,34 (RM nos marcadores) | 8c | ângulo do máximo, a AWM e o sinal da RM; o máximo em N·m está na Tabela 17, e a RM em N·m (0,20 a 5,04), na seção 4.8 |
| 9,35, 0,18 e 106,79 u.p. (espalhamento nos nós e no máximo) | 21 | ângulos dos nós e do máximo |
| 22,4° e 144,0° (nós de τ/K) e 73,5° (máximo) | 23a | cruzamento das curvas extremas perto de 144° |
| −38° e −34° (trechos de resíduo) | 19b | os três trechos e sua interpretação |
| −58°, −42° e −6° (extremos das frações); −0,255 em Θ = −50° | 29 e 30 | frações, médias e maior diferença |
| 0,79 em 60° e 1,34 em 120° | 15b | extremos 0,26 e 2,94 |
| r/ρ de 0,999 a 1,000, de 0,894 a 0,974 e de 0,670 a 1,000 | 14b | consequência: até 12% na Z11 e 49% na Z12 |
| limiar de 10 vezes o RMSE mínimo, em h = 17,570 e 27,900 mm | 22 | mínimo, limiar do dobro e faixa a 1% |

**d) Valores secundários retirados (7)**

| Valor retirado | Motivo | O que ficou |
|---|---|---|
| 81,840 u.p. | média dos 29 valores extraídos, não usada adiante | |
| 158 N e 114 N | força da mola nas pontas da faixa do ajuste | 159 N na pose e 113 N no limite de subida (seção 4.6) |
| 147 e 168 N | subfaixas da força na pose | união, de 144 a 170 N |
| 375,9 mm | s no contato com o elemento 78 | ângulo de contato, 24,549° |
| 10,38 N·m | parcela do membro no peso, na pose da Figura 14C da patente | total de 11,25 N·m e fração de 84% |

**e) Numeração antiga de seções (4)**: 2.7, 2.8, 2.9 e 2.10, que deixaram de existir com a reorganização do capítulo 2. O 2.9 aparecia também numa remissão da antiga seção 2.6, numa frase excluída (edição p046) cujo conteúdo, a falta de escala física nas curvas publicadas, está na seção 2.5 e na legenda da Figura 8.

Esta lista só registra números que sumiram dos capítulos 1 a 5. Um valor que saiu de um parágrafo mas continua em outro lugar não aparece aqui. Para esses casos, a justificativa de cada edição no registro diz onde o valor ficou.

## 7. Informação técnica preservada deliberadamente

- **Formulação**: as 64 equações, intactas. Ficaram também todos os parágrafos que as introduzem e definem seus símbolos.
- **Fechamento do circuito**:
  - Equações (9) a (13) no exoesqueleto 1;
  - regimes I e II e detecção do contato pelo sinal de κ no exoesqueleto 2;
  - Equações (29) a (31) e caminho inverso no exoesqueleto 3;
  - condições de existência da tangente: ρ > R e |d| > R.
- **Relações angulares**: Equações (2) a (7), agora com a Tabela 1.
- **Braços de momento e transmissões**:
  - Equações (18), (33) e (40);
  - equilíbrio do par de polias, F<sub>a</sub> R = F<sub>s</sub> r;
  - raio efetivo como função suporte da envoltória convexa do canal;
  - transmissão τ/F<sub>s</sub> = (r/R) C<sub>1</sub> sin(γ − θ).
- **Leis de força**:
  - mola do exoesqueleto 1, com X<sub>pose</sub> e L<sub>livre</sub>;
  - δ = max(s − s<sub>0</sub>, 0) e F = K δ no exoesqueleto 2;
  - mola linear com x<sub>0</sub> e Δx no exoesqueleto 3.
- **Trabalhos virtuais**: a dedução da seção 3.8 nos três mecanismos, Equações (52) a (57), com:
  - as duas vias de cálculo e a independência de K, X<sub>pose</sub> e s<sub>0</sub>;
  - a continuidade do torque na troca de regime;
  - a rotação das polias pelo enrolamento.
- **Verificações**:
  - resíduos das Tabelas 10 e 11;
  - resíduos das três formulações do caminho do cabo (1,7129, 3,4258 e 4,7 × 10⁻⁸ mm/rad);
  - descrição das verificações automáticas da seção 3.11.
- **Critérios de identificação e de varredura**:
  - K em forma fechada e passo de 0,001 mm na reidentificação de X<sub>pose</sub>;
  - faixa 20° < θ<sub>el</sub> < 165° e sua justificativa;
  - ponderação por r<sub>i</sub> + r<sub>j</sub>;
  - testes de robustez com 500 sorteios e teste sintético;
  - critérios de tração, fechamento e trabalho virtual (10⁻⁶ mm/rad);
  - saída do cabo do canal entre as pontas do rebaixo da âncora 573.
- **Distinção entre medido em CAD, identificado, adotado e hipotético**:
  - "medidas em CAD" na seção 3.1;
  - H<sub>CAD</sub> contra H<sub>CAL</sub>;
  - K<sub>40</sub> como hipótese de projeto, com a ressalva sobre a alegação comercial;
  - coluna de origem das Tabelas 4, 8 e 12 a 14 e linha da escala do torque na Tabela 2.
- **Resultados quantitativos decisivos**:
  - parâmetros identificados (Tabelas 12 a 15), R² e RMSE;
  - ângulos de pico e torque máximo;
  - limites de validade: h ≤ 32,886 mm, e<sub>c</sub> ≤ 42,20 mm, limite de subida em Θ = 22,0° e extrapolação abaixo de Θ = −75°;
  - condições de tração;
  - confronto com o torque do peso: frações de 84%, 89%, 77%, 79% e 80% e picos 8,0° acima, 10,7° abaixo e 1,6° acima.
- **Resultados negativos e limitações**:
  - a formulação sem o arco, rejeitada apesar do menor RMSE;
  - a curva da patente, que não determina h de forma independente de K e X<sub>pose</sub>;
  - a cota do CAD que viola a tração;
  - a forma da Figura 16 da EP 3 504 033 B1 não reproduzida (R² negativos);
  - K não identificável;
  - k e x<sub>0</sub> não separáveis;
  - a montagem de +1 furo com k negativo nos marcadores;
  - a escala de Okabe, Brittes e Brito (2026), que excederia o peso;
  - todas as limitações da seção 4.9.
- **Referências**: as 38 entradas, idênticas, todas citadas nos capítulos 1 a 5. A contagem de citações por referência caiu em quatro casos, sempre com a referência ainda citada:
  - Bär et al. (2021), de 2 para 1: a meta-análise ficou citada só no capítulo 1 (edição p041);
  - Mizera et al. (2023), de 11 para 10, e van Engelhoven e Kazerooni (2018), de 7 para 6: a reunião das descrições das arquiteturas na seção 2.3 eliminou uma citação repetida de cada patente;
  - Brent (1973), de 2 para 1, só porque "método de Brent (Brent, 1973)" passou a "método de Brent (1973)".

  A suitX passou de 2 para 3 citações reconhecidas pela conferência, com a correção da data (seção 9).

## 8. Onde a redução não foi possível ou foi menor

- **Seções 3.4 a 3.8** (de −7,5% a −12,3%). Quase todo parágrafo dessas seções faz uma destas coisas:
  - introduz uma equação ou define seus símbolos;
  - enuncia uma condição de existência, como ρ > R, |d| > R ou κ ≥ 0;
  - é um passo da dedução pelos trabalhos virtuais.

  Cortá-los deixaria equações sem definição ou deduções incompletas. Por isso o capítulo 3 ficou em −18,2%.
- **Seção 3.9** (−16,6%). Reúne o procedimento, os dados, as restrições e os critérios de aceitação da identificação e os testes de robustez, que o pedido mandava manter.
- **Seção 4.9** (−12,2%). Todas as limitações ficaram. Saíram só a distância de 0,5° entre o ponto morto e a zona neutra da patente, que está na seção 4.4, e a frase de que os resultados valem para o membro de referência num modelo plano, que está na seção 3.11 e no capítulo 5. O resto foi condensado em listas corridas.
- **Capítulo 2**. Cita 30 das 38 referências, que tinham de continuar citadas; o texto em volta das citações só pôde ser condensado.
- **Notas de figuras** (−8,7%). Ficaram os símbolos, as unidades e as convenções. As notas das Figuras 11 e 12 guardam ainda os resultados da sobreposição do modelo aos desenhos, que são verificações.
- **Tabelas e equações**. Não foram reduzidas, por instrução do pedido.

## 9. Correções feitas durante a revisão

- 26 edições acrescentaram a qualificação "da patente", ou o número da patente, a remissões a figuras de patente; 8 delas em células de tabela. A verificação final não encontrou remissão sem qualificação.
- A citação da suitX na seção 4.9 trazia [2026] e passou a [202-], como na lista de referências.
- A nota da Figura 1 remetia à antiga seção 2.6 e passou a remeter à 2.3.
- Com a inserção da Tabela 1, 48 remissões a tabelas foram renumeradas.
- O gerador de identificadores repetia nomes `_Toc` já existentes nas legendas novas e não evitava os identificadores de parágrafo (`w14:paraId`) já usados. Agora ele parte do maior `_Toc` do documento e evita os identificadores existentes; a saída não tem marcador nem `paraId` repetido (seção 10).

## 10. Verificações executadas e resultados

A saída de `verificar3.py` está em `scripts_superenxuta/verificacao3.txt`.

| Conferência | Resultado |
|---|---|
| Equações | 64 `m:oMath`, sequência idêntica byte a byte à da entrada; números (1) a (64) contínuos e iguais aos da entrada |
| Figuras | 31 legendas com campo SEQ, numeração contínua, 31 entradas na lista; todas citadas no texto, sempre antes da legenda, e nenhuma remissão a figura inexistente |
| Tabelas | 23 legendas (as 22 da entrada e a Tabela 1), numeração contínua, 23 entradas na lista; todas citadas antes da legenda, e nenhuma remissão a tabela inexistente |
| Remissões a equações e seções | nenhuma a equação inexistente; nenhuma a seção inexistente (26 títulos numerados) |
| Referências | 38 entradas, idênticas às da entrada; todas citadas nos capítulos 1 a 5, conferidas por autor e ano; contagem de citações na seção 7 |
| Travessões e meias-riscas | nenhum em parágrafo dos capítulos 1 a 5 fora das legendas; a meia-risca que separa número e título nas legendas é a convenção do documento |
| Figuras de patente | `checar_patentes.py` sem ocorrência |
| Números | um único número novo (98, a razão 0,98 escrita em porcentagem); 74 retirados, listados na seção 6 |
| Imagens e tabelas | 32 imagens nas duas versões; 73 tabelas no XML da entrada e 74 na saída (a Tabela 1, nova) |
| Estilos | o primeiro parágrafo depois de cada um dos 31 títulos dos capítulos 1 a 5 tem o estilo Primeiro parágrafo; 21 parágrafos vazios no corpo (6 deles com quebra de seção) e 15 em células de tabela, os mesmos números nas duas versões |
| Identificadores | 86 marcadores, sem nome nem número repetido; 1.764 `w14:paraId`, sem repetição |
| Esquema XML | `validate.py` da skill de DOCX, com a entrada como original: todas as validações passaram |
| Sumário e listas | repaginados pela renderização do LibreOffice até uma passagem sem alteração (86 entradas: 32 no sumário, 31 na lista de figuras e 23 na de tabelas); `updateFields` ativo, de modo que o Word oferece a atualização dos campos ao abrir |
| Inspeção visual | sumário, início do capítulo 2, seção 2.6, Tabela 1, parágrafos fundidos em 4.1, 4.2, 4.5, 4.8 e 4.9 e capítulo 5 (páginas 11, 15, 23, 27, 51, 52, 58, 69, 77 e 78 do PDF) |

Limites dessas verificações:
- **Equações**: o LibreOffice não desenha as equações deste documento, nem na entrada. Elas foram conferidas pelo XML, não pela imagem.
- **Paginação**: os números de página vêm do LibreOffice e podem mudar no Word. Ao abrir, aceite a atualização dos campos e confira o sumário e as listas.
- **Números**: a comparação é por cadeia de caracteres. Um valor que mudou de forma (0,98 para 98%) aparece como novo. E um valor retirado cuja grafia coincide com a de outra grandeza que ficou não aparece como retirado: é o caso de 0,86 N·m, parcela do apoio no peso na pose da Figura 14C da patente, retirada na edição b4.8l, cuja grafia coincide com a de um RMSE da Tabela 15.
- **Sentido**: a equivalência de sentido entre o texto antes e depois de cada edição foi conferida na leitura, ao escrever cada edição, e não por ferramenta. O registro traz os dois textos de cada edição para conferência.

## 11. Como reproduzir

Veja `scripts_superenxuta/LEIAME.md`.
