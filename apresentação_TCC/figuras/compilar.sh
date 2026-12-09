#!/bin/sh
# Compila os diagramas TikZ de src/ em PDF, na pasta figuras/.
#   sh figuras/compilar.sh            (todos)
#   sh figuras/compilar.sh dmrs_n     (um)
cd "$(dirname "$0")/src" || exit 1
for f in ${@:-*.tex}; do
  f=${f%.tex}
  pdflatex -interaction=nonstopmode "$f.tex" >/dev/null || echo "ERRO em $f"
  mv "$f.pdf" ..
  rm -f "$f.aux" "$f.log"
done
