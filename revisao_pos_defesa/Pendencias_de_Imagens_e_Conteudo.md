# Pendências de imagens e de conteúdo

Decisões e informações que dependem do autor. Nenhum destes itens impede o uso da versão visual; foram deixados fora do texto do TCC porque exigem uma escolha do autor ou um dado que não está nos arquivos recebidos. A ordem é de prioridade.

## 1. Confirmar a correção da Figura 56 para a Figura 62 da US 9.889.554 B2

**Onde:** seção 2.4 (parágrafo sobre Okabe, Brittes e Brito, 2026), seção 3.9 (primeiro parágrafo do exoesqueleto 1), Tabela 1 (linha "Curva de referência") e Figura 8a.

**O que foi feito:** as duas ocorrências de "Figura 56" passaram a "Figura 62". Os 29 pontos de `patent_data.py` vão de 0,44 u.p. em φ<sub>pat</sub> = −60° a 22,82 u.p. em +90,1°, com máximo de 147,31 u.p. em 9,8°. Isso coincide com a curva 280 da Figura 62 da patente (zero em −60°, máximo perto de 147 em cerca de 10°, cerca de 22 em 90°) e não com a Figura 56, que tem outra abscissa (First Angle 193, de 0° a 250°), máximo perto de 113 e valores negativos depois de cerca de 180°. A comparação completa está na seção 4 do relatório de alterações.

**O que falta:** o autor confirmar. Como o autor é coautor do artigo de Okabe, Brittes e Brito (2026), vale verificar também qual figura da patente o artigo usou. A frase da seção 2.4 diz que "os documentos disponíveis não permitem dizer se a diferença vem da figura usada ou da leitura do eixo"; se o artigo tiver usado a Figura 56, essa frase pode ser reescrita com a causa identificada. A versão visual manteve a frase como estava.

**Arquivos antigos do repositório** que ainda citam "Figura 56" e não foram alterados: `tcc/exo3_viabilidade.md`, `tcc/relatorio_fusao.md`, `revisao_defesa/Alteracoes_paragrafo_a_paragrafo.md` e `revisao_defesa/Pendencias_e_Perguntas_ao_Autor.md`.

## 2. Fotografia de contexto: trabalho com as mãos acima da linha do ombro

**Situação:** não incorporada. A orientação da banca pede imagens "da operação" no início, e a Figura 2 mostra só um esquema. Uma fotografia real de trabalho acima da cabeça daria contexto antes da seção 2.1.

**Por que não foi incluída:** os candidatos abaixo foram localizados no Wikimedia Commons, com licença livre, mas o arquivo de imagem não pôde ser baixado nesta sessão (o servidor de arquivos do Commons recusou o acesso automatizado e o host não está liberado na rede do ambiente). Nenhuma imagem gerada por IA foi usada no lugar.

