"""Edições dos capítulos 1 e 2. Identificador: número do parágrafo no dump da versão enxuta (dump_in.txt)."""
from editar3_base import ed


def registrar():
    # ------------------------------------------------------------------ capítulo 1
    ed("p002", "1", "reescrever", "Vários setores, como montagem automotiva",
       "Montagem automotiva, construção civil, solda e manutenção industrial exigem trabalho com os braços "
       "elevados, muitas vezes acima da linha dos ombros. Essa postura está associada ao dobro do risco de "
       "distúrbios do ombro (van der Molen et al., 2017), e Seidler et al. (2020) estimam aumento de 21% no risco "
       "a cada mil horas com as mãos acima dessa linha. No Brasil, as lesões do ombro (CID M75) somaram 135.093 dos "
       "4,12 milhões de afastamentos por incapacidade temporária concedidos em 2025 (Agência Brasil, 2026) e foram "
       "a razão de afastamento mais frequente entre as mulheres nos 786.923 benefícios acidentários por distúrbios "
       "osteomusculares relacionados ao trabalho de 2008 a 2018 (Manoel; Cavalcante, 2025).",
       notas=["U: fundido com p003 (dados de afastamento)", "C: 'entre as maiores causas' retirado; os números ficam"])
    ed("p003", "1", "excluir", "Em 2025, no Brasil, foram concedidos", notas=["U: conteúdo em p002"])
    ed("p004", "1", "reescrever", "Os exoesqueletos são uma das respostas",
       "Exoesqueletos passivos, que devolvem ao usuário a energia armazenada em molas, predominam na indústria por "
       "serem leves, baratos e independentes de fonte externa de energia (de Looze et al., 2016; Reyes et al., 2023), "
       "e revisões de estudos experimentais sugerem redução consistente da atividade dos deltoides e do trapézio no "
       "trabalho acima da cabeça (Bär et al., 2021; Moeller et al., 2022). O torque que eles entregam é função do "
       "ângulo de elevação, fixada pela geometria e pela mola; onde essa função se afasta do torque gravitacional do "
       "braço, a musculatura do usuário compensa a diferença (Nasr; Ferguson; McPhee, 2022).",
       notas=["U: fundido com p005", "C: frase de abertura genérica retirada"])
    ed("p005", "1", "excluir", "Num dispositivo passivo, o auxílio decorre", notas=["U: conteúdo em p004"])
    ed("p006", "1", "reescrever", "Os modelos que chegaram ao mercado",
       "Os mecanismos que chegaram ao mercado estão descritos em patentes, que trazem curvas de torque, mas não "
       "informam massa, inércia nem rigidez. Este trabalho reconstrói a geometria desses mecanismos a partir das "
       "patentes e resolve seu equilíbrio estático com parâmetros antropométricos de referência, o que permite "
       "comparar mecanismos concorrentes sobre a mesma base quantitativa e estudar rigidez, pré-carga e posição dos "
       "suportes antes de um protótipo; os modelos, em Python, ferramenta livre, são reprodutíveis por outros grupos.",
       notas=["U: problema, proposta e contribuição num parágrafo (p006 e p007)"])
    ed("p007", "1", "excluir", "Este trabalho trata dessa lacuna", notas=["U: conteúdo em p006"])
    ed("p008", "1", "reescrever", "O procedimento foi aplicado a três mecanismos",
       "O procedimento foi aplicado a três mecanismos, chamados no restante do texto de exoesqueletos 1, 2 e 3 "
       "(Figura 1): o gerador de torque de mola, cabo e polia da US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), "
       "o dispositivo de elástico e alavanca da EP 3 504 033 B1 (Mizera et al., 2023) e o mecanismo de cabo e came "
       "de raio variável da US 9.737.374 B2 (Doyle, 2017).",
       notas=["C: descrição do funcionamento de cada mecanismo retirada (fica na seção 2.3 e nas Figuras 1 e 4 a 7)"])
    ed("p012", "1", "trocar", "Nota: os numerais são os das patentes", trocas=[("(seção 2.6)", "(seção 2.3)")],
       notas=["Q: seção renumerada"])
    ed("p013", "1", "reescrever", "O objetivo geral deste trabalho é modelar",
       "O objetivo geral é modelar o comportamento estático desses três mecanismos e comparar o torque entregue por "
       "cada um ao torque gravitacional do conjunto braço-exoesqueleto e à curva publicada na patente ao longo da "
       "faixa de elevação. Os objetivos específicos são:",
       notas=["C: repetição das três patentes retirada"])
    ed("p014", "1", "reescrever", "a)reconstruir em CAD a geometria do gerador",
       "a)⟨tab⟩reconstruir em CAD a geometria dos três mecanismos a partir dos desenhos das patentes e compor as "
       "propriedades de massa do conjunto que gira com o braço, com braço, antebraço e mão segundo de Leva (1996), "
       "transportados ao eixo da junta pelo teorema dos eixos paralelos;",
       notas=["U: objetivos a, b, f e h agrupados pela etapa de reconstrução e composição inercial"])
    ed("p015", "1", "reescrever", "b)estimar os parâmetros inerciais",
       "b)⟨tab⟩formular a cinemática de circuito fechado de cada mecanismo (cabo e tambor no exoesqueleto 1; elástico "
       "em dois regimes, retilíneo ou apoiado no elemento de encosto, no exoesqueleto 2; cabo de ancoragem e came de "
       "raio variável no exoesqueleto 3) e obter o braço de momento, a transmissão entre a força elástica e o torque "
       "no ombro e o torque em função do ângulo;",
       notas=["U: objetivos c, f, h e i agrupados pela etapa de cinemática"])
    ed("p016", "1", "reescrever", "c)formular a cinemática de circuito fechado",
       "c)⟨tab⟩identificar, sob restrições declaradas, os parâmetros que as patentes não informam: posição da "
       "ancoragem, comprimento livre e rigidez da mola e calibração angular no exoesqueleto 1, por mínimos quadrados "
       "contra a curva de torque; o comprimento de referência do elástico no exoesqueleto 2, pelo espaçamento entre as "
       "três curvas de pré-tensão, sem depender da escala da ordenada nem da rigidez; e a mola do exoesqueleto 3, por "
       "ajuste à curva de momento;",
       notas=["U: objetivos d, g e i agrupados pela etapa de identificação"])
    ed("p017", "1", "reescrever", "d)identificar, por mínimos quadrados",
       "d)⟨tab⟩calcular o torque gravitacional de forma independente do mecanismo e confrontá-lo com o torque de cada "
       "mecanismo e com a curva publicada, ao longo da faixa de elevação.",
       notas=["U: objetivos e, f e i agrupados pela etapa de confronto"])
    for n, pref in [("p018", "e)calcular, de forma independente"), ("p019", "f)aplicar ao dispositivo"),
                    ("p020", "g)identificar o comprimento de referência"), ("p021", "h)reconstruir o circuito"),
                    ("p022", "i)obter a transmissão")]:
        ed(n, "1", "excluir", pref, notas=["U: conteúdo nos objetivos a) a d)"])

    # ------------------------------------------------------------------ capítulo 2: títulos
    ed("h026", "2.1", "titulo", "2.1Carga do ombro no trabalho", novo=("2.1", "Carga do ombro e exoesqueletos de membro superior"),
       notas=["U: antigas 2.1 e 2.2"])
    ed("h034", "2.2", "titulo_excluir", "2.2Exoesqueletos de membro superior", notas=["U: conteúdo em 2.1"])
    ed("h042", "2.3", "titulo", "2.3Compensação de gravidade", novo=("2.2", "Balanceamento estático e perfil de torque"),
       notas=["U: antigas 2.3, 2.4 e 2.7"])
    ed("h047", "2.4", "titulo_excluir", "2.4Curva torque × ângulo", notas=["U: conteúdo em 2.2"])
    ed("h050", "2.5", "titulo", "2.5Compatibilidade cinemática", novo=("2.3", "Arquiteturas passivas de apoio ao ombro"),
       notas=["U: antiga 2.6, com as descrições de mecanismo das antigas 2.3 e 2.7"])
    ed("h054", "2.6", "titulo_excluir", "2.6Arquiteturas passivas", notas=["U: conteúdo em 2.3"])
    ed("h076", "2.7", "titulo", "2.7Balanceamento estático por molas",
       novo=("2.4", "Compatibilidade cinemática e forças de interface"), notas=["U: antiga 2.5"])
    ed("h080", "2.8", "titulo", "2.8Parâmetros inerciais do membro",
       novo=("2.5", "Parâmetros inerciais e identificação a partir de curvas publicadas"), notas=["U: antigas 2.8 e 2.9"])
    ed("h083", "2.9", "titulo_excluir", "2.9Identificação de parâmetros", notas=["U: conteúdo em 2.5"])
    ed("h090", "2.10", "titulo", "2.10Lacuna", novo=("2.6", "Lacuna"), notas=["Q: seção renumerada"])

    # ------------------------------------------------------------------ 2.1 (antigas 2.1 e 2.2)
    ed("p027", "2.1", "reescrever", "Durante atividades que exigem a manutenção",
       "Com os braços elevados, o sistema musculoesquelético é submetido a demandas intensas de torque articular "
       "(Moeller et al., 2022; Perry; Rosen; Burns, 2007): a contração dos flexores e abdutores para vencer a gravidade "
       "induz à fadiga precoce e eleva o risco de distúrbios osteomusculares relacionados ao trabalho, e, com as mãos "
       "acima da linha dos ombros, intensifica-se a compressão subacromial sobre os tendões do manguito rotador. Em "
       "condição estática ou semiestática, o momento gravitacional sobre o conjunto braço-antebraço é proporcional ao "
       "seno da elevação θ (Figura 2) e atinge o pico a 90°, com o segmento perpendicular à gravidade (Grazi et al., "
       "2020; Palazzi et al., 2022).",
       notas=["U: fundido com p028 e p029"])
    ed("p028", "2.1", "excluir", "No trabalho com as mãos acima da linha", notas=["U: conteúdo em p027"])
    ed("p029", "2.1", "excluir", "Em condição estática ou semiestática", notas=["U: conteúdo em p027"])
    ed("p035", "2.2", "reescrever", "Avanços na robótica e na biomecânica",
       "Impulsionados por avanços em robótica e biomecânica (Gull; Bai; Bak, 2020), os exoesqueletos de membro "
       "superior servem à reabilitação de sequelas neurológicas (Barsotti et al., 2015; Bouteraa; Ben Abdallah, 2016; "
       "Zeiaee et al., 2017) e à redução da sobrecarga física no trabalho (Moeller et al., 2022; Spada et al., 2017). "
       "Quanto à fonte de energia (Figura 3), são ativos (Perry; Rosen; Burns, 2007; Rahman et al., 2015), passivos ou "
       "semipassivos (Grazi et al., 2020), e, no apoio ao ombro em contexto ocupacional, predominam os passivos, cujo "
       "estado da arte é sistematizado por Reyes et al. (2023). Nos ativos, o desempenho depende também da "
       "instrumentação que estima a intenção de movimento, como unidades inerciais num protótipo de baixo custo (Atia "
       "et al., 2018) ou sua fusão com eletromiografia e rastreadores de realidade virtual (Obukhov et al., 2025); nos "
       "passivos, a assistência fica determinada no projeto do mecanismo, o que dá ao modelo preditivo um peso que ele "
       "não teria num sistema controlado.",
       estilo_="Normal", notas=["U: fundido com p036 e p037", "estilo: primeiro parágrafo passa a parágrafo comum"])
    ed("p036", "2.2", "excluir", "Quanto à fonte de energia, os exoesqueletos", notas=["U: conteúdo em p035"])
    ed("p037", "2.2", "excluir", "Nos dispositivos ativos, o desempenho", notas=["U: conteúdo em p035"])
    ed("p041", "2.2", "reescrever", "Os efeitos documentados têm direção",
       "Os efeitos documentados têm direção consistente, mas magnitude variável, e não são automáticos: na revisão de "
       "Moeller et al. (2022), a atividade de deltoide e trapézio cai na maioria dos 35 estudos, mas aparecem efeitos "
       "indesejados quando o ajuste do dispositivo não corresponde à tarefa; Kim et al. (2018a) relatam redução de até "
       "45% no pico de atividade muscular do ombro em tarefas simuladas de furar e montar acima da cabeça, com queda no "
       "tempo de execução e aumento no número de erros, e efeitos não previstos sobre a cinemática do ombro, o "
       "equilíbrio postural e a carga na coluna (Kim et al., 2018b). Esses resultados sugerem que o benefício depende "
       "menos da magnitude do torque do que de sua distribuição angular: o requisito de projeto passa a ser uma curva "
       "τ(θ), e não um valor isolado de torque máximo.",
       notas=["U: recebe p075 (Kim et al.)", "C: meta-análise de Bär et al. (2021) citada só no capítulo 1"])

    # ------------------------------------------------------------------ 2.2 (antigas 2.3, 2.4 e 2.7)
    ed("p043", "2.3", "reescrever", "A compensação de gravidade é problema clássico",
       "A compensação de gravidade é problema clássico da síntese de mecanismos. Arakelian (2016) agrupa as soluções em "
       "contrapesos, molas e força de um atuador auxiliar, e Nguyen (2026) atualiza o panorama das alternativas "
       "estritamente passivas e de seus limites. Herder (2001) formaliza os sistemas de energia nula, em que a soma das "
       "energias potenciais gravitacional e elástica é constante em toda a faixa de movimento, e mostra que o "
       "balanceamento perfeito exige molas de comprimento livre nulo, obtidas na prática por arranjos de cabo e polia; "
       "Wu, Wang e Du (2016) aplicam o princípio a um exoesqueleto de membro superior e relatam redução de 34,6% no "
       "consumo de potência em relação à configuração não balanceada.",
       notas=["U: recebe p077 e parte de p078 (antiga 2.7)"])
    ed("p044", "2.3", "reescrever", "Na US 9.889.554 B2 (van Engelhoven",
       "Em exoesqueletos vestíveis, o contrapeso é inviável, e predomina a solução elástica, com cabos, polias ou cames "
       "que moldam a curva de torque. O balanceamento perfeito não é o alvo: o empacotamento, o curso admissível da "
       "mola e a exigência de anular o suporte com o braço baixado tornam o problema um projeto restrito, que busca a "
       "melhor aproximação de um perfil desejado, com o torque dado pelo produto da força elástica, função da extensão "
       "da mola, pelo braço de momento, ambos dependentes da configuração de forma não linear.",
       notas=["U: recebe o fim de p043 e de p078", "a descrição do exoesqueleto 1 que estava aqui passou para p051 (2.3)"])
    ed("p045", "2.3", "excluir", "Na EP 3 504 033 B1 (Mizera et al., 2023), o elemento",
       notas=["U: descrição do exoesqueleto 2 passou para p060 (2.3)"])
    ed("p046", "2.3", "excluir", "Nenhum dos dois documentos, contudo",
       notas=["C: a falta de escala nas curvas está na seção 2.5 e na Figura 8"])
    ed("p048", "2.4", "reescrever", "O mapeamento da curva torque × ângulo",
       "O mapeamento da curva torque × ângulo permite alinhar o perfil de suporte à curva anatômica de carga do braço "
       "(Okabe; Brittes; Brito, 2026). Esses autores usaram curvas de patente, entre elas as das três patentes estudadas "
       "aqui, como leis de torque prescritas numa junta de um modelo multicorpos, sem representar a geometria dos "
       "mecanismos, e fixaram em 30 N·m o máximo das curvas baseadas na US 9.737.374 B2, na US 9.889.554 B2 e na "
       "Figura 17 da EP 3 504 033 B1; este trabalho reconstrói a geometria e lê as ordenadas de outro modo: a da US "
       "9.889.554 B2, sem unidade declarada (seção 4.6), e a da Figura 16 da EP 3 504 033 B1, como razão entre o torque "
       "do dispositivo e o do peso (seção 3.9).",
       estilo_="Normal", notas=["U: fundido com p049", "a comparação do pico (70° contra 99,8°) passou para p292 (4.2)"])
    ed("p049", "2.4", "excluir", "Okabe, Brittes e Brito (2026) usaram curvas", notas=["U: conteúdo em p048 e p292"])

    # ------------------------------------------------------------------ 2.3 (antiga 2.6)
    ed("p051", "2.5", "reescrever", "O membro superior tem arquitetura anatômica complexa",
       "Três arquiteturas comerciais consolidaram soluções distintas. As patentes não citam os nomes comerciais, e a "
       "associação de cada produto à sua patente não pôde ser conferida (seção 3.1); as Figuras 4 a 6 reproduzem os "
       "desenhos das patentes, e não os produtos. O shoulderX, desenvolvido na Universidade da Califórnia em Berkeley, "
       "usa o gerador de torque da US 9.889.554 B2 (van Engelhoven; Kazerooni, 2018), mecanismo do exoesqueleto 1 "
       "(Figura 4): uma mola traciona um cabo sobre uma polia do elo que acompanha o braço, e, abaixo de um ângulo de "
       "transição (⟨i⟩toggle angle⟨/i⟩), uma protuberância junto à junta restringe o gerador de força, e o torque cai a "
       "um valor residual, o que devolve ao braço a liberdade de movimento.",
       notas=["U: o título da antiga 2.5 passou a 2.3; este parágrafo recebe p055 e p044",
              "o conteúdo de compatibilidade que estava aqui passou para p077 (2.4)"])
    ed("p052", "2.5", "excluir", "Näf et al. (2018) revisam nove categorias", notas=["U: conteúdo em p077 (2.4)"])
    ed("p053", "2.5", "excluir", "A EP 3 504 033 B1 trata a compatibilidade", notas=["U: conteúdo em p078 (2.4)"])
    ed("p055", "2.6", "excluir", "Três arquiteturas comerciais consolidaram", notas=["U: conteúdo em p051"])
    ed("p060", "2.6", "reescrever", "O Paexo, da Ottobock, emprega",
       "O Paexo, da Ottobock, emprega um elemento elástico sobre um braço de alavanca ajustável, com suporte máximo "
       "perto da horizontal e nulo com o braço junto ao corpo (Mizera et al., 2023), e o IX Shoulder Air, comercializado "
       "pela suitX, unidade da Ottobock, é seu sucessor (Exoskeleton Report, [202-]). Na EP 3 504 033 B1 (Mizera et al., "
       "2023), mecanismo do exoesqueleto 2 (Figura 5), o elemento elástico liga uma barra apoiada na pelve diretamente "
       "a uma alavanca solidária ao braço, sem cabo nem polia. A faixa sem torque com o braço baixado vem de um "
       "elemento de encosto junto à articulação, no qual o elástico se apoia a partir de um ângulo ajustável: na "
       "posição preferida pela patente, com esse elemento sobre o eixo de rotação, as forças dos dois trechos do "
       "elástico passam pelo eixo e não produzem torque, embora o elástico continue tracionado. Como não há o arranjo "
       "de cabo e polia que aproxima a mola do comprimento livre nulo (Herder, 2001), o perfil de torque resulta da "
       "variação simultânea do comprimento do elástico e do braço de alavanca com o ângulo.",
       notas=["U: recebe p045 e p079"])
    ed("p064", "2.6", "reescrever", "Nota: a Figura 22 da patente foi girada",
       "Nota: a Figura 22 da patente foi girada para a orientação de leitura. O atuador passivo 26 é uma mola de tração "
       "na Figura 1 da patente e um cabo ou fio elástico na Figura 18 da patente. Os circuitos do modelo sobre a Figura "
       "22 da patente estão na Figura 12.",
       notas=["F: a ligação entre os componentes 6, 8, 10, 16, 18 e 20 está na chave da figura"])
    ed("p065", "2.6", "reescrever", "O Airframe, da Levitate Technologies",
       "O Airframe, da Levitate Technologies, adota um sistema adaptativo de apoio, em que o elemento elástico é "
       "engajado progressivamente à medida que o braço se eleva, e a carga é transferida ao tronco e à cintura pélvica "
       "(Doyle, 2017). Na US 9.737.374 B2, mecanismo do exoesqueleto 3 (Figura 6), um cabo de ancoragem se enrola numa "
       "polia solidária a um came de raio variável, que converte a força de uma mola em torque no ombro.",
       notas=["U: recebe a descrição do exoesqueleto 3 que estava em p008"])
    ed("p069", "2.6", "reescrever", "Nota: na chave, os numerais de 636 a 562",
       "Nota: na chave, os numerais de 636 a 562 seguem o caminho da força, da mola ao suporte do tronco. O esquema da "
       "transmissão está na Figura 7c; o circuito do cabo de ancoragem e o contorno do came sobre a Figura 14D da "
       "patente, na Figura 13; e o fundo do canal do came, na Figura 14.",
       notas=["F: o movimento dos cabos ao baixar o braço está na Figura 7c e na sua nota"])
    ed("p075", "2.6", "excluir", "A avaliação experimental mostra, contudo", notas=["U: conteúdo em p041 (2.1)"])

    # ------------------------------------------------------------------ 2.4 (antiga 2.5)
    ed("p077", "2.7", "reescrever", "A síntese de um perfil de torque por meio de molas",
       "O complexo do ombro é modelável como junta de três graus de rotação cujo centro glenoumeral se desloca durante a "
       "elevação (Gopura; Kiguchi, 2009; Shen; Ferguson; Rosen, 2020), e os desalinhamentos entre os eixos da estrutura "
       "e as articulações biológicas geram hiperestaticidade e, com ela, forças parasitas de cisalhamento e pressão "
       "excessiva nos apoios (Zeiaee et al., 2017). Näf et al. (2018) revisam nove categorias de estratégias de "
       "compensação de desalinhamento, e Yoon et al. (2022) mostram que otimizar a posição das juntas de um exoesqueleto "
       "de ombro reduz a força de interação e o volume ocupado pela estrutura.",
       notas=["U: conteúdo das antigas p051 e p052; o de Herder (antiga 2.7) passou para p043"])
    ed("p078", "2.7", "reescrever", "Wu, Wang e Du (2016) aplicam o princípio",
       "A EP 3 504 033 B1 liga o apoio do braço à barra por uma única articulação, cujo eixo não coincide com o de "
       "abdução do ombro, e a barra, que pode girar em relação ao cinto pélvico, leva a reação à pelve, o que, segundo "
       "a patente, evita a compressão de partes moles e das costelas (Mizera et al., 2023). Os três modelos deste "
       "trabalho são planos e fazem o braço girar em torno do eixo do mecanismo, sem desalinhamento (seção 3.3).",
       notas=["U: conteúdo da antiga p053, com a hipótese de compatibilidade adotada nos modelos",
              "o conteúdo de Wu, Wang e Du que estava aqui passou para p043 e p044"])
    ed("p079", "2.7", "excluir", "No exoesqueleto 2, não há o arranjo de cabo", notas=["U: conteúdo em p060 (2.3)"])

    # ------------------------------------------------------------------ 2.5 (antigas 2.8 e 2.9)
    ed("p081", "2.8", "reescrever", "O cálculo do torque gravitacional e a composição",
       "Os parâmetros inerciais de braço, antebraço e mão vêm de de Leva (1996), que ajusta os dados de Zatsiorsky e "
       "Seluyanov, obtidos por varredura de raios gama, aos centros articulares usuais em biomecânica, e não aos "
       "marcos ósseos originais, em frações da massa corporal e do comprimento do segmento, o que permite escalar o "
       "modelo para o indivíduo de referência; como esses parâmetros são dados no centro de massa de cada segmento, seu "
       "transporte ao eixo da junta usa o teorema dos eixos paralelos, ou de Steiner (Equação (1), seção 3.2).",
       notas=["U: fundido com p082", "C: frase de abertura genérica retirada"])
    ed("p082", "2.8", "excluir", "Como tais parâmetros são fornecidos", notas=["U: conteúdo em p081"])
    ed("p084", "2.9", "reescrever", "Quando os parâmetros construtivos não são divulgados",
       "Sem os parâmetros construtivos, resta identificá-los pelo que a patente publica: curvas com abscissa em graus e "
       "ordenada sem unidade declarada e, na EP 3 504 033 B1, sem valores (Figura 8). Elas permitem ajustar a forma do "
       "perfil, mas não convertê-lo em newton-metro sem dado adicional documentado.",
       estilo_="Normal", notas=["C: redação condensada; o título da antiga 2.9 foi retirado"])
    ed("p089", "2.9", "reescrever", "O procedimento usual é o ajuste por mínimos quadrados",
       "O ajuste usual é por mínimos quadrados contra os pontos extraídos da curva, sob restrições geométricas e de "
       "projeto explícitas, avaliado pela raiz do erro quadrático médio e pelo coeficiente de determinação. Dois "
       "cuidados evitam um exercício circular: separar a identificação do uso, congelando os parâmetros antes de "
       "avaliar o modelo, e classificar cada grandeza quanto à origem (medida, de literatura, identificada, derivada ou "
       "assumida), para que nenhum parâmetro ajustado seja apresentado como medida.",
       notas=["C: redação condensada; os dois critérios ficam"])
    ed("p091", "2.10", "reescrever", "A literatura revisada avalia, predominantemente",
       "A literatura revisada avalia dispositivos já construídos, por eletromiografia e questionários, ou otimiza "
       "mecanismos concebidos pelos próprios autores. Falta uma comparação quantitativa, construída a partir da "
       "documentação pública de patente, entre os mecanismos passivos que chegaram ao mercado; é essa a contribuição "
       "pretendida por este trabalho.",
       notas=["C: lacuna em formulação direta"])
