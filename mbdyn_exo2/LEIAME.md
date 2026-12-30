# Exo 2 no MBDyn

Modelo multicorpos do exoesqueleto 2 (EP 3 504 033 B1: elástico, alavanca e elemento 78) para o MBDyn. É um trabalho separado do TCC: nenhum arquivo do texto foi alterado.

## Resultado

Os três casos rodaram no MBDyn (`develop`, commit `ef838837`) e coincidem com o modelo em Python. Números em `resultados/validacao.json`, gráfico em `resultados/validacao.png`.

| Verificação | Resultado | Critério |
| --- | --- | --- |
| Dados de entrada contra `torque_model_ottobock.py`, 1801 ângulos | 8,4·10⁻¹⁵ N·m | 10⁻⁹ N·m |
| Torque do elástico, varredura de 0° a 180° | diferença máxima de 4,4·10⁻⁹ N·m | 10⁻⁵ N·m |
| Torque do elástico mais peso, varredura de 0° a 180° | diferença máxima de 4,4·10⁻⁹ N·m | 10⁻⁵ N·m |
| Transição entre os regimes | entre 24,5° e 24,6°, com 246 passos no regime II nos dois modelos | mesmo número de passos |
| Braço solto em 60°, 5 s, contra integração independente | diferença máxima de 8,6·10⁻⁴ graus | 0,05° |
| Conservação da energia | desvio de 4,3·10⁻⁶ da amplitude da energia potencial | 10⁻³ |

Os critérios foram fixados antes da primeira execução. Ensaios complementares, feitos em cópias da pasta:

- **Outras curvas:** com ℓ₀ das curvas pontilhada e contínua, os três casos também passam. Na pontilhada, a força do elástico zera em 166,1° e fica zero até o fim, como no modelo estático.
- **Modelo errado:** com o elemento 78 ignorado (regime I sempre ativo), o validador reprova as duas varreduras e a dinâmica. A diferença de torque chega a 2,9 N·m em θ = 0°.
- **Passo de tempo:** soltando o braço de 20°, sem cruzar a transição, o erro cai 4,00 vezes a cada redução do passo à metade (segunda ordem). Soltando de 60°, cai 3,7 e 4,1 vezes, porque a quina do torque na transição ocorre no meio de um passo.
- **Junta do cotovelo:** com o antebraço dobrado a 90° e o braço na horizontal, sem o exo, o ombro sustenta 7,652 N·m, igual ao calculado à mão, e o momento no cotovelo é nulo, porque o antebraço fica na vertical.

**O que isso prova e o que não prova.** A concordância mostra que o MBDyn e o Python resolvem o mesmo modelo. Não é validação experimental, e não reduz a incerteza de K, de ℓ₀ nem das massas.

## Elevação do braço com e sem o exo

Movimento imposto: a partir do repouso, o braço sobe de 0° a 180°, fica 1 s parado e desce no mesmo tempo da subida. **O movimento é hipótese, não dado medido.** O perfil é um polinômio de 5º grau com velocidade e aceleração nulas nas pontas, e a duração foi variada para mostrar o quanto ela pesa. "Sem o exo" tem só o membro humano, sem o elástico e sem o braço do exo. Números em `resultados/elevacao.csv`, gráfico em `resultados/elevacao.png`, posições em `resultados/poses.png` e animação em `resultados/movimento.gif`.

| Grandeza | Subida em 2 s, sem / com | 4 s, sem / com | 8 s, sem / com |
| --- | --- | --- | --- |
| Maior torque do ombro (N·m) | 10,69 / 6,39 | 10,56 / 6,46 | 10,55 / 6,53 |
| Ângulo do maior torque | 81° / 83° | 88° / 101° | 89° / 104° |
| Torque médio em módulo no ciclo (N·m) | 3,69 / 2,52 | 3,85 / 2,62 | 4,05 / 2,79 |
| Redução do torque médio | 31,8 % | 31,9 % | 31,2 % |
| Trabalho do ombro na subida (J) | 21,10 / 13,52 | 21,10 / 13,52 | 21,10 / 13,52 |
| Maior momento no cotovelo (N·m) | 2,97 / 2,97 | 2,90 / 2,90 | 2,90 / 2,90 |
| Maior momento no punho (N·m) | 0,31 / 0,31 | 0,30 / 0,30 | 0,30 / 0,30 |

