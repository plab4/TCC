"""Lista remissões a figuras que parecem de patente sem qualificação (sufixo maiúsculo ou número > 31)."""
import re, sys, zipfile
sys.path.insert(0, ".")
from lxml import etree
from docx_lib import q, texto, estilo
REF = re.compile(r"\b(Figuras?)\s+(\d+[A-Za-z]?(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+[A-Za-z]?)*)")
PAT_DEPOIS = re.compile(r"\s*(?:,\s*p\.\s*\d+|(?:,\s*)?(?:da|dessa|desta|na|de|do|das)\s+(?:própria\s+)?(?:patente|US\b|EP\b|documento))")
src = sys.argv[1]
corpo = etree.fromstring(zipfile.ZipFile(src).read("word/document.xml")).find(q("w:body"))
for p in corpo.iter(q("w:p")):
    s = estilo(p) or ""
    if s.startswith(("Sumrio", "ndice")):
        continue
    t = texto(p)
    for m in REF.finditer(t):
        g = m.group(2)
        nums = re.findall(r"(\d+)([A-Za-z]?)", g)
        suspeito = any(suf.isupper() for _, suf in nums) or any(int(n) > 31 for n, _ in nums)
        if suspeito and not PAT_DEPOIS.match(t[m.end():m.end() + 40]):
            print(f"[{s}] ...{t[max(0, m.start()-70):m.end()+30]}...")