| Arquivo no Wikimedia Commons | Autor | Licença | Conteúdo |
|---|---|---|---|
| [Mig Welding Overhead.jpg](https://commons.wikimedia.org/wiki/File:Mig_Welding_Overhead.jpg) | Prowelder87 | CC BY-SA 4.0 | soldagem MIG acima da cabeça |
| [Drilling the smoke plenum anchor bolts in the ceiling of the West Cavern terminal (CM007, 10-24-2017)](https://commons.wikimedia.org/wiki/File:Drilling_the_smoke_plenum_anchor_bolts_in_the_ceiling_of_the_West_Cavern_terminal._(CM007,_10-24-2017)_(37913457836).jpg) | MTA Capital Construction Mega Projects | CC BY 2.0 | furação em teto |
| [Pvc ceiling installation.jpg](https://commons.wikimedia.org/wiki/File:Pvc_ceiling_installation.jpg) | Bankscoin | CC BY-SA 4.0 | instalação de forro |

**Para incluir:** baixar o arquivo na página indicada, inserir antes da Figura 2 (o que renumera as figuras seguintes, o que o Word faz sozinho ao atualizar os campos) e citar autor, título, licença e endereço na fonte. A CC BY-SA 4.0 exige que uma versão recortada ou alterada da imagem seja distribuída na mesma licença.

## 3. Fotografias dos três produtos comerciais

**Situação:** não incorporadas. As Figuras 1 e 4 a 6 usam os desenhos das patentes, e a Nota da Figura 1 e a seção 2.6 dizem que eles não são fotografias dos produtos.

**Por que não foram incluídas:**
1. as fotografias nos sites dos fabricantes têm direitos reservados;
2. não foi encontrada no Wikimedia Commons fotografia de licença livre do shoulderX, do Paexo ou IX Shoulder Air nem do Airframe;
3. a própria seção 2.6 registra que a associação de cada produto à sua patente não pôde ser conferida, de modo que uma foto do produto poderia não representar o mecanismo modelado.

**Alternativas:**
- pedir autorização de uso à Ottobock/suitX e à Levitate;
- usar fotografias feitas pelo próprio autor, se tiver acesso aos dispositivos;
- para ilustrar só a classe dos exoesqueletos passivos de ombro na seção 2.2, e nunca como os mecanismos estudados, há fotografias livres de outros produtos no Commons: [Ergosanté Exosquelette-13.jpg](https://commons.wikimedia.org/wiki/File:Ergosant%C3%A9_Exosquelette-13.jpg) (ShivaExo; Fabdu30; CC BY-SA 4.0), [Промышленный экзоскелет X-RISE.jpg](https://commons.wikimedia.org/wiki/File:%D0%9F%D1%80%D0%BE%D0%BC%D1%8B%D1%88%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D1%8D%D0%BA%D0%B7%D0%BE%D1%81%D0%BA%D0%B5%D0%BB%D0%B5%D1%82_X-RISE.jpg) (Игорь Ложкин; CC BY-SA 4.0) e [Экзоскелет X-Soft.jpg](https://commons.wikimedia.org/wiki/File:%D0%AD%D0%BA%D0%B7%D0%BE%D1%81%D0%BA%D0%B5%D0%BB%D0%B5%D1%82_X-Soft.jpg) (Игорь Ложкин; CC BY-SA 4.0).

## 4. Imagens dos modelos em CAD

**Situação:** não incorporadas. Os arquivos do Autodesk Fusion e dos modelos dos exoesqueletos 2 e 3 não estão entre os arquivos recebidos, e o original só mostra o CAD através dos circuitos sobrepostos aos desenhos (Figuras 11 a 14 da versão visual).

**Sugestão:** uma figura com os três modelos em CAD lado a lado, na pose de referência, no início da seção 3.1 ou da seção 4.1. Ela mostraria o que a seção 3.1 descreve como "medidas em CAD" e separaria visualmente o desenho da patente da reconstrução do autor.

## 5. Direitos de reprodução dos desenhos das patentes

As Figuras 1, 4, 5, 6 e 8 reproduzem recortes dos desenhos das três patentes, com a figura e o documento de origem citados na fonte de cada uma. Não foi verificada a situação de direitos autorais desses desenhos nem a regra da biblioteca da FCA para reprodução de figuras de patentes. Convém confirmar com o orientador ou com a biblioteca antes do depósito.

## 6. Registro do uso de IA

O arquivo `tcc/uso_de_ia.txt` cobre outubro e novembro de 2026. Esta reestruturação, de dezembro de 2026, foi feita com IA:
- as Figuras 2, 3, 7, 9, 10 e 31 foram desenhadas a partir dos dados do TCC;
- as Figuras 1, 4, 5, 6 e 8 foram recortadas dos desenhos das patentes e receberam chaves de leitura;
- as Tabelas 1, 2 e 22 foram compostas a partir do texto do TCC;
- houve 24 intervenções no texto, descritas no relatório de alterações.

A segunda revisão, de redução do texto descritivo (versão enxuta, também de dezembro de 2026), foi feita com IA: 62 parágrafos editados (33 reescritos, 16 com trechos substituídos, 12 removidos e 1 com troca de estilo) e as Figuras 6 e 7 redesenhadas, como descreve `Comparacao_Antes_e_Depois.md`.

A terceira revisão, de redução do texto corrido dos capítulos 1 a 5 (versão superenxuta, também de dezembro de 2026), foi feita com IA: 480 edições em três etapas e uma tabela nova, a Tabela 1, composta a partir do texto do TCC, como descreve `Relatorio_reducao_textual.md`. Com ela, as tabelas seguintes foram renumeradas, e as Tabelas 1, 2 e 22 citadas acima são, na versão superenxuta, as Tabelas 2, 3 e 23.

As legendas dizem "elaborada pelo autor", convenção da ABNT para figuras feitas para o próprio trabalho. Cabe ao autor decidir como registrar essa participação: atualizar o registro e, se o curso exigir, declarar no TCC.

## 7. Declaração da folha de rosto

A folha de rosto mantém "ESTE EXEMPLAR CORRESPONDE À VERSÃO DA MONOGRAFIA ENTREGUE À BANCA ANTES DA DEFESA.". A versão final, depois da defesa de 26/11/2026, costuma trazer outra declaração, no texto exigido pelo curso, e o texto não foi alterado porque depende dessa regra.

## 8. Paginação e aparência no Word

A paginação das listas e do sumário veio da renderização no LibreOffice, que não desenha as equações deste documento (nem no original). Ao abrir o arquivo, o Word pergunta se deve atualizar os campos: é preciso aceitar. Depois, convém conferir:
1. as listas de figuras e de tabelas e o sumário;
2. o espaço em branco no fim das páginas que antecedem as figuras grandes (Figuras 1, 4, 5 e 6), porque a legenda fica presa à imagem e a figura inteira passa para a página seguinte quando não cabe;
3. a Tabela 22, a única nova que pode quebrar entre páginas, e que repete o cabeçalho na página seguinte.

O mesmo vale para a versão enxuta, que tem 94 páginas na renderização do LibreOffice (a visual tem 96). Na versão com marcas, listas e sumário estão com a paginação da versão visual: depois de aceitar as marcas, é preciso atualizar os campos outra vez.

A versão superenxuta tem 83 páginas na renderização do LibreOffice, e o mesmo procedimento vale para ela. Nela, a tabela do item 3 é a Tabela 23. A Tabela 1, nova, também quebra entre páginas (da 27 para a 28 no LibreOffice), com o cabeçalho repetido e sem partir linhas.

## 9. Trechos descritivos condensados na versão enxuta

A versão visual deixava ao autor a condensação dos trechos abaixo. A versão enxuta a executou, junto com os demais cortes de texto descritivo dos capítulos 2 e 3. Na versão com marcas, cada edição pode ser aceita ou recusada no Word, e `Comparacao_Antes_e_Depois.md` mostra cada parágrafo antes e depois, com o destino da informação retirada.

| Trecho | Na versão enxuta |
|---|---|
| Seção 3.1, parágrafos do exoesqueleto 3 e do came | fundidos num só (edições E17 e E18). O caminho dos cabos passou para a chave da Figura 6, ordenada pelo caminho da força, e para a Figura 7c; o sentido do movimento, para a Nota da Figura 6 e a seta “braço desce” da Figura 7c. Ficaram no texto a ausência de cotas, rigidez e comprimento livre na patente, as curvas AASM, AWM e RM e a definição de cada zona do came. |
| Seção 2.6, histórico comercial | mantido, porque encurtá-lo afirmaria uma ligação entre produto e patente que as fontes não confirmam. Só “gerador de mola, cabo e polia”, que repetia a seção 2.3 e a chave da Figura 4, passou a “gerador de torque” (E6). |
| Seção 3.10, parágrafos por mecanismo | encurtados (E52 a E56): faixas e passos saíram do texto e ficam na Tabela 2. Continuam no texto a justificativa da escolha de cada parâmetro, a regra de recálculo de s<sub>0</sub>(h) no exoesqueleto 1, o critério de validade do giro do came e as montagens nos furos do exoesqueleto 3. |

## 10. Observação opcional sobre o perfil 198 da Figura 62

A Figura 62 da US 9.889.554 B2 traz também o perfil tracejado 198, que a patente define como o torque para equilibrar o peso do braço, do antebraço, da mão e de uma ferramenta 308, com máximo perto da horizontal. O TCC compara a curva 280 com o torque gravitacional calculado com de Leva (1996), sem ferramenta na mão. Mencionar o perfil 198 como a referência da própria patente seria conteúdo novo e por isso não foi acrescentado; fica como sugestão para o autor avaliar.