- **O tamanho da redução perto de 90° não é um achado.** Ele vem de K40, escolhido para cobrir 40 % do peso a 90°.
- **O exo não alivia cotovelo nem punho.** Ele só age no ombro, e os momentos nas outras juntas são iguais com e sem o exo.
- **Nas pontas do movimento, o exo atrapalha.** Com o braço parado em 0°, ele empurra o braço para cima e o ombro precisa fazer 1,47 N·m para baixo; em 180°, 0,20 N·m. No modelo estático, o módulo do torque do ombro fica maior com o exo do que sem ele abaixo de 3,9° e acima de 179,4°. Em 0°, a causa é o elemento 78 fora do eixo (p = 7,754 mm no CAD); com p = 0, configuração preferida pela patente, o torque antes do contato é nulo.
- **Conferência:** contra o cálculo em Python (inércia, elástico e peso), a diferença máxima foi de 0,0018 N·m no ombro, 0,0007 N·m no cotovelo, 0,0001 N·m no punho e 0,00001 N·m na braçadeira, para um critério de 0,01. O trabalho na subida coincide com a variação da energia potencial.

A média inclui a pausa de 1 s no alto, onde o torque é quase nulo. Por isso ela cresce com a duração: a pausa pesa menos no ciclo.

Limites: o torque é o momento resultante em cada junta, não a força de cada músculo. O modelo é plano, com cotovelo e punho estendidos, mão vazia, tronco fixo e centro do ombro fixo, sem atrito nem perdas no elástico. Até 180°, supõe que todo o giro acontece no ombro, sem a parcela da escápula.

Dois ajustes numéricos foram necessários. As reações têm um transitório nos primeiros 0,04 s (seção 4.1.3 do manual do MBDyn), então o braço fica 0,2 s parado antes do movimento e esse trecho fica fora da análise. O passo foi reduzido de 1 ms para 0,25 ms, porque com 1 ms a subida de 0° a 90° em 1 s tinha erro de 0,030 N·m e não passava no critério.

## Modelo

- Origem na articulação 20 (pivô O), x anterior, y para cima. θ = 0° com o braço pendente, 90° na horizontal e 180° na vertical para cima, como no TCC.
- **Tronco:** nó estático engastado, com a ancoragem A na barra 18.
- **Corpos móveis:** braço, antebraço, mão (De Leva, 1996) e braço do exoesqueleto (CAD). Cada um tem o seu nó no próprio centro de massa, com massa e momento de inércia nesse ponto.
- **Juntas:**

| Junta | Liga | O que faz |
| --- | --- | --- |
| Ombro | tronco e braço | Gira; o ângulo é imposto, ou livre em `dinamica_livre.mbd` |
| Cotovelo | braço e antebraço | Ângulo relativo imposto, igual a zero (membro estendido) |
| Punho | antebraço e mão | Ângulo relativo imposto, igual a zero |
| Articulação 20 | barra 18 e braço do exo | Gira livre |
| Braçadeira 12 | braço e braço do exo | Obriga os dois a girar juntos; transmite só momento |

- **Elástico:** um `rod` por regime, com força K·(ℓ − ℓ₀) só em tração. O pino P e o elemento 78 são pontos do braço do exo, sem massa própria.
  - Regime I: de A a P, com comprimento de referência ℓ₀.
  - Regime II: de A ao 78, com comprimento de referência ℓ₀ − d, em que d é o trecho fixo entre o 78 e P. Equivale ao pino sem atrito do modelo estático.
- **Troca de regime:** calculada a cada passo pelo sinal de (P − A) × (C78 − A). O ângulo de transição não é imposto.

Para dobrar o cotovelo ou o punho, troca-se o último `null` da junta em `membro_elementos.inc` por um ângulo em função do tempo. O `elevacao.py` supõe o membro estendido, então a conferência dele deixa de valer nesse caso.

