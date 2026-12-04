# Scripts da versão enxuta

Código que produziu a versão enxuta e a versão com marcas a partir da versão visual. Os scripts rodaram numa pasta de trabalho fora do repositório; esta pasta guarda as cópias que rodaram, sem ajuste de caminho.

## Antes de rodar

- Na mesma pasta dos scripts deve existir `base/`, a versão visual descompactada (`unzip ../TCC_Modelagem_de_mecanismos_passivos_versao_visual.docx -d base`). Os scripts gravam `saida/` (versão enxuta) e `saida_rev/` (versão com marcas).
- `gerar_comparacao.py` e `metricas.py` leem a versão visual em `../visual/teste6.docx`, nome que ela tinha na pasta de trabalho (é o mesmo arquivo, SHA-256 começando por 1f59d180). `metricas.py` aceita os dois caminhos como argumentos.
- `figs/fig_patentes_v2.py`, `figs/fig_proprias_v2.py` e `dump.py` usam caminhos absolutos da pasta de trabalho para `estilo.py` (igual ao de `../scripts/figs/`), para `docx_lib.py` e para a pasta de saída das figuras. O `estilo.py` aponta para os recortes dos desenhos das patentes, gerados por `../scripts/figs/crop.py`.
- `docx_lib.py`, `paginar.py` e `montar.sh` são idênticos aos de `../scripts/`. O `montar.sh` chama o LibreOffice por um script auxiliar (`soffice.py`) do ambiente em que rodou; fora dele, a linha equivale a `soffice --headless --convert-to pdf --outdir pdf_<nome> <nome>.docx`.
- Dependências: Python 3 com lxml, matplotlib, numpy, Pillow e pypdf; LibreOffice; Poppler (`pdfinfo` e `pdftotext`).

## Ordem

1. `figs/fig_patentes_v2.py` e `figs/fig_proprias_v2.py` redesenham as Figuras 6 e 7 (`figs/out/fig_painel_exo3.png` e `figs/out/fig_principio.png`), com o mesmo tamanho em pixels das imagens que substituem.
2. `editar2.py` aplica as 62 edições sobre `base/`, troca as imagens das Figuras 6 e 7 e grava `saida/` e `log_enxuto.json`, o registro de cada edição: texto antes e depois, classe de cada mudança e destino da informação retirada.
3. `montar.sh <nome>` empacota `saida/` em `<nome>.docx` e renderiza `pdf_<nome>/<nome>.pdf`; `paginar.py <pdf>` regrava as listas de figuras e de tabelas e o sumário com a paginação desse PDF. Os dois são repetidos até o `paginar.py` não alterar nenhuma entrada.
4. `marcas.py` aplica as mesmas edições como marcas de revisão do Word (autor “Claude”) sobre `base/` e grava `saida_rev/`, empacotada como em `montar.sh`. Listas e sumário dessa versão ficam com a paginação da versão visual.
5. `metricas.py > metricas.txt` conta as palavras por seção, antes e depois, e nos parágrafos alterados.
6. `paginas_previa.py <pdf> <prévia.pdf>` localiza as páginas com parágrafos editados e com as Figuras 6 e 7 (`paginas_previa.json`) e as copia para a prévia.
7. `gerar_comparacao.py ../Comparacao_Antes_e_Depois.md` monta a comparação a partir do registro, das métricas e dos títulos da versão visual.

O `dump.py` não faz parte da sequência: lista os parágrafos do corpo com estilo, seção e formatação e serviu para ler o documento durante a revisão.
