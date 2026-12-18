#!/usr/bin/env bash
# Cores e funcoes usadas pelo status.sh, conferir.sh e cenario.sh.
# Tudo aqui so LE o ambiente: nenhum container e criado, parado ou alterado.
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"

[ -f .env ] && set -a && . ./.env && set +a
PORTA_JUPYTER="${PORTA_JUPYTER:-9161}"

SERVICOS="jupyter"
container() { echo "ds_escala_$1"; }

saude() {
  local e
  e=$(docker inspect -f '{{if .State.Health}}{{if eq .State.Status "running"}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}{{else}}{{.State.Status}}{{end}}' "$(container "$1")" 2>/dev/null | tr -d '[:space:]')
  echo "${e:-ausente}"
}

no_jupyter() { docker compose exec -T -e PORTA_JUPYTER="$PORTA_JUPYTER" jupyter "$@"; }

exigir_no_ar() {
  if ! docker info >/dev/null 2>&1; then
    echo; echo -e "  ${R}❌${F} O Docker não está respondendo. Ele está aberto? (make verificar)"; echo; return 1
  fi
  case "$(saude jupyter)" in
    healthy|starting) ;;
    ausente) echo; echo -e "  ${R}❌${F} Nenhum serviço no ar. Suba com ${N}make subir${F}."; echo; return 1 ;;
    *) echo; echo -e "  ${R}❌${F} O JupyterLab está fora do ar. Rode ${N}make subir${F} (estado: make status)."; echo; return 1 ;;
  esac
  bash scripts/esperar.sh || return 1
}
