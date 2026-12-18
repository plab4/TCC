# Correção das citações conforme a NBR 10520:2023

Retorno da biblioteca sobre o PDF enviado (`TCC_Modelagem_de_mecanismos_passivos.pdf`, 84 páginas): "Várias citações não seguem o padrão da ABNT."

O PDF devolvido não tem anotações: nenhum comentário ou realce além dos links. Por isso foram conferidas todas as chamadas de citação antes das Referências, em três lugares:
- texto corrido;
- fontes de figuras e tabelas;
- notas de figuras e tabelas.

São 96 chamadas: 66 entre parênteses e 30 no formato Autor (ano).

Arquivo corrigido: `TCC_Modelagem_de_mecanismos_passivos_citacoes_ABNT.docx`.

## Base usada

As correções foram aplicadas direto no DOCX do autor que gerou o PDF enviado (`TCC_Modelagem_de_mecanismos_passivos.docx`, SHA-256 `ea847bbdd015fd5182fdbcaa0df0f36e73594da0da8710f0caec34b468632417`). Só o `word/document.xml` mudou. As outras 66 partes do arquivo são iguais, byte a byte, às do DOCX do autor: imagens, fontes, cabeçalhos e estilos.

Em relação à versão superenxuta do repositório, o DOCX do autor difere em três pontos:
- três parágrafos alterados no Word:
  - folha de aprovação: a banca passou a ser Eduardo Paiva Okabe, Felipe Wenzel da Silva Tuckmantel e Adauto Lucas da Silva, em vez de Okabe, José Luiz Pereira Brittes e Tuckmantel;
  - agradecimentos: o parágrafo dirigido à banca passou a citar os dois examinadores;
- os números de página do sumário e das listas, atualizados pelo Word;
- ajustes internos que o Word faz ao salvar: nomes dos arquivos de imagem, fontes incorporadas e identificadores das relações.

A primeira entrega deste arquivo foi feita antes de o autor enviar o DOCX. Ela partia da versão superenxuta e reproduzia os três parágrafos pelo texto do PDF; agora foi substituída. As duas versões têm o mesmo texto e o mesmo itálico. Só diferem nos números de página do sumário e das listas, que agora são os do Word.

## Correções

Páginas conforme o PDF enviado (paginação do Word).

### 1. "et al." em itálico: 38 chamadas

Na NBR 10520:2023, a expressão *et al.* vai em itálico (guia da FZEA/USP, nas fontes abaixo). As 38 ocorrências nas chamadas estavam em redondo. Agora estão em itálico.

| Página | 12 | 13 | 15 | 16 | 18 | 19 | 21 | 22 | 23 | 25 | 32 | 57 | 60 | 71 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ocorrências | 6 | 2 | 3 | 14 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 2 |

As 19 ocorrências na lista de Referências não foram alteradas.

### 2. Sobrenomes com prefixo: 17 chamadas

A chamada começava com letra minúscula ("de Leva", "van Engelhoven"). A entrada na lista de Referências, porém, começa pelo prefixo: DE LEVA, P.; DE LOOZE, M. P.; VAN DER MOLEN, H. F.; VAN ENGELHOVEN, L.

Na edição de 2023, a autoria na chamada é grafada em letras maiúsculas e minúsculas. Isso quer dizer a mesma entrada da referência, com inicial maiúscula. A partícula do meio ("der") continua minúscula.

Os guias consultados não tratam de prefixos de sobrenome. A correção segue a regra geral de maiúsculas e minúsculas e a correspondência entre a chamada e a entrada da referência.

