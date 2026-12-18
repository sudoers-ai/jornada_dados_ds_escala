#!/usr/bin/env bash
# make status - "onde eu parei?"  Nao mexe no seu trabalho.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

if ! docker info >/dev/null 2>&1; then
  echo; echo -e "  ${R}❌${F} O Docker não está respondendo. Ele está aberto? (make verificar)"; echo; exit 1
fi
case "$(saude jupyter)" in
  healthy) ;;
  starting) echo; echo -e "  ${A}● jupyter iniciando${F} — espere alguns segundos e rode de novo."; echo; exit 0 ;;
  ausente) echo; echo -e "  ${C}○ jupyter não criado${F} — suba com ${N}make subir${F}."; echo; exit 0 ;;
  *) echo; echo -e "  ${R}● jupyter parado${F} — rode ${N}make subir${F} (motivo: make logs)."; echo; exit 0 ;;
esac
no_jupyter python -m liga.trilha status
