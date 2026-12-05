#!/bin/bash
# Uso: ./montar.sh <nome> : empacota saida/ em <nome>.docx e renderiza em pdf_<nome>/<nome>.pdf
set -e
cd "$(dirname "$0")"
n="$1"
rm -f "$n.docx"
(cd saida && zip -q -X -D "../$n.docx" '[Content_Types].xml' && zip -q -X -D -r "../$n.docx" . -x '[Content_Types].xml')
mkdir -p "pdf_$n"
timeout 400 python3 /root/.claude/skills/synced/93bcedce-856d-49b2-bc8c-f2393d13ce10_c156a5b7-3c40-4487-b1e7-08b28d0134f4/docx/scripts/office/soffice.py --headless --convert-to pdf --outdir "pdf_$n" "$n.docx" >/dev/null 2>&1 || true
pdfinfo "pdf_$n/$n.pdf" | grep Pages
