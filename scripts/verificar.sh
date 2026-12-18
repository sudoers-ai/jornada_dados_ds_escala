#!/usr/bin/env bash
# make verificar - confere Docker, portas e memoria ANTES de subir.
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"
[ -f .env ] && set -a && . ./.env && set +a
PORTA_JUPYTER="${PORTA_JUPYTER:-9161}"; PORTA_SPARK_UI="${PORTA_SPARK_UI:-9162}"
falhas=0

echo; echo -e "${N}Conferindo o ambiente${F}"; echo
if docker info >/dev/null 2>&1; then
  echo -e "  ${V}✅${F} Docker respondendo ($(docker version -f '{{.Server.Version}}' 2>/dev/null))"
else
  echo -e "  ${R}❌${F} Docker não respondeu. Ele está aberto?"; falhas=$((falhas+1))
fi
if docker compose version >/dev/null 2>&1; then
  echo -e "  ${V}✅${F} Docker Compose v2 ($(docker compose version --short 2>/dev/null))"
else
  echo -e "  ${R}❌${F} Falta o Docker Compose v2"; falhas=$((falhas+1))
fi
porta_livre() {
  local p="$1" nome="$2"
  if command -v ss >/dev/null 2>&1 && ss -ltn 2>/dev/null | grep -q ":$p "; then
    echo -e "  ${R}❌${F} porta $p ocupada ($nome). Troque no .env (PORTA_*)"; falhas=$((falhas+1))
  else
    echo -e "  ${V}✅${F} porta $p livre ($nome)"
  fi
}
porta_livre "$PORTA_JUPYTER" "JupyterLab"
porta_livre "$PORTA_SPARK_UI" "Spark UI"
if command -v free >/dev/null 2>&1; then
  g=$(free -g | awk '/^Mem:/{print $7}')
  if [ "${g:-0}" -ge 3 ] 2>/dev/null; then
    echo -e "  ${V}✅${F} memória disponível: ${g} GB (o laboratório cabe em ~2 GB)"
  else
    echo -e "  ${A}⚠️${F} só ${g:-?} GB disponíveis; o laboratório usa ~2 GB. Feche outros programas se travar"
  fi
fi
echo
if [ "$falhas" = 0 ]; then
  echo -e "Tudo certo. Próximo passo: ${N}make subir${F}"
else
  echo -e "${R}$falhas item(ns) a resolver antes de make subir.${F}"
fi
echo
exit 0
