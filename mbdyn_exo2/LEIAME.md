# Exo 2 no MBDyn

Modelo multicorpos do exoesqueleto 2 (EP 3 504 033 B1: elástico, alavanca e elemento 78) para o MBDyn. É um trabalho separado do TCC: nenhum arquivo do texto foi alterado.

## Resultado

Os três casos rodaram no MBDyn (`develop`, commit `ef838837`) e coincidem com o modelo em Python. Números em `resultados/validacao.json`, gráfico em `resultados/validacao.png`.

| Verificação | Resultado | Critério |
| --- | --- | --- |
| Dados de entrada contra `torque_model_ottobock.py`, 1801 ângulos | 8,4·10⁻¹⁵ N·m | 10⁻⁹ N·m |
| Torque do elástico, varredura de 0° a 180° | diferença máxima de 1,4·10⁻⁹ N·m | 10⁻⁵ N·m |
| Torque do elástico mais peso, varredura de 0° a 180° | diferença máxima de 1,0·10⁻⁸ N·m | 10⁻⁵ N·m |
| Transição entre os regimes | entre 24,5° e 24,6°, com 246 passos no regime II nos dois modelos | mesmo número de passos |
| Braço solto em 60°, 5 s, contra integração independente | diferença máxima de 3,0·10⁻⁴ graus | 0,05° |
| Conservação da energia | desvio de 2,0·10⁻⁶ da amplitude da energia potencial | 10⁻³ |

Os critérios foram fixados antes da primeira execução. Ensaios complementares, feitos em cópias da pasta:

- **Outras curvas:** com ℓ₀ das curvas pontilhada e contínua, os três casos também passam. Na pontilhada, a força do elástico zera em 166,2° e fica zero até o fim, como no modelo estático.
- **Modelo errado:** com o elemento 78 ignorado (regime I sempre ativo), o validador reprova as duas varreduras e a dinâmica. A diferença de torque chega a 2,9 N·m em θ = 0°.
- **Passo de tempo:** soltando o braço de 20°, sem cruzar a transição, o erro cai 4,00 vezes a cada redução do passo à metade (segunda ordem). Soltando de 60°, cai 4,1 e 3,2 vezes, porque a quina do torque na transição ocorre no meio de um passo.

**O que isso prova e o que não prova.** A concordância mostra que o MBDyn e o Python resolvem o mesmo modelo. Não é validação experimental, e não reduz a incerteza de K, de ℓ₀ nem das massas.

## Elevação do braço com e sem o exo

Movimento imposto: o braço sobe de 0° a 90°, fica 1 s parado e desce no mesmo tempo da subida. **O movimento é hipótese, não dado medido.** O perfil é um polinômio de 5º grau com velocidade e aceleração nulas nas pontas, e a duração foi variada para mostrar o quanto ela pesa. "Sem o exo" tem só o membro humano, sem o elástico e sem o braço do exo. Números em `resultados/elevacao.csv`, gráfico em `resultados/elevacao.png`.

| Grandeza | Subida em 1 s, sem / com | 2 s, sem / com | 4 s, sem / com |
| --- | --- | --- | --- |
| Torque sustentando o braço a 90° (N·m) | 10,55 / 6,37 | 10,55 / 6,37 | 10,55 / 6,37 |
| Torque médio em módulo no ciclo (N·m) | 7,65 / 4,42 | 7,08 / 4,18 | 6,69 / 4,09 |
| Redução do torque médio | 42,2 % | 40,9 % | 38,8 % |
| Trabalho do ombro na subida (J) | 10,55 / 6,14 | 10,55 / 6,14 | 10,55 / 6,14 |

- **A redução a 90° não é um achado.** Ela vem de K40, escolhido para cobrir 40 % do peso nesse ângulo. Fica em 39,6 % porque o braço do exo acrescenta peso.
- **O maior torque é o de sustentação nas três durações.** Na subida em 1 s, o torque cai antes do topo porque o braço já está desacelerando.
- **Com o braço abaixado, o exo atrapalha.** Em 0° ele empurra o braço para cima e o ombro precisa fazer 1,47 N·m para baixo. No modelo estático, o módulo do torque do ombro fica maior com o exo do que sem ele abaixo de 3,9°. A causa é o elemento 78 fora do eixo (p = 7,754 mm no CAD); com p = 0, configuração preferida pela patente, o torque antes do contato é nulo.
- **Conferência:** contra o cálculo em Python (inércia, elástico e peso), a diferença máxima é de 0,0074 N·m, na subida em 1 s, para um critério de 0,01. O trabalho na subida coincide com a variação da energia potencial.

