# Scripts da versão superenxuta

Código que produziu a versão superenxuta a partir da versão enxuta. Os scripts rodaram numa pasta de trabalho fora do repositório; esta pasta guarda as cópias que rodaram, sem ajuste de caminho.

Exceção: `sumidos.py` foi reescrito depois da revisão, porque a cópia da pasta de trabalho estava incompleta. A versão reescrita gera o `sumidos_contexto.txt` desta pasta, igual linha a linha à listagem usada no relatório.

## Antes de rodar

- Rode os scripts de dentro desta pasta: `checar_patentes.py`, `dump3.py` e `metricas3.py` importam `docx_lib.py` da pasta corrente.
- Deve existir aqui `base/`, a versão enxuta descompactada (`unzip ../TCC_Modelagem_de_mecanismos_passivos_versao_enxuta.docx -d base`). O `editar3.py` apaga e recria `saida/` a partir de `base/` a cada execução.
- `docx_lib.py`, `paginar.py` e `montar.sh` vêm de `../scripts_enxuta/`:
  - `paginar.py` e `montar.sh` são idênticos;
  - `docx_lib.py` só muda na classe `Ids`, que passou a evitar os nomes `_Toc` e os identificadores `w14:paraId` já existentes no documento.
- O `montar.sh` chama o LibreOffice por um script auxiliar (`soffice.py`) do ambiente em que rodou; fora dele, a linha equivale a `soffice --headless --convert-to pdf --outdir pdf_<nome> <nome>.docx`.
- O `dump3.py` importa `marcar` de `editar2.py`, que procura em `../enxuto`, nome da pasta de trabalho da versão enxuta. No repositório, o mesmo arquivo está em `../scripts_enxuta/editar2.py`.
- Dependências: Python 3 com lxml; LibreOffice; Poppler (`pdfinfo` e `pdftotext`).

## Ordem

1. `python3 editar3.py` grava `saida/` e `log_superenxuto.json`. Ele faz, nesta ordem:
   1. a primeira etapa, com as edições de `editar3_cap1e2.py`, `editar3_cap3.py` e `editar3_cap4e5.py` (239 edições), escritas com a numeração de tabelas da entrada;
   2. a inserção da Tabela 1, com as convenções da seção 3.3, e a renumeração das tabelas seguintes (+1), com as funções de `editar3_base.py`;
   3. a segunda etapa, `editar3_aperto.py` (129 edições), já com a numeração final;
   4. a terceira etapa, `editar3_aperto2.py` (112 edições);
   5. a recontagem dos campos SEQ e a reconstrução das listas de figuras e de tabelas.
2. `./montar.sh <nome>` empacota `saida/` em `<nome>.docx` e renderiza `pdf_<nome>/<nome>.pdf`. Depois, `python3 paginar.py pdf_<nome>/<nome>.pdf` regrava o sumário e as listas com a paginação desse PDF. Os dois são repetidos até o `paginar.py` não alterar nenhuma entrada. A versão entregue é o `sup3.docx` dessa sequência, renomeado.
3. `python3 verificar3.py ../TCC_Modelagem_de_mecanismos_passivos_versao_enxuta.docx <nome>.docx > verificacao3.txt` faz as conferências de integridade:
   - equações;
   - legendas e listas;
   - remissões;
   - travessões;
   - referências e citações;
   - números;
   - imagens e tabelas.
4. `python3 sumidos.py ../TCC_Modelagem_de_mecanismos_passivos_versao_enxuta.docx <nome>.docx > sumidos_contexto.txt` mostra o trecho da entrada em que aparecia cada número que sumiu dos capítulos 1 a 5.
5. Contagens e conferência das patentes:
   - `python3 metricas3.py <entrada.docx> <saída.docx>` conta as palavras por capítulo e por seção;
   - `python3 metrica_prosa.py <entrada.docx> <saída.docx>` dá a contagem sem citações e sem números;
   - `python3 checar_patentes.py <docx>` lista remissões a figuras de patente sem qualificação.

## O registro

O `log_superenxuto.json` traz, para cada edição, identificador, seção, tipo, estilo, texto antes e depois e notas. O texto vem com a marcação de formatação: ⟨i⟩, ⟨b⟩, ⟨sub⟩, ⟨sup⟩ e ⟨tab⟩.

Traz também:
- as 48 remissões a tabelas renumeradas;
- o número de remissões à Tabela 1 nova;
- a contagem dos campos SEQ;
- as entradas das listas de figuras e de tabelas.

Nas edições da segunda e da terceira etapas, `id_etapa1` aponta a edição anterior que produziu o texto de partida do parágrafo.

Identificadores e numeração:
- Na primeira etapa, os identificadores formados por uma letra e um número (p002, h054, n411) remetem ao parágrafo `[n]` do despejo da versão enxuta, `dump_in.txt`, que não está aqui. O comando `python3 dump3.py ../TCC_Modelagem_de_mecanismos_passivos_versao_enxuta.docx > dump_in.txt` o recria igual ao que foi usado.
- Os identificadores que começam por `c` são de células de tabela.
- Nas edições da primeira etapa, o campo `secao` segue a numeração de seções da entrada, e as remissões a tabelas nas notas seguem a numeração de tabelas da entrada.
- Na segunda e na terceira etapas, os identificadores (a…, b…) são por seção, e tudo segue a numeração da saída.

O `editar3_aperto2.py` já inclui os ajustes feitos depois da primeira medição da terceira etapa. Os scripts auxiliares que aplicaram esses ajustes ao arquivo não foram guardados.

## Ferramentas de trabalho

Estes scripts não fazem parte da sequência:
- `python3 medir_etapa.py <módulo>` mede, antes de montar, quantas palavras um módulo de edições economiza sobre o texto de `saida/`;
- `python3 nao_tocados.py <módulo> <capítulos>` lista os parágrafos corridos desses capítulos que o módulo não edita (por exemplo, `nao_tocados.py editar3_aperto2 3,4`);
- `python3 dump_sup.py [document.xml]` e `python3 dump3.py <docx>` despejam o texto para leitura.
