"""Gera um DOCX igual ao original, entrada por entrada, trocando só o word/document.xml.

Uso: python3 -I empacotar.py <original.docx> <document.xml novo> <saída.docx>
Mantém a ordem das entradas, o tipo de compressão e os atributos de cada uma."""
import sys
import zipfile

orig, novo_xml, saida = sys.argv[1], sys.argv[2], sys.argv[3]
with open(novo_xml, "rb") as f:
    novo = f.read()
zin = zipfile.ZipFile(orig)
nomes = [i.filename for i in zin.infolist()]
assert nomes.count("word/document.xml") == 1
with zipfile.ZipFile(saida, "w") as zout:
    for info in zin.infolist():
        dados = novo if info.filename == "word/document.xml" else zin.read(info.filename)
        zi = zipfile.ZipInfo(info.filename, date_time=info.date_time)
        zi.compress_type = info.compress_type
        zi.external_attr = info.external_attr
        zi.create_system = info.create_system
        zout.writestr(zi, dados)
print("entradas:", len(nomes))