Limites: o torque é o momento resultante no ombro, não a força de cada músculo. O modelo é plano, com cotovelo estendido, mão vazia, tronco fixo e centro do ombro fixo, sem atrito nem perdas no elástico.

Dois ajustes numéricos foram necessários. As reações têm um transitório nos primeiros 0,04 s (seção 4.1.3 do manual do MBDyn), então o braço fica 0,2 s parado antes do movimento e esse trecho fica fora da análise. O passo foi reduzido de 1 ms para 0,25 ms, porque com 1 ms a subida em 1 s tinha erro de 0,030 N·m e não passava no critério.

## Modelo

- Origem na articulação 20 (pivô O), x anterior, y para cima. θ = 0° com o braço pendente e 90° na horizontal, como no TCC.
- **Tronco:** nó estático engastado, com a ancoragem A.
- **Braço:** um nó com quatro corpos, que são braço, antebraço e mão (De Leva, 1996) e o braço do exoesqueleto (CAD). O pino P e o elemento 78 são pontos fixos nele.
- **Elástico:** um `rod` por regime, com força K·(ℓ − ℓ₀) só em tração.
  - Regime I: de A a P, com comprimento de referência ℓ₀.
  - Regime II: de A ao 78, com comprimento de referência ℓ₀ − d, em que d é o trecho fixo entre o 78 e P. Equivale ao pino sem atrito do modelo estático.
- **Troca de regime:** calculada a cada passo pelo sinal de (P − A) × (C78 − A). O ângulo de transição não é imposto.

Hipóteses herdadas do TCC: K = K40 = 2,55 N/mm é hipótese de projeto, não medida; ℓ₀ = 300,75 mm vem do espaçamento entre as curvas da Figura 16 da patente; o 78 é pontual e sem atrito; a barra 18 gira com o braço. Não há amortecimento no elástico, porque não há dado para ele.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `gerar_parametros.py` | Gera `parametros.set` a partir do modelo em Python, em SI. Aceita `--curva` e `--k` |
| `exo2_comum.set`, `exo2_nos.inc` | Rótulos, nós e lei do elástico |
| `membro_elementos.inc` | Tronco, membro humano e gravidade: valem com e sem o exo |
| `exo2_elementos.inc` | Só o exo: elástico nos dois regimes e braço do exo |
| `varredura_elastico.mbd` | Varredura estática de 0° a 180° sem gravidade: torque do elástico |
| `varredura_total.mbd` | A mesma varredura com gravidade: elástico mais peso |
| `dinamica_livre.mbd` | Braço solto em 60°, 5 s. É verificação numérica, não movimento humano: não há músculo, atrito nem batente, e a oscilação chega a θ = −36,6° na integração de referência |
| `validar.py` | Roda os três casos acima e compara com o Python |
| `elevacao_com_exo.mbd`, `elevacao_sem_exo.mbd` | Elevação com movimento imposto |
| `elevacao_movimento.set`, `elevacao_junta.inc` | Ângulo, tempos e perfil do movimento |
| `elevacao.py` | Roda a elevação nas durações pedidas, confere e gera tabela e figura |

## Como rodar

Com o MBDyn instalado:

```bash
cd mbdyn_exo2
python gerar_parametros.py          # opções: --curva, --k
python validar.py --so-entrada      # não precisa do MBDyn
python validar.py --mbdyn CAMINHO/bin/mbdyn
python elevacao.py --mbdyn CAMINHO/bin/mbdyn --theta 90 --duracoes 1 2 4
```

A saída completa fica em `saida/`, que não é versionada.

## Como compilar o MBDyn

Passos usados no Ubuntu 24.04 (cerca de 8 minutos com 4 núcleos). O repositório oficial é <https://public.gitlab.polimi.it/DAER/mbdyn>. Aqui o mesmo commit foi obtido de uma cópia no GitHub, `Maarrk/mbdyn`, conferida pelo registro do repositório oficial de manuais, `mmorandi/MBDyn-manuals`.

```bash
sudo apt-get install gfortran libtool libltdl-dev pkg-config bison flex libsuitesparse-dev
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