Hipóteses herdadas do TCC: K = K40 = 2,55 N/mm é hipótese de projeto, não medida; ℓ₀ = 300,75 mm vem do espaçamento entre as curvas da Figura 16 da patente; o 78 é pontual e sem atrito; a barra 18 é fixa em relação ao tronco e a articulação 20 fica no centro do ombro. Não há amortecimento no elástico, porque não há dado para ele.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `gerar_parametros.py` | Gera `parametros.set` a partir do modelo em Python, em SI. Aceita `--curva` e `--k` |
| `exo2_comum.set` | Rótulos e grandezas derivadas |
| `membro_nos.inc`, `membro_elementos.inc` | Tronco, braço, antebraço e mão, com cotovelo, punho e gravidade: valem com e sem o exo |
| `exo2_nos.inc`, `exo2_elementos.inc`, `exo2_elastico.inc` | Só o exo: braço do exo, articulação 20, braçadeira e elástico |
| `varredura_elastico.mbd` | Varredura estática de 0° a 180° sem gravidade: torque do elástico |
| `varredura_total.mbd` | A mesma varredura com gravidade: elástico mais peso |
| `dinamica_livre.mbd` | Braço solto em 60°, 5 s. É verificação numérica, não movimento humano: não há músculo, atrito nem batente, e a oscilação chega a θ = −36,6° na integração de referência |
| `validar.py` | Roda os três casos acima e compara com o Python |
| `elevacao_com_exo.mbd`, `elevacao_sem_exo.mbd` | Elevação com movimento imposto |
| `elevacao_movimento.set`, `elevacao_junta.inc` | Ângulo, tempos e perfil do movimento |
| `elevacao.py` | Roda a elevação nas durações pedidas, confere e gera tabela e figura |
| `juntar.py`, `arquivo_unico/` | Gera e guarda a elevação em arquivos `.mbd` únicos, sem `include`, para copiar para qualquer pasta |
| `blender_exo2.py` | Monta no Blender a cena do exo 2 com o movimento calculado pelo MBDyn |
| `animar.py` | Desenha as posições calculadas pelo MBDyn: `poses.png` e `movimento.gif` |

## Como rodar

Só com o MBDyn, sem Python e sem o resto da pasta, bastam os arquivos de `arquivo_unico/`. O cálculo é o mesmo; a saída é gravada a cada 2,5 ms, para os resultados ocuparem 10 vezes menos espaço.

```bash
mbdyn -f exo_2_completo.mbd
# tempo (s) e torque do ombro (N.m), sem os 0,2 s de braço parado
awk '$1==10 && ++n>80 {print (n-1)*2.5e-3, -$13}' exo_2_completo.jnt > torque.txt
```

Os `.mbd` da pasta principal usam `include` e só rodam com os outros arquivos ao lado.

Com o MBDyn instalado:

```bash
cd mbdyn_exo2
python gerar_parametros.py          # opções: --curva, --k
python validar.py --so-entrada      # não precisa do MBDyn
python validar.py --mbdyn CAMINHO/bin/mbdyn
python elevacao.py --mbdyn CAMINHO/bin/mbdyn --theta 180 --duracoes 2 4 8
python animar.py                    # depois de elevacao.py
```

A saída completa fica em `saida/`, que não é versionada.

## Blender

O MBDyn calcula e o Blender só mostra: a cena é montada a partir dos arquivos `.mov`, `.log` e `.out` da simulação.

**Com `blender_exo2.py`:**

1. Deixar na mesma pasta `blender_exo2.py`, `exo_2_completo.mov`, `exo_2_completo.log` e `exo_2_completo.out`.
2. No Blender, aba Scripting, Open, escolher o script e Run Script. Para usar outra simulação, escrever o caminho do `.mov` em `ARQUIVO`.
3. Barra de espaço para ver o movimento em tempo real; Render > Render Animation para gravar `exo_2_completo_blender.mp4`.

O script cria uma cena própria e não mexe nas outras do arquivo aberto. Conferido nas versões 4.2.23 e 5.3.1, sem janela: nos 231 quadros, a posição dos corpos e as pontas do elástico diferem do `.mov` em menos de 10⁻⁷ m. A imagem de amostra (`resultados/blender_amostra.png`) foi feita com o motor Cycles; o script deixa o EEVEE selecionado, que não foi testado por exigir placa de vídeo.

Vêm do MBDyn a posição e o ângulo dos corpos, os comprimentos dos segmentos e os pontos A, P e 78. São só desenho as espessuras, o boneco, o cinto, a braçadeira e a articulação 22. **A cena é um esquema, não a aparência do produto.** O movimento é imposto e por isso é igual com e sem o exo: a diferença está no torque, que se vê em `resultados/elevacao.png`.

