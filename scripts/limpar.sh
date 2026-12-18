#!/usr/bin/env bash
# make limpar - APAGA os containers e volumes DESTE projeto e so deles.
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
projeto=$(docker compose config 2>/dev/null | sed -n 's/^name: *//p' | head -1)
if [ -z "$projeto" ]; then
  echo -e "  ${R}❌${F} não consegui ler o docker-compose.yml. O Docker está aberto?"; exit 1
fi
containers=$(docker ps -a --filter "label=com.docker.compose.project=$projeto" --format '{{.Names}}' 2>/dev/null | sort)
echo
if [ -z "$containers" ]; then
  echo "  Nada para apagar: o ambiente deste repositório não existe."; echo; exit 0
fi
echo -e "${N}Vai ser APAGADO (sem volta):${F}"
for c in $containers; do printf "  container  %s\n" "$c"; done
echo
echo "  Os seus arquivos (resultados/, saida/, chamados/) continuam na pasta."
echo "  Só quer encerrar? Use make derruba."
echo
if [ "${SIM:-}" != "1" ]; then
  read -r -p "  Para confirmar, digite APAGAR: " resposta
  [ "$resposta" != "APAGAR" ] && { echo "  Nada foi apagado."; echo; exit 0; }
fi
docker compose down -v || { echo -e "  ${R}❌${F} o Docker não apagou tudo: leia a mensagem acima."; exit 1; }
echo; echo -e "  ${V}✅${F} ambiente apagado. Para recomeçar: make subir"; echo
