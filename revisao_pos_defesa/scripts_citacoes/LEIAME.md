# Scripts da correção das citações

Esta pasta tem o código que produziu `../TCC_Modelagem_de_mecanismos_passivos_citacoes_ABNT.docx` a partir de `../TCC_Modelagem_de_mecanismos_passivos_versao_superenxuta.docx`, e o código das conferências. O relatório está em `../Relatorio_correcao_citacoes_ABNT.md`.

O PDF devolvido pela biblioteca (`TCC_Modelagem_de_mecanismos_passivos.pdf`, exportado do Word) não está no repositório. Os scripts de comparação recebem esse arquivo, ou o texto dele, como argumento.

Rode o Python com `-I`, como foi rodado. Dependências:
- Python 3 com lxml e pypdf;
- Poppler (`pdftotext`, `pdfinfo`);
- LibreOffice, para a renderização.

## Sequência

1. `python3 -I anotacoes.py <pdf>` lista as anotações do PDF que não são links. No PDF devolvido não há nenhuma.
2. `pdftotext -layout <pdf> enviado.txt` extrai o texto do PDF enviado.
3. `python3 -I inventario.py <document.xml>` lista as chamadas de citação por parágrafo. `python3 -I mencoes.py <document.xml>` procura:
   - autores sem data;
   - citações diretas entre aspas;
   - "et al" sem ponto.
4. `python3 -I etal.py <document.xml>` conta os "et al." em itálico e em redondo.
5. Comparação da versão superenxuta com o PDF enviado:
   - `python3 -I paragrafos_no_pdf.py <document.xml> enviado.txt` procura cada parágrafo do DOCX no PDF;
   - `python3 -I linhas_pdf_no_docx.py <document.xml> enviado.txt` faz o caminho inverso.

   As linhas que sobram fora de tabelas, equações e cabeçalhos são as da folha de aprovação e dos agradecimentos, alteradas no Word.
6. `python3 -I corrigir_citacoes.py <entrada/document.xml> <saída/document.xml> registro_citacoes.json` faz duas coisas:
   - reproduz as três alterações do Word;
   - aplica as correções das chamadas.

   Cada troca tem contagem conferida: 3 parágrafos do Word, 20 trocas de texto nas chamadas e 38 "et al." em itálico. Se uma contagem não bater, o script para sem gravar.
7. A pasta de saída é a versão superenxuta descompactada, com o `document.xml` trocado. Empacote com o `[Content_Types].xml` primeiro:

   ```
   (cd saida && zip -q -X -D ../out.docx '[Content_Types].xml' && zip -q -X -D -r ../out.docx . -x '[Content_Types].xml')
   ```
8. Conferências:
   - `python3 -I diferencas_docx.py <document.xml antigo> <document.xml novo>` lista cada mudança de texto e de itálico;
   - `python3 -I conferir_formatacao.py <antigo> <novo>` confirma que a formatação só mudou nos "et al.";
   - `python3 -I comparar_pdf_docx.py <document.xml> enviado.txt` compara a sequência de palavras com a do PDF enviado. Rodado na versão antiga e na nova, mostra que somem as diferenças da folha de aprovação e dos agradecimentos e entram só as 20 trocas das chamadas.

`registro_citacoes.json` guarda, para cada troca, o texto do parágrafo antes e depois, e a lista dos parágrafos em que o "et al." passou a itálico.