| Página | Onde | Antes | Depois |
|---|---|---|---|
| 12 | texto | (van der Molen et al., 2017) | (Van der Molen *et al.*, 2017) |
| 12 | texto | (de Looze et al., 2016; Reyes et al., 2023) | (De Looze *et al.*, 2016; Reyes *et al.*, 2023) |
| 12 | texto | (van Engelhoven; Kazerooni, 2018) | (Van Engelhoven; Kazerooni, 2018) |
| 13 | fonte da Figura 1 | (van Engelhoven; Kazerooni, 2018) | (Van Engelhoven; Kazerooni, 2018) |
| 13 | texto | segundo de Leva (1996) | segundo De Leva (1996) |
| 15 | fonte da Figura 2 | com os parâmetros de de Leva (1996) | com os parâmetros de De Leva (1996) |
| 17 | texto | (van Engelhoven; Kazerooni, 2018) | (Van Engelhoven; Kazerooni, 2018) |
| 18 | fonte da Figura 4 | (van Engelhoven; Kazerooni, 2018) | (Van Engelhoven; Kazerooni, 2018) |
| 22 | texto | vêm de de Leva (1996) | vêm de De Leva (1996) |
| 23 | fonte da Figura 8 | (van Engelhoven; Kazerooni, 2018) | (Van Engelhoven; Kazerooni, 2018) |
| 24 | texto | de referência de de Leva (1996) | de referência de De Leva (1996) |
| 26 | texto | às frações de de Leva (1996) | às frações de De Leva (1996) |
| 29 | fonte da Figura 11 | (van Engelhoven; Kazerooni, 2018) | (Van Engelhoven; Kazerooni, 2018) |
| 51 | fonte da Tabela 7 | com dados de de Leva (1996) | com dados de De Leva (1996) |
| 53 | fonte da Tabela 9 | com dados de de Leva (1996) | com dados de De Leva (1996) |
| 71 | texto | documentado por van der Molen et al. (2017) | documentado por Van der Molen *et al.* (2017) |
| 79 | texto | a partir de de Leva (1996) | a partir de De Leva (1996) |

A ordem alfabética da chamada da página 12 não muda: De Looze continua antes de Reyes.

### 3. Entidade com inicial minúscula: 2 chamadas

"(suitX, [202-])" passou a "(SuitX, [202-])", nas páginas 45 e 77. A entrada na lista de Referências é SUITX.

A menção à empresa no texto corrido da página 18 ("comercializado pela suitX") não é chamada de citação e ficou como a marca escreve.

### 4. Página fora dos parênteses: 1 chamada

Fonte da Figura 12, na página 32.

Antes:
> Fonte: adaptada de Mizera et al. (2023), Figura 22, p. 37 do documento B1, com os circuitos do modelo sobrepostos pelo autor.

Depois:
> Fonte: adaptada da Figura 22 da EP 3 504 033 B1 (Mizera *et al.*, 2023, p. 37), com os circuitos do modelo sobrepostos pelo autor.

Na NBR 10520:2023, a página vai dentro da chamada, depois da data: (Autor, ano, p. x). A nova redação segue o modelo das outras fontes de figura de patente, como a da Figura 11: "adaptada da Figura 42 da US 9.889.554 B2 (Van Engelhoven; Kazerooni, 2018)". Ficam mantidas a figura e a página da patente.

## O que já estava no padrão e ficou igual

- Autores em maiúsculas e minúsculas, como em (Doyle, 2017).
- Ponto e vírgula entre autores e entre obras no mesmo parêntese. "E" no formato Autor (ano), como em Okabe, Brittes e Brito (2026).
- Ordem alfabética nas chamadas com várias obras, como em (Barsotti *et al.*, 2015; Bouteraa; Ben Abdallah, 2016; Zeiaee *et al.*, 2017).
- *Et al.* a partir de quatro autores. 2018a e 2018b nas duas obras de Kim *et al.*
- [202-] nos documentos sem data (Exoskeleton Report e suitX).
- Não há citação direta, então nenhuma chamada precisa de página.
- Todo autor mencionado no texto vem com data, e toda chamada tem entrada na lista de Referências.

## O que não foi alterado

