# Scripts da correção das citações

Esta pasta tem o código que produziu `../TCC_Modelagem_de_mecanismos_passivos_citacoes_ABNT.docx` e o código das conferências. O relatório está em `../Relatorio_correcao_citacoes_ABNT.md`.

Nenhum dos dois arquivos do autor está no repositório:
- o DOCX `TCC_Modelagem_de_mecanismos_passivos.docx`, de SHA-256 `ea847bbdd015fd5182fdbcaa0df0f36e73594da0da8710f0caec34b468632417`, que é a entrada da correção;
- o PDF devolvido pela biblioteca, exportado desse DOCX pelo Word.

Os scripts recebem esses arquivos como argumento.

Rode o Python com `-I`, como foi rodado. Dependências:
- Python 3 com lxml e pypdf;
- Poppler (`pdftotext`, `pdfinfo`);
- LibreOffice, para a renderização.

## Sequência

1. Levantamento no PDF:
   - `python3 -I anotacoes.py <pdf>` lista as anotações que não são links. No PDF devolvido não há nenhuma.
   - `pdftotext -layout <pdf> enviado.txt` extrai o texto.
2. Levantamento das chamadas no DOCX:
   - `python3 -I inventario.py <document.xml>` lista as chamadas de citação por parágrafo;
   - `python3 -I mencoes.py <document.xml>` procura autores sem data, citações diretas entre aspas e "et al" sem ponto;
   - `python3 -I etal.py <document.xml>` conta os "et al." em itálico e em redondo.
3. Comparação de um DOCX com o PDF enviado:
   - `python3 -I paragrafos_no_pdf.py <document.xml> enviado.txt` procura cada parágrafo do DOCX no PDF;
   - `python3 -I linhas_pdf_no_docx.py <document.xml> enviado.txt` faz o caminho inverso.
4. `python3 -I corrigir_citacoes.py <entrada/document.xml> <saída/document.xml> registro_citacoes.json` corrige as chamadas. A entrada pode ser:
   - o DOCX do autor: as três alterações do Word (banca e agradecimentos) já estão nele e são só conferidas;
   - a versão superenxuta: o script reproduz essas três alterações com o texto do PDF enviado. Foi assim a primeira entrega, feita antes de o autor enviar o DOCX.

   Cada troca tem contagem conferida: 20 trocas de texto nas chamadas e 38 "et al." em itálico. Se uma contagem não bater, o script para sem gravar. Os runs que o Word grava com marcas de quebra de página são divididos sem perder essas marcas.
5. `python3 -I empacotar.py <DOCX do autor> <saída/document.xml> <saída.docx>` gera o DOCX final. Ele copia o DOCX do autor entrada por entrada, com a mesma ordem e compressão, e troca só o `word/document.xml`.
6. Conferências:
   - `python3 -I diferencas_docx.py <document.xml antigo> <document.xml novo>` lista cada mudança de texto, de itálico e de propriedades de parágrafo;
   - `python3 -I conferir_formatacao.py <antigo> <novo>` confirma duas coisas: a formatação só mudou nos "et al."; marcas, indicadores, campos e desenhos mantêm a contagem;
   - `python3 -I conferir_referencias.py <document.xml>` confere que cada chamada tem entrada nas Referências e que cada entrada é citada;
   - `python3 -I comparar_pdf_docx.py <document.xml> enviado.txt` compara a sequência de palavras com a do PDF enviado.

`registro_citacoes.json` guarda, para cada troca, o texto do parágrafo antes e depois, e a lista dos parágrafos em que o "et al." passou a itálico. É o registro da execução sobre o DOCX do autor.
