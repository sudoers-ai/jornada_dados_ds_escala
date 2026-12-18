#!/usr/bin/env bash
# make conferir e=N - "fiz certo?"  Confere UMA etapa, item por item.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

e="${1:-}"
case "$e" in
  [0-4]) ;;
  *)
    echo "uso: make conferir e=N   (N é a etapa, de 0 a 4)"
    echo "     0 ambiente | 1 limite da máquina | 2 antes de distribuir | 3 dado que viaja | 4 matriz"
    echo "     Para conferir um chamado: make conferir c=j1"
    exit 1 ;;
esac
exigir_no_ar || exit 1
no_jupyter python -m liga.trilha conferir "$e"