**Posição no corpo, por indicação do autor:** os braços sobem no plano das costas (abdução), como nas Figuras 3 e 18 da EP 3 504 033 B1. A barra 18 fica rente às costas em todo o movimento, e a articulação 20 fica atrás do ombro, com o eixo passando pelo centro dele. As contas do MBDyn não mudam, porque o modelo é plano e vertical, com um braço só; o lado esquerdo da cena é o espelho do direito. Duas ressalvas:

- As curvas das Figuras 16 e 17 da patente, usadas no ajuste, são em função da anteversão, com o braço à frente do corpo, e não da abdução.
- As distâncias à coluna foram medidas na Figura 18 da patente, com a barra do CAD como escala (1,05 mm por pixel): a articulação 20 a 187 e 214 mm nos dois lados, e a articulação 22 a 133 e 155 mm. A cena usa 200 e 140 mm. Nessa figura, a articulação 20 fica praticamente na linha do ombro, o que é compatível com a hipótese do modelo de eixos coincidentes; na Figura 3, ela aparece mais perto da coluna.

**Com as peças do CAD:** se houver, ao lado do `.mov`, uma pasta `pecas_cad` com `barra_18.stl`, `barra_ancoragem.stl`, `elemento_8.stl`, `capa_a.stl` e `capa_b.stl` (STL binário, em mm, na posição do Fusion), o script usa essas peças no lugar do exo esquemático. O alinhamento usa os valores do TCC: eixo da articulação 20 em (31,023; 123,596) mm e braço a 7,962° acima da horizontal. Conferência: o centro de massa da malha do elemento 8 cai na origem do corpo do MBDyn com diferença de 0,005 mm. O elástico, o pino P e o elemento 78 não estão no CAD e são desenhados pelo script. As peças não são versionadas.

As capas acompanham o elástico, por indicação do autor: giram em torno da ancoragem A com o trecho do elástico que sai dela, de −4,7° a +0,1° em relação à pose do CAD. Assim o elástico fica dentro delas em todos os ângulos conferidos e só cruza os cerca de 2 mm da parede do topo, que não tem furo no CAD. O modelo do MBDyn não inclui a massa das capas.

Ao girar as peças do CAD com o movimento do modelo, aparecem duas interferências. O modelo do MBDyn não tem contato entre peças, então elas não alteram os resultados:

- **Elemento 8 e barra 18:** o volume comum fica abaixo de 0,02 cm³ entre 60° e 150° e cresce nos extremos, até 0,32 cm³ em 0° e 1,08 cm³ em 180°.
- **Capas e barra 18:** a capa do lado da barra (`capa_b`) entra nela abaixo de 38,3° e acima de 172,8°. O pior caso é em 24,5°, com 4,6 mm e 0,87 cm³.

**Com o add-on BlendyN** (<https://github.com/zanoni-mbdyn/blendyn>, versão 1.3.0): lê os mesmos arquivos e desenha nós, corpos, juntas e elásticos por símbolos. Importou este modelo sem alteração. O ZIP do GitHub instala no Blender 4.2 LTS e é recusado no 5.3.1, porque traz bibliotecas só para Python 3.11 e 3.14.

## Como compilar o MBDyn

Passos usados no Ubuntu 24.04 (cerca de 8 minutos com 4 núcleos). O repositório oficial é <https://public.gitlab.polimi.it/DAER/mbdyn>. Aqui o mesmo commit foi obtido de uma cópia no GitHub, `Maarrk/mbdyn`, conferida pelo registro do repositório oficial de manuais, `mmorandi/MBDyn-manuals`.

```bash
sudo apt-get install build-essential git autoconf automake libtool libltdl-dev \
  pkg-config bison flex gfortran libsuitesparse-dev
git clone https://public.gitlab.polimi.it/DAER/mbdyn.git
cd mbdyn && git checkout ef838837ed541675eebde714af22bf26c50066c3
sh bootstrap.sh
mkdir ../build && cd ../build
../mbdyn/configure --prefix=$HOME/mbdyn --with-lapack=no --enable-octave=no \
  --with-mpi=no --enable-schur=no --with-umfpack \
  CPPFLAGS="-I/usr/include/suitesparse" CXXFLAGS="-O2 -w" CFLAGS="-O2 -w" \
  FFLAGS="-O2 -w -std=legacy"
make -j4 && make install
```
