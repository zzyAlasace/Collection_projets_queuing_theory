#!/usr/bin/env bash
# Génère les PDF à partir des Markdown (pandoc + XeLaTeX). Exécuter depuis la racine du dépôt.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export SOURCE_DATE_EPOCH=0

PDF_ENGINE=xelatex
FONT_OPTS=(
  -V "mainfont=Noto Serif CJK SC"
  -V "CJKmainfont=Noto Serif CJK SC"
  -V "monofont=Noto Sans Mono"
)
COMMON=(
  --pdf-engine="$PDF_ENGINE"
  "${FONT_OPTS[@]}"
  -V geometry:margin=2.5cm
  -V colorlinks=true
  --highlight-style=tango
)

build_one () {
  local dir="$1" src="$2" out="$3"
  echo "==> $dir → $out"
  ( cd "$ROOT/$dir" && pandoc "$src" -o "$out" "${COMMON[@]}" )
}

build_one "poisson-gaussian-wasserstein/report" "poisson_w1_final_report.md" "poisson_w1_final_report.pdf"
build_one "gaussian-regression-4.2/report" "gp_regression_final_report.md" "gp_regression_final_report.pdf"
build_one "Pagerank-hw/report" "pagerank_report.markdown" "pagerank_report.pdf"

echo "Terminé. Fichiers PDF dans chaque dossier report/."