- A lista de Referências, porque o comentário trata das citações.
- O número das patentes. No texto ele aparece com pontos ("US 9.889.554 B2"); nas Referências, com vírgulas, como impresso na patente ("US 9,889,554 B2"). Esse número identifica o documento e não faz parte da chamada. Se a biblioteca pedir uniformidade, é este o ponto a ajustar.
- "Fonte: elaborada pelo autor".

## Conferências

- **Diferenças em relação ao DOCX do autor**, parágrafo a parágrafo (`diferencas_docx.py`):
  - 20 parágrafos com texto alterado, todos por correção de citação;
  - 11 parágrafos só com o itálico alterado;
  - nenhuma propriedade de parágrafo alterada.
- **Formatação** (`conferir_formatacao.py`):
  - a única mudança é o itálico dos 38 *et al.*;
  - quebras de página gravadas pelo Word, indicadores, campos e desenhos continuam com a mesma contagem.
- **Contagem de *et al.***: 38 em itálico nas chamadas e 19 em redondo nas Referências.
- **Pacote** (`empacotar.py`): só o `word/document.xml` difere do DOCX do autor. A ordem e a compressão das entradas foram mantidas.
- **Validação do XML** (`validate.py`, com o DOCX do autor como original): passou.
- **Comparação com o texto do PDF enviado** (`comparar_pdf_docx.py` e `linhas_pdf_no_docx.py`): as únicas diferenças são as 20 trocas de texto das citações. Inclui a folha de aprovação, os agradecimentos e os números de página do sumário e das listas.
- **Correspondência com as Referências** (`conferir_referencias.py`): as 96 chamadas têm entrada com o mesmo primeiro autor e o mesmo ano, e as 38 entradas são citadas.
- **Mesma correção nas duas entregas**: o texto e o itálico coincidem com os da primeira entrega, exceto nos números de página do sumário e das listas.
- **Renderização no LibreOffice**:
  - 83 páginas, contra 84 no Word do PDF enviado, uma diferença entre os programas que já aparecia nas versões anteriores;
  - as páginas 12 e 32 foram conferidas na imagem.
- **Arquivos originais**: nem o DOCX superenxuto nem o DOCX do autor foram alterados. O trabalho foi feito em cópias.

## Observações fora do comentário, não alteradas

- Agradecimentos: em "Prof Dr. Adauto Lucas da Silva", falta o ponto depois de "Prof". O texto foi mantido como no PDF enviado.
- Folha de rosto: a frase "ESTE EXEMPLAR CORRESPONDE À VERSÃO DA MONOGRAFIA ENTREGUE À BANCA ANTES DA DEFESA." continua no arquivo. Vale confirmar com a biblioteca se a versão depositada depois da defesa deve trazer outra declaração.

## Fontes das regras

- FZEA/USP, *Como fazer citações em documentos: ABNT NBR 10520:2023*: *et al.* em itálico e uso uniforme em todo o documento. https://www.fzea.usp.br/wp-content/uploads/2023/10/como_fazer_citacoes_em_documentos_abnt_10520-2023.pdf
- UNIFOR, *ABNT NBR 10520:2023: saiba o que mudou*: autoria em maiúsculas e minúsculas dentro dos parênteses. https://unifor.br/web/bibliotecaunifor/abnt-nbr-10520-2023-saiba-o-que-mudou-com-a-atualizacao-da-norma-de-citacoes
- UFMS, *NBR 10520 de 2023*: autoria de pessoa física, dentro dos parênteses, em letras maiúsculas e minúsculas. https://bibliotecas.ufms.br/files/2024/08/NBR-10520-de-2023.pptx.pdf
- UnB, *ABNT atualizado (fevereiro de 2025)*: exemplo de obras de autores diferentes no mesmo parêntese, separadas por ponto e vírgula e em ordem alfabética, (Costa, 1984; Klein, 2000; Machado, 1991). https://bce.unb.br/wp-content/uploads/2025/02/ABNT-ATUALIZADO-em-fevereiro-2025.pdf

Os guias foram consultados por busca na web; o texto integral da norma não foi consultado.
