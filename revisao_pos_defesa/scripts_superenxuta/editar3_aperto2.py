"""Terceira etapa da versão superenxuta: segundo aperto do texto corrido dos capítulos 2 a 5.

Roda depois da segunda etapa (editar3_aperto), sobre o texto que ela produziu e já com a numeração final
das tabelas. Critérios, além dos da segunda etapa:
- sai do texto o valor que está numa tabela ou figura citada no mesmo trecho, ou repetido em outra seção;
- no capítulo 4, sai a narração de pontos de curva, cruzamentos e variações secundárias de varredura que a
  figura citada mostra (pedido do item 3, capítulo 4, da solicitação); ficam os valores decisivos
  (parâmetros identificados, R², RMSE, picos, limites de validade, tração e frações do peso);
- no capítulo 3, sai a descrição de pontos e componentes já identificados na nota da figura do circuito
  e o que repete a Tabela 1 (convenções), a Tabela 2 (dados e parâmetros) ou a Tabela 3 (varredura);
- nenhuma equação, citação, hipótese, origem de parâmetro, critério ou limitação é retirado.
Cada edição traz a justificativa; os valores retirados do texto estão listados no relatório.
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
    R("b2.1a", "2.1", "Com os braços elevados, o sistema musculoesquelético",
      "Com os braços elevados, os flexores e abdutores do ombro sustentam torques articulares intensos "
      "(Moeller et al., 2022; Perry; Rosen; Burns, 2007), o que induz fadiga precoce, eleva o risco de distúrbios "
      "osteomusculares relacionados ao trabalho e, com as mãos acima da linha dos ombros, intensifica a compressão "
      "subacromial sobre os tendões do manguito rotador. Em condição estática ou semiestática, o momento "
      "gravitacional sobre o membro superior é proporcional ao seno da elevação θ (Figura 2), com pico a 90°, "
      "quando o segmento fica perpendicular à gravidade (Grazi et al., 2020; Palazzi et al., 2022).",
      "Mesmo conteúdo e citações em frase única sobre a carga muscular.")
    R("b2.1b", "2.1", "Impulsionados por avanços em robótica",
      "Os exoesqueletos de membro superior (Gull; Bai; Bak, 2020) servem à reabilitação de sequelas neurológicas "
      "(Barsotti et al., 2015; Bouteraa; Ben Abdallah, 2016; Zeiaee et al., 2017) e à redução da sobrecarga física "
      "no trabalho (Moeller et al., 2022; Spada et al., 2017). Quanto à fonte de energia (Figura 3), são ativos "
      "(Perry; Rosen; Burns, 2007; Rahman et al., 2015), passivos ou semipassivos (Grazi et al., 2020), e, no apoio "
      "ocupacional ao ombro, predominam os passivos (Reyes et al., 2023). Nos ativos, o desempenho depende da "
      "estimativa da intenção de movimento, por unidades inerciais (Atia et al., 2018) ou por sua fusão com "
      "eletromiografia e rastreadores de realidade virtual (Obukhov et al., 2025); nos passivos, a assistência é "
      "fixada no projeto do mecanismo, o que dá ao modelo preditivo um peso maior que num sistema controlado.",
      "Classificação mantida com todas as citações; sai a frase histórica sobre avanços em robótica.")
    R("b2.1c", "2.1", "Os efeitos têm direção consistente",
      "Os efeitos têm direção consistente, mas magnitude variável: na revisão de Moeller et al. (2022), a "
      "atividade de deltoide e trapézio cai na maioria dos 35 estudos, com efeitos indesejados quando o ajuste do "
      "dispositivo não corresponde à tarefa, e Kim et al. (2018a) relatam redução de até 45% no pico de atividade "
      "muscular do ombro em tarefas simuladas de furar e montar acima da cabeça, com menor tempo de execução e mais "
      "erros, além de efeitos não previstos sobre a cinemática do ombro, o equilíbrio postural e a carga na coluna "
      "(Kim et al., 2018b). O benefício parece depender menos da magnitude do torque que de sua distribuição "
      "angular, e o requisito de projeto passa a ser uma curva τ(θ), e não um torque máximo isolado.",
      "Valores (35 estudos, 45%) e citações mantidos; conectivos condensados.")
    R("b2.2a", "2.2", "A compensação de gravidade é problema clássico",
      "A compensação de gravidade é problema clássico da síntese de mecanismos: Arakelian (2016) agrupa as "
      "soluções em contrapesos, molas e força de um atuador auxiliar, e Nguyen (2026) atualiza o panorama das "
      "alternativas estritamente passivas e de seus limites. Herder (2001) formaliza os sistemas de energia "
      "nula, de energia potencial gravitacional mais elástica constante em toda a faixa de movimento, e mostra "
      "que o balanceamento perfeito exige molas de comprimento livre nulo, obtidas na prática com cabo e polia; "
      "Wu, Wang e Du (2016) aplicam o princípio a um exoesqueleto de membro superior e reduzem em 34,6% o "
      "consumo de potência ante a configuração não balanceada.",
      "Mesmas definições, valores e citações, com redação condensada.")
    R("b2.2b", "2.2", "Em exoesqueletos vestíveis, o contrapeso é inviável",
      "Em exoesqueletos vestíveis, o contrapeso é inviável, e cabos, polias ou cames moldam a curva de torque de um "
      "elemento elástico. O empacotamento, o curso admissível da mola e a exigência de anular o suporte com o braço "
      "baixado fazem do problema a aproximação restrita de um perfil desejado, e não o balanceamento perfeito: o "
      "torque é o produto da força elástica, função da extensão da mola, pelo braço de momento, ambos não lineares "
      "na configuração.",
      "Mesmo argumento, sem a repetição de que predomina a solução elástica.")
    R("b2.3a", "2.3", "Três arquiteturas comerciais consolidaram",
      "Três arquiteturas comerciais consolidaram soluções distintas; as patentes não citam nomes comerciais, a "
      "associação de cada produto à sua patente não pôde ser conferida (seção 3.1), e as Figuras 4 a 6 reproduzem "
      "os desenhos das patentes, e não os produtos. O shoulderX, desenvolvido na Universidade da Califórnia em "
      "Berkeley, usa o gerador de torque da US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), mecanismo do "
      "exoesqueleto 1 (Figura 4): uma mola traciona um cabo sobre uma polia do elo do braço, e, abaixo de um ângulo "
      "de transição (⟨i⟩toggle angle⟨/i⟩), uma protuberância junto à junta restringe o gerador de força e reduz o "
      "torque a um valor residual, o que libera o braço.",
      "Mesmo conteúdo; frases unidas.")
    R("b2.3b", "2.3", "O Paexo, da Ottobock",
      "O Paexo, da Ottobock, emprega um elemento elástico sobre um braço de alavanca ajustável, com suporte máximo "
      "perto da horizontal e nulo com o braço junto ao corpo (Mizera et al., 2023); seu sucessor, o IX Shoulder Air, "
      "é comercializado pela suitX, unidade da Ottobock (Exoskeleton Report, [202-]). Na EP 3 504 033 B1, mecanismo "
      "do exoesqueleto 2 (Figura 5), o elástico liga uma barra apoiada na pelve diretamente a uma alavanca solidária "
      "ao braço, sem cabo nem polia; a faixa sem torque com o braço baixado vem de um elemento de encosto junto à "
      "articulação, no qual o elástico se apoia a partir de um ângulo ajustável e que, sobre o eixo de rotação, "
      "posição preferida pela patente, faz as forças dos dois trechos do elástico tracionado passarem pelo eixo, "
      "sem torque. Sem cabo e polia que aproximem a mola do comprimento livre nulo (Herder, 2001), o perfil resulta "
      "da variação simultânea do comprimento do elástico e do braço de alavanca com o ângulo.",
      "Arquitetura do exoesqueleto 2 apresentada uma vez, com as mesmas informações e citações.")
    R("b2.3c", "2.3", "As três soluções buscam o mesmo objetivo funcional",
      "As três sintetizam, com a geometria e um único elemento elástico, um perfil de torque que acompanhe o "
      "momento gravitacional do membro superior ao longo da elevação (Figura 7).",
      "Mesma frase, sem a expressão introdutória.")
    R("b2.4a", "2.4", "O complexo do ombro é modelável",
      "O complexo do ombro é modelável como junta de três rotações cujo centro glenoumeral se desloca durante a "
      "elevação (Gopura; Kiguchi, 2009; Shen; Ferguson; Rosen, 2020); o desalinhamento entre os eixos da estrutura "
      "e as articulações biológicas gera hiperestaticidade, forças parasitas de cisalhamento e pressão excessiva "
      "nos apoios (Zeiaee et al., 2017). Näf et al. (2018) revisam nove categorias de estratégias para compensá-lo, "
      "e Yoon et al. (2022) mostram que otimizar a posição das juntas de um exoesqueleto de ombro reduz a força de "
      "interação e o volume da estrutura.",
      "Mesmo conteúdo e citações, com menos conectivos.")
    R("b2.5a", "2.5", "Os parâmetros inerciais de braço, antebraço e mão vêm de",
      "Os parâmetros inerciais de braço, antebraço e mão vêm de de Leva (1996), que ajusta os dados de Zatsiorsky "
      "e Seluyanov, obtidos por varredura de raios gama, aos centros articulares usuais em biomecânica, em frações "
      "da massa corporal e do comprimento do segmento; dados no centro de massa de cada segmento, são transportados "
      "ao eixo da junta pelo teorema dos eixos paralelos, ou de Steiner (Equação (1)).",
      "Sai o detalhe sobre os marcos ósseos originais da base de dados; fonte e procedimento mantidos.")


# ====================================================================================== capítulo 3
def capitulo3():
    R("b3.0a", "3", "O trabalho é teórico-computacional",
      "O trabalho é teórico-computacional; as seções seguem as etapas da Figura 9 e tratam os exoesqueletos 1, 2 e "
      "3 nessa ordem. Cada mecanismo tem notação própria, e um mesmo símbolo, como R, C, φ, β ou s, pode mudar de "
      "significado entre mecanismos.",
      "Aviso de notação mantido; sai a remissão redundante ao capítulo 4.")
    R("b3.0b", "3", "Nos três modelos, o membro superior é o do indivíduo",
      "Nos três modelos, o membro superior é o do indivíduo masculino de referência de de Leva (1996), de 73,0 "
      "kg e 1,741 m: braço, antebraço e mão em série ao longo do eixo do braço, com o cotovelo estendido e sem "
      "ferramenta na mão; o torque do peso usa g = 9,80665 m/s⟨sup⟩2⟨/sup⟩.",
      "A natureza dos parâmetros de de Leva (1996) está na seção 2.5, e seus valores, nas Tabelas 5, 7 e 9.")
    R("b3.1a", "3.1", "No exoesqueleto 1, o gerador de torque foi reconstruído",
      "No exoesqueleto 1, o gerador de torque foi reconstruído no Autodesk Fusion sobre os desenhos da "
      "US 9.889.554 B2, sobretudo a vista em corte da Figura 42 da patente (Figura 4b), escalados por uma "
      "estimativa de medida antropométrica; daí vêm as constantes geométricas, a pose de referência e as "
      "propriedades de massa de cada peça (seção 4.1), “medidas em CAD” que dependem da escala, da leitura de "
      "desenhos sem cotas e do material atribuído às peças, e não dimensões ou propriedades do dispositivo "
      "comercial.",
      "Origem das grandezas (medidas em CAD) e suas dependências mantidas em frase única.")
    R("b3.3a", "3.3", "em que θoff = 133,017° é a calibração",
      "em que θ⟨sub⟩off⟨/sub⟩ = 133,017° é a calibração angular identificada (seção 3.9), e φ⟨sub⟩pat⟨/sub⟩ "
      "difere de φ, direção da linha do cabo no modelo (seção 3.4). Como a patente toma positivo o torque que eleva "
      "o braço, compara-se −τ à curva publicada (Tabela 1).",
      "O sentido positivo de τ e as faixas estão na Tabela 1; ficam a calibração e a regra de comparação.")
    R("b3.3b", "3.3", "No exoesqueleto 2, q é a direção da alavanca OP",
      "No exoesqueleto 2, o giro do elemento de apoio do braço em relação à barra 18 é igualado à anteversão "
      "θ⟨sub⟩el⟨/sub⟩, abscissa das Figuras 16 e 17 da patente, hipótese que a patente não garante e da qual "
      "dependem as comparações angulares com essas figuras. Com o eixo do braço na direção θ⟨sub⟩el⟨/sub⟩ − 90°, "
      "a direção q da alavanca OP, de comprimento ⟨i⟩e⟨/i⟩ (seção 3.4), relaciona-se com θ⟨sub⟩el⟨/sub⟩ por",
      "Definição de q e uso da anteversão sem conversão estão na Tabela 1; fica a hipótese de modelagem.")
    R("b3.3c", "3.3", "No exoesqueleto 3, q é o ângulo de C2",
      "No exoesqueleto 3, q é o ângulo de C⟨sub⟩2⟨/sub⟩ (seção 3.4) com a horizontal do CAD, e Θ, a abscissa da "
      "Figura 16 da patente (Tabela 1); como o eixo maior do apoio de braço fica, no CAD, 26,741° além de "
      "C⟨sub⟩2⟨/sub⟩, no sentido de q crescente,",
      "O sentido de crescimento de q está na Tabela 1; ficam a defasagem de 26,741° e a dedução da Equação (7).")
    R("b3.4a", "3.4", "No exoesqueleto 1, o circuito vetorial liga o pivô O",
      "No exoesqueleto 1, o circuito vetorial O, A, T, D da Figura 11 parte do vetor fixo de O a A, no "
      "referencial do desenho:",
      "Os pontos O, A, T e D estão identificados na nota da Figura 11.")
    R("b3.4b", "3.4", "No exoesqueleto 2, a ancoragem A do elástico fica na barra 18",
      "No exoesqueleto 2 (Figura 12), a ancoragem A do elástico fica na barra 18, e P, no pino do rasgo da alavanca "
      "solidária ao braço. A peça de fixação do elástico, articulada nesse pino (C⟨sub⟩3⟨/sub⟩ e "
      "β⟨sub⟩c⟨/sub⟩ na Tabela 6), alinha-se ao elástico, e a força age no pino, como na Figura 22 da patente; a "
      "peça só entra no fechamento com o s⟨sub⟩pose⟨/sub⟩ medido no CAD (seção 4.1). Com a alavanca OP, de "
      "comprimento ⟨i⟩e⟨/i⟩ = e⟨sub⟩c⟨/sub⟩ e direção q, o vetor fixo de A a O e as posições de P e do centro do "
      "elemento 78 são",
      "O valor de e⟨sub⟩c⟨/sub⟩ está nas Tabelas 6 e 13; hipótese do ponto de aplicação mantida.")
    R("b3.5a", "3.5", "O perfil do canal foi extraído da Figura 15B",
      "O perfil do fundo do canal, extraído da Figura 15B da patente e centrado no furo 654 (pino 572), foi "
      "dividido pelo raio médio da zona Z10, R20, tomado como referência (Figura 14a).",
      "Sai a descrição do corte desenhado, visível na Figura 14a e na Figura 6b.")
    R("b3.6a", "3.6", "Com as demais grandezas do CAD, a Equação (46) dá",
      "Com as demais grandezas do CAD, a Equação (46) dá θ⟨sub⟩el⟨/sub⟩ = 13,349°. As curvas da Figura 16 da "
      "patente partem de razão nula, em média, 0,93° acima desse contato (seção 4.2) e bem abaixo do contato "
      "com o elemento do CAD, em 24,55°: a figura é compatível com o elemento 78 sobre o eixo, único caso em "
      "que o modelo tem torque nulo antes do contato (seção 4.8).",
      "Os ângulos de razão nula das três curvas (14,23° a 14,36°) estão na seção 4.2; ficam a média e a "
      "conclusão.")
    R("b3.8a", "3.8", "Do lado da mola, com o cabo inextensível",
      "Do lado da mola, com o cabo inextensível, o giro δq estende a mola de δℓ = (dℓ/dq) δq, com ℓ da Equação "
      "(35), e a força F = K δ realiza o trabalho −F δℓ/1000. Como as duas expressões valem para todo δq, "
      "(b × f)⟨sub⟩z⟨/sub⟩ = −F dℓ/dq, isto é, dℓ/dq = m, a Equação (36), que independe de K, "
      "X⟨sub⟩pose⟨/sub⟩ e s⟨sub⟩0⟨/sub⟩ e fixa como o arco entra no caminho do cabo: das formulações ℓ = s, "
      "ℓ = s + Rψ e ℓ = s − Rψ, só a última a satisfaz (seção 4.3).",
      "Dedução completa mantida; sai a repetição de que a relação é puramente geométrica, dita na abertura da seção.")
    R("b3.9a", "3.9", "A Tabela 2 resume, para os três mecanismos",
      "A Tabela 2 resume, para os três mecanismos, a curva usada, os dados extraídos e os parâmetros identificados "
      "(Figura 8).",
      "Curva de referência do exoesqueleto 1 (Figura 62 da patente) e 29 pontos em θ* estão na Tabela 2.")
    R("b3.9b", "3.9", "A patente não informa rigidez, pré-carga",
      "No exoesqueleto 1, a patente não informa rigidez, pré-carga, comprimento livre nem posição exata da "
      "ancoragem. Os parâmetros não publicados, θ⟨sub⟩off⟨/sub⟩, h, X⟨sub⟩pose⟨/sub⟩ e K, foram identificados por "
      "mínimos quadrados contra os 29 pontos e congelados; sem o procedimento original e a restrição de projeto "
      "considerada para h, só a parte descrita a seguir pôde ser reproduzida (seção 4.4).",
      "Abre o bloco do exoesqueleto 1, que perdeu a frase introdutória em b3.9a.")
    R("b3.9c", "3.9", "No exoesqueleto 2, as Figuras 16 e 17 da EP 3 504 033 B1 são apresentadas",
      "No exoesqueleto 2, as Figuras 16 e 17 da EP 3 504 033 B1 são curvas exemplares da força que o "
      "dispositivo pode aplicar ao braço, sem indicação de terem sido medidas ou calculadas nem da configuração "
      "que as gerou. Segundo o documento, as três curvas da Figura 16 da patente vêm de um único atuador "
      "passivo com pré-tensões diferentes, quase nula na pontilhada e crescente na tracejada e na contínua, e, "
      "na Figura 17 da patente, com a mesma pré-tensão, o ponto de ataque do atuador se afasta do eixo da "
      "articulação, da curva pontilhada para a contínua. A abscissa é a anteversão, de 0° a 180°, e a ordenada, "
      "sem rótulo nem valores, tem só as divisões da grade.",
      "Sai a repetição de que a ordenada da Figura 17 é a força aplicável e a contagem das linhas da grade, "
      "visível na Figura 8b.")
    R("b3.9d", "3.9", "Os pontos extraídos das três curvas estão no arquivo",
      "A leitura vertical dos pontos extraídos das três curvas (arquivo fig16_curvas.csv), dividida por 21,1311, "
      "dá a razão em divisões da grade, com erro mediano de sobreposição abaixo de 0,5 px (0,024 divisão na "
      "ordenada e 0,38° na abscissa), sem avaliação independente da incerteza da extração. A figura informa "
      "s⟨sub⟩0⟨/sub⟩ de dois modos independentes da escala da ordenada: pelo espaçamento entre as três curvas, "
      "estimativa adotada, e pelo fim da curva pontilhada, que a verifica; o ajuste da forma de cada curva, com "
      "s⟨sub⟩0⟨/sub⟩ e escala livres, dá uma terceira estimativa, secundária, que depende também de m e de "
      "τ⟨sub⟩g⟨/sub⟩ do modelo (seção 4.5).",
      "Mesmos dados de extração e as três estimativas de s0; redação condensada.")
    R("b3.9f", "3.9", "Segundo a patente, a ordenada da Figura 16 da patente é",
      "Segundo a patente, a ordenada da Figura 16 da patente é o torque do peso próprio do braço e da força "
      "peso, sem indicação do corpo a que esta se refere, dividido pelo torque do dispositivo. Essa razão seria "
      "infinita onde o dispositivo não aplica torque, mas as curvas partem de zero perto de 14° e crescem com o "
      "ângulo; adotou-se, por isso, a razão inversa, a única coerente com a figura, inclusive com a subida das "
      "curvas tracejada e contínua perto de 180°, onde o torque do peso tende a zero.",
      "A razão adotada (torque do dispositivo sobre o do peso) está definida na Tabela 2 e na seção 2.2.")
    R("b3.9g", "3.9", "Salvo indicação em contrário, usam-se só os pontos",
      "Salvo indicação em contrário, usam-se só os pontos com 20° < θ⟨sub⟩el⟨/sub⟩ < 165°: abaixo de 24,55°, o "
      "modelo está no regime II e depende da posição do elemento 78, efeito avaliado com a faixa de 40° a 150° "
      "(seção 4.4); perto de 180°, τ⟨sub⟩g⟨/sub⟩ tende a zero e a razão varia rapidamente com o ângulo.",
      "Mesmo critério de seleção e mesma justificativa; a remissão ao teste de faixa foi condensada.")
    R("b3.9h", "3.9", "A Equação (61) foi escrita em cada ponto extraído",
      "A Equação (61) foi escrita em cada ponto extraído de uma curva, com a razão da outra interpolada "
      "linearmente no mesmo ângulo, para os seis pares ordenados de curvas, e dividida por r⟨sub⟩i⟨/sub⟩ + "
      "r⟨sub⟩j⟨/sub⟩, para que os pontos de razão maior não dominem o ajuste; o sistema, com três incógnitas, "
      "foi resolvido por mínimos quadrados lineares. O método usa apenas s(θ⟨sub⟩el⟨/sub⟩) do circuito da seção "
      "3.4 e não depende de K, σ, m nem τ⟨sub⟩g⟨/sub⟩.",
      "O número de equações do sistema (234) está na Tabela 2.")
    R("b3.9e", "3.9", "No exoesqueleto 3, a Figura 16 da US 9.737.374 B2 foi digitalizada",
      "No exoesqueleto 3, a Figura 16 da US 9.737.374 B2 foi digitalizada grau a grau nas três curvas (Tabela 2), "
      "e os 27 marcadores de cada curva, de Θ = −74° a 30° a cada 4°, que são os dados publicados, foram lidos no "
      "mesmo traçado e conferidos pelos símbolos encontrados na imagem e pelo fechamento RM = AASM + AWM. As marcas "
      "da figura atribuem à zona Z12 a faixa de Θ = −56,4° a −40,3° e à Z11, de −23,8° a 4,0°.",
      "A faixa de Θ = −75° a 30° da digitalização está na Tabela 2.")
    R("b3.10a", "3.10", "No exoesqueleto 1, a varredura de h separa",
      "No exoesqueleto 1, a varredura de h separa o que a curva extraída informa sobre h do que a geometria impõe: "
      "K não é reidentificado, e s⟨sub⟩0⟨/sub⟩(h), Equação (37), é recalculado para manter X⟨sub⟩pose⟨/sub⟩ e, "
      "com ela, a pré-tensão de montagem, o que isola o efeito de h.",
      "A malha de h, com H⟨sub⟩CAL⟨/sub⟩ e H⟨sub⟩CAD⟨/sub⟩ e os 10.402 valores, está na Tabela 3.")
    R("b3.10c", "3.10", "Da varredura derivam o h de menor RMSE",
      "Da varredura derivam o h de menor RMSE, os platôs de RMSE, a fronteira de tração, por bissecção, o h em que "
      "o ponto morto entra na faixa de operação, pela Equação (45), e os nós da família de curvas para sete valores "
      "de h, ângulos em que elas quase coincidem.",
      "Mesma lista de grandezas derivadas, com redação condensada.")
    R("b3.10d", "3.10", "No exoesqueleto 2, varreu-se ec",
      "No exoesqueleto 2, varreu-se e⟨sub⟩c⟨/sub⟩, a excentricidade do ponto de aplicação, prevista na patente "
      "como ajuste e variada na Figura 17 da patente, com o mesmo elástico em toda a varredura (Tabela 3).",
      "s0 e K congelados estão na Tabela 3.")
    R("b3.10e", "3.10", "No exoesqueleto 3, varreu-se o giro do came",
      "No exoesqueleto 3, varreu-se o giro do came em relação à primária, pré-configurável na montagem: é a "
      "grandeza menos certa da cadeia, porque os dois desenhos discordam (seção 4.1), e decide em que zona o cabo "
      "da mola sai em cada Θ. Em cada giro, repetiu-se o ajuste da seção 3.9, e só valem os giros em que o cabo da "
      "mola sai do canal, entre as duas pontas do rebaixo onde fica a âncora 573, em toda a faixa do ajuste "
      "(Tabela 3).",
      "O uso das marcas das zonas só como conferência está na Tabela 3; critério de validade mantido.")
    R("b3.10f", "3.10", "Foram testadas também as montagens",
      "Testaram-se também as montagens que os furos permitem: nas Figuras 14C e 14D da patente, cinco furos "
      "pequenos num arco em torno do pino 572 acompanham o came, e, admitido por hipótese que a polia externa "
      "tenha furos correspondentes, o came pode ser fixado girado de j passos em relação ao desenho, com j de "
      "−4 a +4, positivo no sentido anti-horário na vista dessas figuras. Com a mesma mola, o alongamento é a "
      "variação do comprimento do cabo da mola desde a pose do CAD com o came desenhado; com a mola reajustada, "
      "k e x⟨sub⟩0⟨/sub⟩ são ajustados de novo à Figura 16 da US 9.737.374 B2, como no giro contínuo.",
      "Hipótese dos furos e os dois modos de cálculo mantidos; o número de pares coincidentes por montagem está "
      "na Tabela 21, e a lista dos modos, na Tabela 3.")
    R("b3.11a", "3.11", "Foram empregados o Autodesk Fusion",
      "Foram empregados o Autodesk Fusion, na reconstrução geométrica e nas propriedades de massa dos "
      "exoesqueletos 1 e 2; uma planilha eletrônica, no transporte de eixos e na composição inercial; e Python, "
      "com NumPy, Matplotlib e SciPy, este no processamento das imagens das folhas da patente, na envoltória "
      "convexa do came e no refinamento pelo método de Brent (1973). Os números e as figuras do capítulo 4 vêm "
      "dos scripts tcc_resultados.py, tcc_resultados_ottobock.py, tcc_resultados_exo3.py e "
      "tcc_resultados_exo3_marcadores.py, que não alteram parâmetro algum dos modelos.",
      "Ferramentas, usos específicos, citação de Brent e scripts mantidos; saem os usos genéricos de NumPy e "
      "Matplotlib.")
    R("b3.11b", "3.11", "No exoesqueleto 2, asserções com tolerância declarada",
      "No exoesqueleto 2, asserções do mesmo tipo conferem, além do fechamento e do trabalho virtual, a "
      "continuidade na troca de regime e o caso limite p = 0. No exoesqueleto 3, os scripts conferem, com "
      "tolerância declarada, o fechamento com as grandezas do CAD, o caminho inverso, o trabalho virtual e a "
      "rotação das polias pelo enrolamento, e as massas e o came contra as figuras da patente.",
      "As propriedades das asserções (tolerância declarada, execução a cada cálculo, interrupção se violadas) "
      "estão no parágrafo anterior.")




# ====================================================================================== capítulo 4
def capitulo4():
    # 4.1
    R("b4.1a", "4.1", "No exoesqueleto 1, a reconstrução da vista em corte",
      "No exoesqueleto 1, a reconstrução deu as grandezas da Tabela 4 e a composição inercial da Tabela 5, que "
      "satisfaz o teorema de Steiner (Equação (1)); M g d = 11,1619 N·m coincide com o pico do torque "
      "gravitacional da Equação (49).",
      "Valor de verificação mantido; o procedimento de transporte está na seção 3.2.")
    R("b4.1b", "4.1", "No exoesqueleto 2, a Tabela 6 reúne as grandezas",
      "No exoesqueleto 2 (Tabela 6), o circuito fecha na pose do CAD com s = 359,7679 mm até a ponta da peça de "
      "fixação do elástico, a 1,4 × 10⟨sup⟩−4⟨/sup⟩ mm do s⟨sub⟩pose⟨/sub⟩ medido, abaixo da resolução da "
      "medida; o elemento 78 fica a p = 7,754 mm do eixo da articulação, e não sobre ele, como a patente prefere "
      "(seção 4.8).",
      "Mesmos valores, redação condensada.")
    R("b4.1c", "4.1", "As propriedades do braço do exoesqueleto (elemento 8)",
      "As propriedades do braço do exoesqueleto (elemento 8) na Tabela 7 são estimativas da geometria reconstruída "
      "em náilon 6/6 oco, material atribuído segundo a planilha, e não do produto; alavanca, elemento 78 e "
      "braçadeira não são corpos separados no modelo. O elemento 8 desloca o centro de massa do conjunto em 0,194° "
      "do eixo do braço, os momentos de inércia satisfazem o teorema de Steiner, e M g d vale 10,550 N·m no membro "
      "e 10,617 N·m no conjunto.",
      "Funde o parágrafo seguinte (b4.1d), com os mesmos valores.")
    X("b4.1d", "4.1", "Os momentos de inércia da Tabela 7 satisfazem",
      "Conteúdo incorporado em b4.1c.")
    R("b4.1e", "4.1", "Na Figura 14D da patente, q = 61,19°",
      "O CAD reproduz a pose da Figura 14D da patente (q = 61,724°, contra 61,19° no desenho); na Figura 14C da "
      "patente, q = −36,99°, isto é, Θ = 10,25°. O came, contorno externo da Figura 15A da patente ajustado por "
      "escala e giro, dá R20 = 31,96 mm e 32,11 mm nas Figuras 14C e 14D da patente, com média adotada de "
      "32,035 mm (R20/R = 1,21); entre as duas figuras, o giro medido do came é de 61,3°, e a cinemática do cabo "
      "560 com A e D desenhados prevê 76,8°: os desenhos discordam em 15,5°.",
      "Funde o parágrafo seguinte (b4.1f), com os mesmos valores.")
    X("b4.1f", "4.1", "O came das duas figuras é o contorno externo",
      "Conteúdo incorporado em b4.1e.")
    R("b4.1g", "4.1", "A Tabela 9 traz as propriedades de massa",
      "A Tabela 9 traz as propriedades de massa do conjunto que gira em torno do pivô 584, com capa de náilon 6/6 e "
      "mola de aço no CAD, que satisfazem o teorema de Steiner: M g d vale 10,55 N·m no membro e 11,45 N·m no "
      "conjunto, e o apoio de braço desloca o centro de massa do conjunto em 0,77° do eixo maior.",
      "Mesmos valores, redação condensada.")
    # 4.2
    R("b4.2a", "4.2", "No exoesqueleto 1, os 29 pontos extraídos cobrem",
      "No exoesqueleto 1, os 29 pontos extraídos têm espaçamento de 2,87° a 8,03° em θ*, e o maior valor fica "
      "em 99,8° de elevação. No artigo de Okabe, Brittes e Brito (2026), a curva baseada nessa patente tem "
      "máximo perto de 70°, diferença que os documentos disponíveis não permitem atribuir à figura usada ou à "
      "leitura do eixo.",
      "A faixa de elevação dos pontos está na Tabela 1, e o maior valor (147,310 u.p.) e seu θ*, na Tabela 16; "
      "sai a média dos valores extraídos, estatística descritiva não usada adiante.")
    R("b4.2b", "4.2", "No exoesqueleto 2, foram extraídos da Figura 16 da patente 48 pontos",
      "No exoesqueleto 2, foram extraídos 48, 47 e 51 pontos das curvas tracejada, pontilhada e contínua da "
      "Figura 16 da patente (Figura 8b), que partem de razão ligeiramente negativa, efeito da leitura, e cruzam "
      "zero em 14,24°, 14,36° e 14,23°; a pontilhada termina em 0,0134 divisão em 170,82°, e as outras duas sobem "
      "até perto de 170°.",
      "Ficam os cruzamentos de zero e o fim da pontilhada, usados nas seções 3.6 e 4.4; sai a narração dos máximos "
      "e do patamar das curvas, visíveis na Figura 8b.")
    R("b4.2c", "4.2", "No exoesqueleto 3, a RM foi mantida em 101",
      "No exoesqueleto 3, a RM fecha com AASM + AWM em 101 dos 106 pontos extraídos de cada curva (Tabela 11). "
      "A AASM tem máximo em Θ = 1°, no trecho quase constante que a patente atribui à Z11, e a AWM é um cosseno "
      "puro, −78,22 cos Θ. Nos marcadores, 76 dos 80 valores lidos têm o símbolo encontrado na imagem (desvio "
      "RMS de 0,36 unidade), a AWM tem amplitude de 78,11, e a RM é negativa em todos: a figura nunca mostra o "
      "peso do braço todo sustentado. Os 3 últimos ficam acima do limite de subida do modelo, Θ = 22,0°, e não "
      "entram nos ajustes.",
      "Funde o parágrafo dos marcadores (b4.2d); saem o máximo da AASM em unidades da figura (em N·m na Tabela "
      "17), os valores da AASM nas pontas da faixa e a faixa da RM nos marcadores, dada em N·m na seção 4.8.")
    X("b4.2d", "4.2", "Nos marcadores, 76 dos 80 lidos",
      "Conteúdo incorporado em b4.2c.")
    R("b4.2e", "4.2", "Do came, a Figura 15B da patente dá o perfil",
      "O fundo do canal do came, pela Figura 15B da patente (Figura 14a), tem raio constante na Z10 (0,994 a "
      "1,004 R20, como pede R20 = R21), queda contínua de 0,961 para 0,663 R20 na Z11 (R23 < R22) e trecho reto na "
      "Z12 (desvio máximo de 0,003 R20). Usar o raio ρ do ponto de saída no lugar do raio efetivo r superestimaria "
      "o momento da mola em até 12% na Z11 e em até 49% na Z12 (Figura 14b).",
      "Ficam o perfil e a consequência física; saem as faixas de r/ρ por zona, lidas na Figura 14b, das quais "
      "decorrem os 12% e 49%.")
    # 4.3
    R("b4.3a", "4.3", "A verificação do trabalho virtual decidiu",
      "O trabalho virtual decidiu o caminho do cabo: o resíduo da Equação (36) é de 1,7129 mm/rad com ℓ = s, de "
      "3,4258 mm/rad com ℓ = s + Rψ e de 4,7 × 10⟨sup⟩−8⟨/sup⟩ mm/rad só com ℓ = s − Rψ, Equação (35). Um "
      "resíduo da ordem de 1 mm/rad significa torque sem a correspondente variação da energia da mola, o que viola "
      "a conservação de energia num mecanismo sem atrito.",
      "Mesmos resíduos; a formulação só com o vão livre é escrita como ℓ = s.")
    R("b4.3b", "4.3", "O efeito do arco é pequeno",
      "O efeito do arco é pequeno: ele varia 1,862 mm na faixa, 4,4% da variação do caminho total (Tabela 18), e "
      "altera a extensão da mola em até 1,782 mm.",
      "A variação do caminho total (42,435 mm) está na Tabela 18.")
    R("b4.3c", "4.3", "No exoesqueleto 3, os resíduos (Tabela 11)",
      "No exoesqueleto 3, os resíduos (Tabela 11) são da ordem do erro de arredondamento, salvo os limitados pela "
      "diferença finita ou pela resolução da medida; nas peças do apoio de braço, as distâncias entre eixos diferem "
      "do desenho em até 1,36 mm e os ângulos em menos de 2°, e as duas medidas do giro rejeitam o came espelhado.",
      "Mesmos valores, redação condensada.")
    # 4.4
    R("b4.4a", "4.4", "Com h = HCAL e θoff congelados",
      "Com h = H⟨sub⟩CAL⟨/sub⟩ e θ⟨sub⟩off⟨/sub⟩ congelados, a varredura de X⟨sub⟩pose⟨/sub⟩, com K da Equação "
      "(58), reproduz o par identificado (K = 174,676), mas não a origem de H⟨sub⟩CAL⟨/sub⟩: com "
      "X⟨sub⟩pose⟨/sub⟩ e K reidentificados para cada h, o RMSE tem mínimo interior de 1,682 u.p. em h ≈ 24,0 mm "
      "e fica abaixo do dobro dele de h = 19,25 a 31,00 mm, isto é, a curva não determina h. H⟨sub⟩CAL⟨/sub⟩ foi "
      "mantido porque o par (K, X⟨sub⟩pose⟨/sub⟩) foi identificado nele e porque seu ponto morto, em 30,5° de "
      "elevação, fica a 0,5° do início da zona neutra indicado na patente.",
      "Mesmos valores e justificativa do parâmetro congelado, sem repetições.")
    R("b4.4b", "4.4", "A formulação sem o arco alcança RMSE",
      "Sem o arco, o RMSE cai a 1,152 u.p. no mesmo h, contra 1,830 u.p. com o caminho completo, mas essa "
      "formulação viola a conservação de energia (seção 4.3) e não foi adotada: o menor RMSE não é critério de "
      "validade física.",
      "Mesmos valores e critério.")
    R("b4.4c", "4.4", "Pelo espaçamento entre as curvas, Equação (61)",
      "Pelo espaçamento entre as curvas, Equação (61), s⟨sub⟩0⟨/sub⟩ vale 311,148, 300,750 e 291,956 mm nas "
      "curvas pontilhada, tracejada e contínua, com RMSE de 0,194 mm nas 234 equações. A ordem é a das "
      "pré-tensões da patente, pois menor s⟨sub⟩0⟨/sub⟩ significa maior extensão, e os dois passos são da mesma "
      "ordem; adotou-se o da tracejada, de pré-tensão intermediária, e a seção 4.8 mostra o efeito das outras "
      "duas.",
      "Os passos entre as curvas (10,40 e 8,79 mm) decorrem dos três valores dados.")
    R("b4.4d", "4.4", "A identificação é estável",
      "A identificação é estável: entre as faixas de θ⟨sub⟩el⟨/sub⟩ testadas, o s⟨sub⟩0⟨/sub⟩ da tracejada "
      "varia de 299,81 a 301,95 mm, e o ruído de extração dá desvio padrão de 0,772 mm; o sinal oposto de "
      "θ⟨sub⟩b,pose⟨/sub⟩ piora o espaçamento (RMSE de 0,406 mm), o deslocamento da abscissa quase não o melhora, "
      "e a abscissa espelhada deixaria o elástico frouxo em todos os ângulos.",
      "Mesmos testes e valores.")
    R("b4.4e", "4.4", "As três estimativas do fator G coincidem",
      "As três estimativas do fator G coincidem (Figura 15a), com dispersão mediana de 0,84% entre 20° e 165°, e o "
      "fim da curva pontilhada confirma o resultado: extrapolada pelos dois últimos pontos, ela chega a zero em "
      "171,19°, onde s = 309,75 mm, a 1,40 mm do s⟨sub⟩0⟨/sub⟩ do espaçamento.",
      "Mesmos valores.")
    R("b4.4f", "4.4", "No exoesqueleto 3, os parâmetros não publicados estão na Tabela 14",
      "No exoesqueleto 3 (Tabela 14), com o giro do came da Figura 14D da patente, o ajuste da Equação (64) nos "
      "97 pontos abaixo do limite de subida dá a mola adotada. A Tabela 15 reúne esse ajuste, o feito com o "
      "peso do apoio de braço somado ao alvo, ambos também nos marcadores, e o da escala de Okabe, Brittes e "
      "Brito (2026).",
      "A faixa de Θ dos 97 pontos está na nota da Tabela 15; a força da mola na faixa (158 N em Θ = −75° e 114 "
      "N em 21°) repetia a da seção 4.6, que a dá entre a pose e o limite de subida.")
    R("b4.4g", "4.4", "Nos marcadores, a qualidade do ajuste é praticamente",
      "Nos marcadores, a qualidade é a mesma, mas a divisão entre k e x⟨sub⟩0⟨/sub⟩ muda, com força na pose quase "
      "igual (Tabela 15). Com x⟨sub⟩0⟨/sub⟩ fixado e só k ajustado, o R⟨sup⟩2⟨/sup⟩ fica a menos de 0,01 do "
      "máximo para x⟨sub⟩0⟨/sub⟩ de 241 a 537 mm na curva e de 254 a 685 mm nos marcadores, com força na pose "
      "entre 144 e 170 N: a curva fixa o nível da força da mola, mas não separa rigidez e alongamento, e adotou-se "
      "o par de maior R⟨sup⟩2⟨/sup⟩ na curva grau a grau.",
      "As duas faixas de força na pose (147 a 170 N e 144 a 168 N) aparecem pela sua união; resultado negativo "
      "mantido.")
    # 4.5
    R("b4.5a", "4.5", "No exoesqueleto 1, o ajuste aos 29 pontos está na Figura 16",
      "No exoesqueleto 1, o ajuste (Figura 16; Tabela 16) reproduz a forma do perfil, mas não é validação "
      "independente: os quatro parâmetros foram identificados nos mesmos 29 pontos, de incerteza de extração "
      "desconhecida. Os resíduos formam três zonas de sinal alternado com 25 dos 29 pontos, o que indica "
      "diferença sistemática de forma, e não só dispersão de digitalização; no último ponto, além do ponto "
      "morto, o modelo dá −1,71 u.p., e a curva, 0,44 u.p., diferença coerente com a ausência da protuberância "
      "no modelo.",
      "Funde o parágrafo seguinte (b4.5b); saem os limites das zonas de resíduo, visíveis na Figura 16, e o "
      "ângulo do ponto morto, dado na seção 4.4 e na Tabela 18.")
    X("b4.5b", "4.5", "A forma do perfil é reproduzida, com duas ressalvas",
      "Conteúdo incorporado em b4.5a.")
    R("b4.5c", "4.5", "No exoesqueleto 2, com os s0 do espaçamento",
      "No exoesqueleto 2, com os s⟨sub⟩0⟨/sub⟩ do espaçamento, o fator G lido na figura e a forma m/(1000 "
      "τ⟨sub⟩g⟨/sub⟩) do modelo diferem (Figura 15b): normalizada em 90°, a razão entre eles cresce de 0,26 em "
      "20° a 2,94 em 165°, e, com escala comum, a razão calculada não reproduz a figura (R⟨sup⟩2⟨/sup⟩ = "
      "−0,417, −1,529 e −0,620 nas curvas pontilhada, tracejada e contínua). Como o s implícito na figura "
      "concorda com o do CAD (0,84 mm RMS), a causa não é s nem, principalmente, o braço de momento, derivado "
      "de s, mas o torque do peso usado pela patente ou a definição da ordenada, que a patente não permite "
      "separar.",
      "Mesmos valores e diagnóstico; ficam os extremos da razão, e saem os pontos intermediários (0,79 em 60° e "
      "1,34 em 120°), lidos na Figura 15b.")
    R("b4.5d", "4.5", "O ajuste de forma, com s0 e escala livres",
      "O ajuste de forma, com s⟨sub⟩0⟨/sub⟩ e escala livres por curva, absorve a diferença em s⟨sub⟩0⟨/sub⟩: "
      "294,34, 213,40 e 0,00 mm (limite inferior da busca) nas curvas pontilhada, tracejada e contínua, longe do "
      "espaçamento e com escalas que contrariam o atuador único da patente; é, por isso, secundário (Figura 17a). "
      "Com escala comum (Figura 17b), ele ordena os comprimentos como as pré-tensões, mas não reproduz a forma da "
      "curva pontilhada.",
      "Mesmos valores, redação condensada.")
    R("b4.5e", "4.5", "No exoesqueleto 3, com o giro do came da Figura 14D da patente, uma mola linear",
      "No exoesqueleto 3, com o came da Figura 14D da patente, a mola linear acompanha a forma geral da AASM "
      "(Figura 18a; Tabelas 15 e 17), mas não o início da subida nem o patamar, porque a força que reproduziria a "
      "curva não é linear no alongamento (Figura 18b); ajustada à própria curva, não é validação independente. A "
      "Z11 do modelo tem largura parecida com a da marca da patente (28,4° contra 27,8°), mas fica 22,9° abaixo "
      "dela: a mola compensa no conjunto a posição das zonas, que o came desenhado não reproduz.",
      "Funde o parágrafo seguinte (b4.5f), com os mesmos valores.")
    X("b4.5f", "4.5", "Com esse giro, a Z11 do modelo tem largura",
      "Conteúdo incorporado em b4.5e.")
    R("b4.5g", "4.5", "Nos 24 marcadores abaixo do limite de subida, os dados",
      "Nos 24 marcadores abaixo do limite de subida, dados que a patente efetivamente publica, o ajuste tem a mesma "
      "qualidade (Tabela 17), e o resíduo alterna de sinal em três trechos (Figura 19b): a mola sobe antes da AASM, "
      "não alcança o patamar e cai mais devagar perto do limite.",
      "Saem os limites angulares dos trechos de resíduo, visíveis na Figura 19b; fica a interpretação.")
    R("b4.5h", "4.5", "Como a AWM entra igual no modelo e na patente",
      "Como a AWM entra igual no modelo e na patente, a RM do modelo herda o erro da AASM (RMSE de 0,88 N·m nos 24 "
      "marcadores), mas varia bem menos que a AASM, 19,0 unidades contra 57,8, e o mesmo erro absoluto dá "
      "R⟨sup⟩2⟨/sup⟩ de só 0,088 (Figura 19a): o torque que sobra para o usuário, pequeno perto da horizontal, é "
      "o que a mola linear reproduz pior.",
      "Mesmos valores; a definição da RM do modelo está na nota da Figura 19.")
    # 4.6
    R("b4.6a", "4.6", "No exoesqueleto 1, a Tabela 18 caracteriza",
      "No exoesqueleto 1 (Tabela 18), de 30° a 180,1° de elevação, o cabo fica tracionado, a mola precisaria ser "
      "estendida a cerca do dobro do comprimento livre, e o braço de momento cresce de 12,5 mm em θ* = 42,917° até "
      "o teto |OA| em θ* = 97,9° e depois decresce até se anular no ponto morto.",
      "A razão de 1,0095 entre extensão máxima e comprimento livre está na Tabela 18; fica a consequência física.")
    R("b4.6b", "4.6", "Se a ordenada da patente estivesse em N·m",
      "Se a ordenada da patente estivesse em N·m, K estaria em N/mm, a tração no cabo chegaria a 9,5 kN, e o pico do "
      "torque, 147,07 N·m, seria 13,2 vezes o pico gravitacional do conjunto, que o maior braço disponível "
      "equilibraria com cerca de 487 N. Por esses valores, implausíveis num dispositivo vestível, a curva publicada "
      "é qualitativa quanto à magnitude: o modelo reproduz a forma do torque, e não sua escala física.",
      "Mesmos valores e conclusão.")
    R("b4.6c", "4.6", "No exoesqueleto 2, o regime II ocupa",
      "No exoesqueleto 2, o regime II ocupa θ⟨sub⟩el⟨/sub⟩ de 0° a 24,549°, e o braço de momento é positivo em "
      "toda a faixa, sem ponto morto, de 6,142 mm na transição a 34,785 mm, igual a |OP|, em θ⟨sub⟩el⟨/sub⟩ = "
      "109,2° (Tabela 22).",
      "Saem q* = 87,1° e s = 375,9 mm no contato, detalhes da transição não usados adiante; o braço máximo "
      "igual a |OP| decorre da Equação (40) no regime I.")
    R("b4.6d", "4.6", "No exoesqueleto 3, o vão S diminui",
      "No exoesqueleto 3, o vão S cai com a subida do braço e se anula em Θ = 22,01°, e o braço m⟨sub⟩a⟨/sub⟩ "
      "cresce e fica positivo em toda a faixa (Figura 20a; Tabela 19).",
      "Sai a remissão repetida à seção 3.6.")
    R("b4.6e", "4.6", "Com o giro do came da Figura 14D da patente, o cabo da mola sai na Z12",
      "Com o came da Figura 14D da patente, o cabo da mola sai na Z12 na pose, no canto entre Z12 e Z11 de "
      "Θ = −85,9° a −47,0°, na Z11 de −47,0° a −18,6° e na Z10 de −2,4° a 18,0° (Figura 20b); o raio efetivo "
      "coincide com ρ na Z10 e se afasta dele no canto (em Θ = −75°, r = 13,57 mm e ρ = 17,60 mm).",
      "Mesmos valores, redação condensada.")
    R("b4.6f", "4.6", "A transmissão τ/Fs",
      "A transmissão τ/F⟨sub⟩s⟨/sub⟩ = (r/R) C⟨sub⟩1⟨/sub⟩ sin(γ − θ), em N·mm por N, cresce até 77,79 mm em "
      "Θ = 9,6° e cai perto do limite de subida (Figura 20c); de Θ = −75° à horizontal, multiplica-se por 4,4, com "
      "r e m⟨sub⟩a⟨/sub⟩ crescendo juntos (Tabela 19), e a mola encurta 93,1 mm da pose ao limite.",
      "Mesmos valores, em frase única.")
    R("b4.6g", "4.6", "Com a mola adotada, a força cai de 159 N",
      "Com a mola adotada, a força cai de 159 N na pose a 113 N no limite (alongamento mínimo de 230,6 mm), "
      "enquanto a tração F⟨sub⟩a⟨/sub⟩ no cabo 560 sobe de 63 N na pose a 159 N em Θ = −7,3° e cai a 137 N no "
      "limite: é a transmissão, e não a força, que faz o torque subir. Da pose ao limite, a mola libera 12,68 "
      "J, igual ao trabalho do torque calculado, como exige o princípio dos trabalhos virtuais, e devolve 80% "
      "dos 15,87 J que o peso exige para erguer o conjunto.",
      "Mesmos valores; a relação F⟨sub⟩a⟨/sub⟩ R = F⟨sub⟩s⟨/sub⟩ r está na seção 3.5.")
    # 4.7
    R("b4.7a", "4.7", "No exoesqueleto 1, a família de curvas para sete valores de h",
      "No exoesqueleto 1, na família de curvas para sete valores de h (Figura 21), o espalhamento, máximo menos "
      "mínimo em cada θ*, tem nós em θ* = 68,03° e 185,71°, onde os pontos quase não informam sobre h, e máximo em "
      "θ* = 130,38°: a discriminação de h se concentra de θ* = 100° a 160° (63° a 123° de elevação).",
      "Ficam as posições dos nós e do máximo; saem as amplitudes do espalhamento, lidas na Figura 21.")
    R("b4.7b", "4.7", "O menor RMSE (Figura 22), 1,8270",
      "O menor RMSE (Figura 22), 1,8270 u.p. (R⟨sup⟩2⟨/sup⟩ = 0,99840), ocorre em h = 22,735 mm, a 0,034 mm de "
      "H⟨sub⟩CAL⟨/sub⟩, cujo RMSE é 0,19% maior, e o RMSE ultrapassa o dobro do mínimo em h = 21,825 e 23,640 "
      "mm.",
      "Saem a posição ordinal de H⟨sub⟩CAL⟨/sub⟩ na malha e o limiar de 10 vezes o mínimo (h = 17,570 e 27,900 "
      "mm), lido na Figura 22; ficam o mínimo e o limiar do dobro.")
    R("b4.7c", "4.7", "Com K e Xpose congelados, a curva determina h",
      "Com K e X⟨sub⟩pose⟨/sub⟩ congelados, a curva determina h dentro de 0,145 mm a 1% do RMSE mínimo, mas não "
      "de forma independente, porque K e X⟨sub⟩pose⟨/sub⟩ foram identificados no próprio H⟨sub⟩CAL⟨/sub⟩: o trio "
      "é consistente, mas não substitui a medição da ancoragem no dispositivo real.",
      "Sai a afirmação de sensibilidade a h, quantificada no parágrafo anterior.")
    R("b4.7d", "4.7", "Os critérios de validade física não usam os pontos extraídos",
      "Os critérios de validade física não usam os pontos extraídos, embora o de tração dependa da extensão na "
      "pose, identificada contra eles. Fechamento e trabalho virtual valem nos 10.402 valores de h (resíduo "
      "máximo de 7,4 × 10⟨sup⟩−8⟨/sup⟩ mm/rad), e decide a tração: com X⟨sub⟩pose⟨/sub⟩ congelada, aumentar h "
      "aumenta o curso do cabo e rebaixa a extensão mínima, sempre em θ* = 42,917°, onde a demanda "
      "gravitacional é de só 1,2% do pico, até anulá-la em h = 32,886 mm, fronteira de tração. São viáveis os "
      "4.979 valores contíguos de 8,000 mm, borda inferior da grade, a 32,885 mm; a cota do CAD fica fora "
      "deles, com extensão mínima de −2,257 mm e RMSE de 43,48 u.p. (R⟨sup⟩2⟨/sup⟩ = 0,093).",
      "O valor de H⟨sub⟩CAD⟨/sub⟩ está nas Tabelas 3 e 4; demais valores mantidos.")
    R("b4.7e", "4.7", "O ponto morto é monótono em h",
      "O ponto morto, monótono em h, entra na faixa de operação em h = 21,3718 mm, pela Equação (45), valor "
      "reproduzido por bissecção com diferença de 4,6 × 10⟨sup⟩−14⟨/sup⟩ mm; abaixo dele, o torque do cabo não se "
      "anula na faixa.",
      "O fim da faixa (θ* = 193,017°) está na Tabela 1.")
    R("b4.7f", "4.7", "No exoesqueleto 2, o fechamento dos dois regimes",
      "No exoesqueleto 2, o fechamento dos dois regimes (s > 0 e s − x > 0) e o trabalho virtual valem em todos os "
      "valores de e⟨sub⟩c⟨/sub⟩ (resíduo máximo de 7,5 × 10⟨sup⟩−8⟨/sup⟩ mm/rad), mas a extensão só é não "
      "negativa em 446 dos 602, com e⟨sub⟩c⟨/sub⟩ ≤ 42,20 mm; acima disso, com o s⟨sub⟩0⟨/sub⟩ adotado, o "
      "elástico afrouxa perto de 180° (de 170,43° a 180° com e⟨sub⟩c⟨/sub⟩ = 45 mm). A transição de regime vai de "
      "θ⟨sub⟩el⟨/sub⟩ = 30,56° (e⟨sub⟩c⟨/sub⟩ = 20 mm) a 21,74° (e⟨sub⟩c⟨/sub⟩ = 50 mm), e a Tabela 20 e a "
      "Figura 23 mostram cinco valores de e⟨sub⟩c⟨/sub⟩.",
      "Mesmos valores, redação condensada.")
    R("b4.7g", "4.7", "Abaixo de cerca de 144°, onde as curvas",
      "Abaixo de cerca de 144°, onde as curvas extremas se cruzam, o torque cresce com e⟨sub⟩c⟨/sub⟩, e, acima, "
      "diminui; o pico recua para ângulos menores com e⟨sub⟩c⟨/sub⟩ crescente (Tabela 20).",
      "Saem os nós e o máximo do espalhamento de τ/K, variação secundária visível na Figura 23a.")
    R("b4.7h", "4.7", "A comparação com a Figura 17 da patente, não digitalizada",
      "A comparação com a Figura 17 da patente, não digitalizada, é visual: nela, as curvas partem de perto de 14°, "
      "e a de maior excentricidade tem máximo perto de 100° e cruza as outras entre cerca de 155° e 160°; no "
      "modelo, as curvas de τ/τ⟨sub⟩g⟨/sub⟩ têm máximo entre 62,4° e 69,3°, mais cedo quanto maior "
      "e⟨sub⟩c⟨/sub⟩, e se cruzam perto de 144°. A sequência de máximo, vale e subida perto de 180° é reproduzida, "
      "com máximo e cruzamento antecipados.",
      "Mesmos valores, redação condensada.")
    R("b4.7i", "4.7", "No exoesqueleto 3, o cabo da mola sai do canal em toda a faixa do ajuste para giros",
      "No exoesqueleto 3, o cabo da mola sai do canal em toda a faixa do ajuste para giros do came de −86° a +40° "
      "(Figura 24a). Nessa faixa, o melhor ajuste com k e x⟨sub⟩0⟨/sub⟩ positivos é o do came girado de −49° "
      "(R² = 0,953, RMSE de 0,63 N·m, k = 2,053 N/mm e x⟨sub⟩0⟨/sub⟩ = 121,2 mm; Figura 24b), que põe a Z11 do "
      "modelo de −22,7° a 2,4° e a saída na Z12 de −53,2° a −51,2°, dentro das marcas da patente, não usadas no "
      "ajuste: a curva da patente parece corresponder a outra montagem, com o came girado em relação à primária ou "
      "a âncora em outra posição.",
      "O limite de −86° decorre do critério da seção 3.10 (ponta do rebaixo); demais valores mantidos.")
    R("b4.7j", "4.7", "Os furos em torno do pino 572 reforçam",
      "Os furos em torno do pino 572 reforçam essa leitura: os cinco, com passo médio de 25,31°, ocupam quase a "
      "mesma posição no came nas duas figuras e, portanto, giram com ele.",
      "Os giros das nove montagens (−101,25° a +101,25°) estão na Tabela 21.")
    R("b4.7k", "4.7", "Com a mesma mola e o mesmo cabo, a troca de furo",
      "Com a mesma mola, a troca de furo desloca o máximo do torque (Tabela 21), com a força da mola entre 98,3 e "
      "165,5 N (Figura 25a): os giros horários atrasam a subida do torque e o concentram perto do limite, e os "
      "anti-horários a antecipam e reduzem o torque com o braço erguido; nenhuma montagem supera a desenhada, para "
      "a qual a mola foi ajustada.",
      "As posições do máximo por montagem (Θ = −24,4° a 17,4°) estão na Tabela 21.")
    R("b4.7l", "4.7", "Com outra mola ajustada a cada montagem",
      "Com outra mola por montagem (Figura 25b; Tabela 21), todas as horárias têm k e x⟨sub⟩0⟨/sub⟩ positivos; a "
      "de +1 furo só chega a R² = 0,916 com x⟨sub⟩0⟨/sub⟩ de 15,2 m, isto é, com força quase constante, e as de "
      "+2 a +4 furos só melhoram o ajuste com rigidez negativa, sem mola física. A curva da patente é compatível, "
      "assim, com o came dois furos no sentido horário, a −50,62°, 1,6° do melhor giro contínuo, e com uma mola de "
      "cerca de 2,1 N/mm na escala adotada; a patente não diz em que furo estava o came quando a Figura 16 da "
      "US 9.737.374 B2 foi gerada.",
      "Os R² das montagens horárias (0,887 a 0,953) e o k da de +1 furo (0,008 N/mm) estão na Tabela 21.")
    R("b4.7m", "4.7", "Refeitos só nos marcadores, os ajustes",
      "Nos marcadores, a ordem se mantém: R⟨sup⟩2⟨/sup⟩ = 0,886, 0,952 e 0,928 com −3, −2 e −1 furos, todos com k "
      "e x⟨sub⟩0⟨/sub⟩ positivos (com −2 furos, k = 2,064 N/mm e x⟨sub⟩0⟨/sub⟩ = 120,8 mm; Figura 19b), e a de "
      "+1 furo passa a k negativo: nos dados da patente, só as montagens horárias admitem mola linear.",
      "Mesmos valores, redação condensada.")
    # 4.8
    R("b4.8a", "4.8", "O que o confronto com o torque gravitacional pode mostrar",
      "O que o confronto com o torque gravitacional mostra depende do que se sabe da escala do torque: no "
      "exoesqueleto 1, só a forma é comparável; no exoesqueleto 2, a forma e, sob a hipótese K = K⟨sub⟩40⟨/sub⟩, "
      "a magnitude; e, no exoesqueleto 3, a magnitude na escala fixada pela AWM.",
      "Mesmo enquadramento.")
    R("b4.8b", "4.8", "No exoesqueleto 1, o torque gravitacional do conjunto, Equação (49)",
      "No exoesqueleto 1, confronta-se só a forma normalizada pelos picos (Figura 26), que não informa a fração "
      "compensada. O pico do torque do cabo fica 8,0° acima do gravitacional (Tabela 23), acima da posição de maior "
      "demanda; as formas cruzam-se em 93,96°, diferem em no máximo 0,027 entre 105° e 150° e, abaixo do "
      "cruzamento, o cabo subcompensa, até −0,520 em 30°. No ponto morto, o torque gravitacional ainda vale "
      "5,76 N·m, 51,6% do pico, e o do cabo se anula, característica da arquitetura, e não do ajuste (seção 2.3).",
      "Funde o parágrafo seguinte (b4.8c); o pico gravitacional (11,16 N·m em 89,4°) e o do cabo (97,5°) estão "
      "na Tabela 23.")
    X("b4.8c", "4.8", "O pico do torque do cabo, na elevação de 97,5°",
      "Conteúdo incorporado em b4.8b.")
    R("b4.8d", "4.8", "É a limitação apontada por Nasr",
      "É a limitação apontada por Nasr, Ferguson e McPhee (2022): com o torque fixado em cada ângulo, o ajuste "
      "favorável numa faixa implica desvio em outra, e aqui o compromisso privilegia a faixa acima da horizontal, "
      "onde se concentra o risco documentado por van der Molen et al. (2017) e Seidler et al. (2020), à custa de "
      "subcompensação na faixa inferior.",
      "Mesmo argumento e citações.")
    R("b4.8e", "4.8", "No exoesqueleto 2, a forma normalizada pelo pico independe de K",
      "No exoesqueleto 2, a forma normalizada independe de K (Figura 27): o pico do elástico, em "
      "θ⟨sub⟩el⟨/sub⟩ = 79,1°, cai na faixa de 70° a 120° em que a patente prefere a força máxima, e a forma fica "
      "até 0,039 acima da do peso de 48,40° a 83,74° e abaixo dela de 83,74° a 177,02°, com até −0,272 em 139,2°.",
      "Mesmos valores, redação condensada.")
    R("b4.8f", "4.8", "Em N·m, a comparação só existe sob a hipótese",
      "Em N·m, a comparação só existe sob a hipótese K = K⟨sub⟩40⟨/sub⟩: a Figura 28 e a Tabela 22 descrevem um "
      "cenário de projeto, e não o dispositivo comercial. O torque atinge 4,38 N·m, 10,7° abaixo do pico de "
      "τ⟨sub⟩g⟨/sub⟩, e segue positivo abaixo da transição, porque o elemento 78 está a 7,754 mm do eixo, "
      "enquanto a Figura 16 da patente mostra razão nula abaixo de cerca de 14°.",
      "Mesmos valores.")
    R("b4.8g", "4.8", "Com o s0 das outras duas curvas, K40 vai a",
      "Com o s⟨sub⟩0⟨/sub⟩ das outras duas curvas, K⟨sub⟩40⟨/sub⟩ vai a 3,21 e 2,17 N/mm, e o pico de τ, a "
      "4,52 N·m em 75,5° e 4,32 N·m em 81,7°: a distribuição angular da assistência depende da curva de referência. "
      "No modelo, a subcompensação recai acima da horizontal, outra forma da limitação apontada por Nasr, Ferguson e "
      "McPhee (2022), restrita à geometria do CAD, que não reproduz a Figura 16 da patente.",
      "Mesmos valores e citação; ressalva condensada.")
    R("b4.8h", "4.8", "No exoesqueleto 3, o torque gravitacional do conjunto, Equação (51)",
      "No exoesqueleto 3, o torque gravitacional do conjunto, Equação (51), tem máximo quase com o eixo na "
      "horizontal (Tabela 23), onde o apoio de braço soma 0,90 N·m, 9% do torque do membro.",
      "O torque do membro na horizontal (10,55 N·m) está na seção 4.1.")
    R("b4.8i", "4.8", "Na escala adotada, a AWM é o torque do peso do membro",
      "Na escala adotada, a AWM é o torque do peso do membro de referência: nos marcadores, a AASM sustenta dele de "
      "31% (Θ = 30°) a 98% (Θ = −14°), mais de 90% de −30° a 10°, no trecho quase constante da Z11, e 96% na "
      "horizontal; a RM, que o usuário ainda sustenta, vai de 0,20 a 5,04 N·m e cresce nas duas pontas da faixa "
      "(Figura 29a).",
      "Frações mantidas; saem a contagem de marcadores acima de 90% e os ângulos dos extremos da RM, visíveis na "
      "Figura 29a.")
    R("b4.8j", "4.8", "Com o apoio de braço, a AASM cobre de 51%",
      "Com o apoio de braço, a AASM cobre de 51% a 90% do peso do conjunto nos 24 marcadores abaixo do limite de "
      "subida (média de 74%; 89% na horizontal), deixando ao usuário de 1,00 a 3,59 N·m, e realiza 11,9 J de "
      "Θ = −75° ao limite, 77% dos 15,4 J que o peso exige. O modelo com a mola adotada cobre de 71% a 87% (média "
      "de 78%) e realiza 12,2 J, 79% do trabalho do peso: sustenta menos que a patente perto da horizontal e mais "
      "nas pontas (Figura 30).",
      "Frações, médias e trabalhos mantidos; saem os ângulos dos extremos, visíveis na Figura 30.")
    R("b4.8k", "4.8", "Normalizadas pelos picos (Figura 29b)",
      "Normalizadas pelos picos (Figura 29b), as formas da AASM e de τ⟨sub⟩g⟨/sub⟩ diferem em no máximo 0,013 de "
      "Θ = −22,2° a 3,3°, com o pico da AASM 1,6° acima do de τ⟨sub⟩g⟨/sub⟩ e o do modelo 4,0° abaixo (Tabela 23); "
      "fora desse trecho, a AASM sobe mais devagar e cai mais cedo, com diferença de até −0,315 perto do limite de "
      "subida.",
      "Sai o ponto de −0,255 em Θ = −50°, visível na Figura 29b; fica a maior diferença.")
    R("b4.8l", "4.8", "Nas poses desenhadas na patente (seção 4.1)",
      "Na pose da Figura 14C da patente (Θ = 10,25°; seção 4.1), o peso do conjunto vale 11,25 N·m, e a AASM "
      "(9,49 N·m) e o modelo (9,40 N·m) sustentam 84% dele. A pose da Figura 14D da patente (Θ = −87,93°) fica "
      "antes do início da curva; extrapolado com a mesma mola, o modelo dá ali 1,67 N·m, 3,0 vezes os 0,57 N·m "
      "do peso, e iguala o peso em Θ = −78,6°: abaixo disso, a mola supera o peso, e o braço solto, no modelo "
      "sem atrito, sobe até esse ângulo, posição de repouso do conjunto (Figura 30).",
      "Mesmos valores, salvo a decomposição do peso na pose da Figura 14C da patente (10,38 N·m do membro e "
      "0,86 N·m do apoio); o início da curva em Θ = −75° está na Tabela 1.")
    R("b4.8m", "4.8", "A fração sustentada depende da montagem",
      "A fração sustentada depende da montagem e do alvo do ajuste (Figura 30): com o came dois furos no sentido "
      "horário e a mola ajustada a ele, o modelo cobre de 60% a 102% do peso do conjunto nos marcadores (média de "
      "79%), iguala o peso em Θ = −73,5°, dentro da faixa da curva, e dá 2,62 N·m na pose da Figura 14D da "
      "patente, 4,6 vezes o peso; com o peso do apoio somado ao alvo, cobre de 79% a 97% (média de 87%) e iguala o "
      "peso em Θ = −75,3°. Em todas as configurações ajustadas à curva, a assistência fica abaixo do peso em quase "
      "toda a faixa e só o supera perto da posição pendente, abaixo de Θ = −78,6° a −73,5°.",
      "Saem os ângulos dos extremos da fração, visíveis na Figura 30; demais valores mantidos.")
    R("b4.8n", "4.8", "Na escala do artigo de Okabe, Brittes e Brito (2026), com o máximo",
      "Na escala de Okabe, Brittes e Brito (2026), com o máximo da AASM em 30 N·m, 2,94 vezes a adotada, a AWM "
      "valeria 2,9 vezes o torque do peso do membro de referência e 2,6 vezes o do membro do próprio artigo "
      "(11,97 N·m), e a AASM, de 1,51 a 2,64 vezes o torque do peso do conjunto nos marcadores: a assistência "
      "excederia o peso em toda a faixa, com o mesmo x⟨sub⟩0⟨/sub⟩ e o mesmo R² (Tabela 15).",
      "Mesmos valores, redação condensada.")
    R("b4.8o", "4.8", "O compromisso apontado por Nasr",
      "Aqui, o compromisso apontado por Nasr, Ferguson e McPhee (2022) é uma escolha de forma: o came molda a "
      "transmissão, e a curva da patente sustenta quase todo o peso do membro em torno da horizontal, onde a "
      "demanda é maior, à custa de mais torque para o usuário nas pontas da faixa.",
      "Mesmo argumento e citação; as pontas da faixa são o braço pendente e o limite de subida.")
    R("b4.8p", "4.8", "A Figura 31 e a Tabela 23 reúnem os três confrontos",
      "A Figura 31 e a Tabela 23 reúnem os três confrontos; entre os mecanismos, comparam-se só ângulos e forma "
      "normalizada.",
      "A razão de não comparar magnitudes está no primeiro parágrafo desta seção.")
    # 4.9
    R("b4.9a", "4.9", "No exoesqueleto 1, o modelo não inclui a protuberância",
      "No exoesqueleto 1, o modelo não inclui a protuberância que impede a inversão do torque além do ponto morto, o "
      "que afeta só o trecho abaixo de 30,5° de elevação e o último ponto extraído; o torque fica sem conversão para "
      "N·m; a origem de θ⟨sub⟩off⟨/sub⟩ e de H⟨sub⟩CAL⟨/sub⟩ não foi reconstituída; os quatro parâmetros foram "
      "identificados e avaliados nos mesmos 29 pontos, de incerteza de extração não documentada; e a cota do CAD "
      "viola o critério de tração.",
      "Mesmas cinco limitações, em lista corrida.")
    R("b4.9b", "4.9", "No exoesqueleto 2, o modelo não reproduz a forma",
      "No exoesqueleto 2, o modelo não reproduz a forma da Figura 16 da patente, o que não afeta o "
      "s⟨sub⟩0⟨/sub⟩ do espaçamento, mas afeta a distribuição angular do torque; o torque em N·m é um cenário com "
      "K = K⟨sub⟩40⟨/sub⟩, tirado da alegação comercial de 40% de assistência (suitX, [202-]); e as comparações "
      "angulares supõem o eixo da articulação 20 no centro do ombro e a barra 18 fixa no tronco.",
      "Mesmas três limitações, em lista corrida.")
    R("b4.9c", "4.9", "No exoesqueleto 3, a curva fixa o nível da força",
      "No exoesqueleto 3, a curva fixa o nível da força da mola, mas não k e x⟨sub⟩0⟨/sub⟩ separados; o "
      "resultado depende do giro do came, em que as Figuras 14C e 14D da patente discordam em 15,5°; a "
      "ancoragem do CAD limita a subida a Θ = 22,0°, contra 30° na curva; e, abaixo de Θ = −75°, inclusive na "
      "pose da Figura 14D da patente e na posição de repouso calculada, o modelo é extrapolado. Nos três "
      "exoesqueletos, valem ainda as limitações de escopo da seção 3.11.",
      "Funde o parágrafo seguinte (b4.9d); a validade restrita ao membro de referência, num modelo plano, está "
      "na seção 3.11 e no capítulo 5.")
    X("b4.9d", "4.9", "Nos três exoesqueletos, valem ainda as limitações",
      "Conteúdo incorporado em b4.9c.")


# ====================================================================================== capítulo 5
def capitulo5():
    R("b5a", "5", "Este trabalho reconstruiu em CAD",
      "Os três mecanismos foram reconstruídos em CAD a partir dos desenhos das patentes, com as propriedades de "
      "massa do conjunto braço-exoesqueleto compostas a partir de de Leva (1996), e modelados por cinemática de "
      "circuito fechado em forma fechada, com o torque estático confrontado com o torque gravitacional e com a "
      "curva publicada. Os parâmetros não publicados foram identificados sob restrições declaradas, e as "
      "relações de circuito e o princípio dos trabalhos virtuais fecham, nos três modelos, dentro da precisão "
      "numérica ou da resolução das medidas.",
      "Síntese do método, respondendo aos objetivos a e b.")
    R("b5b", "5", "No exoesqueleto 1, o princípio dos trabalhos virtuais fixou",
      "No exoesqueleto 1, o princípio dos trabalhos virtuais fixou o caminho do cabo em ℓ = s − Rψ, rejeitando a "
      "formulação sem o arco, que ajusta melhor a curva, e separou o braço de momento, de no máximo 22,9 mm, da "
      "distância ao ponto de tangência, confusão que superestimaria o torque mais de 12 vezes. O modelo reproduz a "
      "forma da curva publicada (R⟨sup⟩2⟨/sup⟩ = 0,998), mas não sua escala física, com parâmetros identificados "
      "nos mesmos pontos da avaliação, dois deles de origem não reproduzida; a curva não determina h, e o cabo só "
      "fica tracionado com h ≤ 32,886 mm, o que exclui a cota do CAD. O ponto morto, a 30,5° de elevação, libera o "
      "braço à custa de subcompensação abaixo de 94°.",
      "A distância de cerca de 283 mm está na Tabela 18; conclusões mantidas.")
    R("b5c", "5", "No exoesqueleto 2, o espaçamento entre as três curvas",
      "No exoesqueleto 2, o espaçamento entre as três curvas da Figura 16 da patente determina os comprimentos de "
      "referência do elástico sem depender da escala da ordenada nem da rigidez, com confirmação pelo fim da curva "
      "pontilhada e pelo início das curvas, a 0,9° do contato calculado com o elemento de encosto sobre o eixo. A "
      "forma do torque prevista com a geometria do CAD não reproduz as curvas, e a rigidez não é identificável pela "
      "figura; com 40% do torque do peso em 90°, o pico, de 4,38 N·m em 79,1°, cai na faixa preferida pela patente, "
      "a assistência fica abaixo do peso, em forma normalizada, acima de 83,74°, e o elástico só fica tracionado em "
      "toda a faixa com e⟨sub⟩c⟨/sub⟩ ≤ 42,20 mm.",
      "Os três comprimentos de referência estão na Tabela 23 e na seção 4.4; a causa provável da diferença de "
      "forma, na seção 4.5.")
    R("b5d", "5", "No exoesqueleto 3, came e cabo de ancoragem moldam",
      "No exoesqueleto 3, came e cabo de ancoragem moldam juntos o torque: de Θ = −75° à horizontal, a transmissão "
      "cresce 4,4 vezes, e o braço da mola é o raio efetivo do came, e não o cotado, que superestimaria o momento em "
      "até 49% na Z12. Na escala da AWM, uma mola linear reproduz a curva AASM com R⟨sup⟩2⟨/sup⟩ = 0,901, o que "
      "fixa o nível da força da mola, mas não k e x⟨sub⟩0⟨/sub⟩ separados; com o came dois furos no sentido "
      "horário, o R⟨sup⟩2⟨/sup⟩ sobe a 0,953 e as zonas Z11 e Z12 caem dentro das marcas da patente, cuja curva "
      "parece corresponder a outra montagem. A patente sustenta 89% do peso do conjunto na horizontal e 77% do "
      "trabalho do peso na faixa da curva, deixando mais torque ao usuário nas pontas, e a ancoragem desenhada "
      "limita a subida a Θ = 22,0°.",
      "k = 0,492 N/mm está nas Tabelas 14 e 15, o R² nos marcadores na Tabela 17, o giro contínuo de −49° na seção "
      "4.7 e a fração do peso do membro na seção 4.8.")
    R("b5e", "5", "Comparados os três (Figura 31 e Tabela 23)",
      "Entre os três (Figura 31 e Tabela 23), o pico de assistência fica 8,0° acima do gravitacional no primeiro, "
      "10,7° abaixo no segundo e quase coincide com ele no terceiro, o único sem faixa sem torque com o braço "
      "baixado, no curso analisado. A comparação vale para ângulos e forma, e não para magnitudes, que ficam na "
      "unidade da patente no primeiro e dependem da hipótese K = K⟨sub⟩40⟨/sub⟩ no segundo e da escala da AWM no "
      "terceiro.",
      "Os picos de 91° e 89,4° e a origem da faixa sem torque (protuberância e elemento de encosto) estão na Tabela "
      "23.")
    R("b5f", "5", "Não dependem da escala do torque",
      "Ângulos de picos, pontos mortos e transições, forma normalizada dos perfis, comprimentos de referência do "
      "elástico e verificações de fechamento e de trabalho virtual não dependem da escala do torque, mas todos "
      "dependem da geometria reconstruída de desenhos sem cotas. Os resultados valem para o indivíduo de "
      "referência, com o membro estendido e sem ferramenta na mão, numa análise estática e plana; outros percentis, "
      "configurações de cotovelo ou carga na mão exigem refazer o procedimento com os parâmetros correspondentes.",
      "Mesmas limitações fundamentais; os valores em N·m são os que dependem da escala.")
