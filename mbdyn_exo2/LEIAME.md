# Exo 2 no MBDyn

Modelo multicorpos do exoesqueleto 2 (EP 3 504 033 B1: elástico, alavanca e elemento 78) para o MBDyn. É um trabalho separado do TCC: nenhum arquivo do texto foi alterado.

## Situação

| Etapa | Situação |
| --- | --- |
| Dados de entrada contra `torque_model_ottobock.py`, 1801 ângulos | Conferidos: diferença máxima de 8,4·10⁻¹⁵ N·m no torque do elástico, mesmo regime em todos os ângulos |
| Leitor de resultados do `validar.py` | Testado com arquivos sintéticos: aprova o caso correto e reprova um erro plantado de 0,001 N·m |
| Sintaxe dos `.mbd` | Escrita com o manual do commit `ef838837` do `develop` e comparada com os testes do MBDyn. **Ainda não passou pelo executável** |
| Varreduras e dinâmica no MBDyn | **Ainda não executadas**. Não há resultado do MBDyn nesta pasta |

## Modelo

- Origem na articulação 20 (pivô O), x anterior, y para cima. θ = 0° com o braço pendente e 90° na horizontal, como no TCC.
- **Tronco:** nó estático engastado, com a ancoragem A.
- **Braço:** um nó com quatro corpos, que são braço, antebraço e mão (De Leva, 1996) e o braço do exoesqueleto (CAD). O pino P e o elemento 78 são pontos fixos nele.
- **Elástico:** um `rod` por regime, com força K·(ℓ − ℓ₀) só em tração.
  - Regime I: de A a P, com comprimento de referência ℓ₀.
  - Regime II: de A ao 78, com comprimento de referência ℓ₀ − d, em que d é o trecho fixo entre o 78 e P. Equivale ao pino sem atrito do modelo estático.
- **Troca de regime:** calculada a cada passo pelo sinal de (P − A) × (C78 − A). O ângulo de transição não é imposto e deve aparecer perto de 24,5°.

Hipóteses herdadas do TCC: K = K40 = 2,55 N/mm é hipótese de projeto, não medida; ℓ₀ = 300,75 mm vem do espaçamento entre as curvas da Figura 16 da patente; o 78 é pontual e sem atrito; a barra 18 gira com o braço. Não há amortecimento no elástico, porque não há dado para ele.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `gerar_parametros.py` | Gera `parametros.set` a partir do modelo em Python, em SI. Aceita `--curva` e `--k` |
| `exo2_comum.set`, `exo2_nos.inc`, `exo2_elementos.inc` | Rótulos, nós, lei do elástico, corpos e gravidade, comuns aos três casos |
| `varredura_elastico.mbd` | Varredura estática de 0° a 180° sem gravidade: torque do elástico |
| `varredura_total.mbd` | A mesma varredura com gravidade: elástico mais peso |
| `dinamica_livre.mbd` | Braço solto em 60°, 5 s. É verificação numérica, não movimento humano: não há músculo, atrito nem batente, e a oscilação chega a θ = −36,6° na integração de referência |
| `validar.py` | Roda os três casos e compara com o Python |

## Como rodar

O MBDyn é distribuído em código-fonte em <https://public.gitlab.polimi.it/DAER/mbdyn>, com instruções de compilação no `README.md` e no manual de instalação. Com o executável pronto:

```bash
cd mbdyn_exo2
python gerar_parametros.py
python validar.py --so-entrada      # não precisa do MBDyn
python validar.py --mbdyn /usr/local/mbdyn/bin/mbdyn
```

Os resultados ficam em `saida/` (`validacao.json`, `validacao.png` e os arquivos do MBDyn).

Critérios de aceitação, fixados antes de rodar: torque com diferença menor que 10⁻⁵ N·m em todos os ângulos; comprimento do elástico menor que 10⁻⁸ m; mesmo número de passos no regime II; trajetória com diferença menor que 0,05° da integração independente; energia constante a menos de 0,1 % da amplitude da energia potencial.
