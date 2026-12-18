#!/usr/bin/env bash
# Espera o container ficar saudavel antes de rodar um comando dentro dele.
set -uo pipefail
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; F="\033[0m"
ALVO=ds_escala_jupyter
LIMITE=300

estado() {
  local e
  e=$(docker inspect -f '{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}' "$1" 2>/dev/null) || e=""
  echo "${e:-ausente}"
}

inicio=$(date +%s); avisou=0
while true; do
  e=$(estado "$ALVO")
  if [ "$e" = "healthy" ]; then
    [ "$avisou" = 1 ] && echo -e "\r  ${V}✅${F} $ALVO pronto                              "
    break
  fi
  if [ "$e" = "ausente" ]; then
    echo -e "  ${R}❌${F} o container $ALVO não existe. Rode: make subir"; exit 1
  fi
  agora=$(date +%s)
  if [ $((agora - inicio)) -ge "$LIMITE" ]; then
    echo -e "\n  ${R}❌${F} $ALVO não ficou pronto em ${LIMITE}s (estado: $e)."
    echo "     Veja o motivo com: docker logs $ALVO | tail -30"; exit 1
  fi
  avisou=1
  echo -ne "\r  ${A}⏳${F} esperando $ALVO ... ${C}$((agora - inicio))s${F}   "
  sleep 2
done
