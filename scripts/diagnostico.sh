#!/usr/bin/env bash
# make diagnostico - junta tudo que o instrutor precisa para te ajudar.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
echo "=== docker version ==="; docker version 2>&1 | head -8
echo "=== compose ps ==="; docker compose ps 2>&1
echo "=== saude ==="; echo "jupyter: $(saude jupyter)"
echo "=== memoria ==="; free -h 2>&1 | head -3 || true
echo "=== docker stats (instantâneo) ==="; docker stats --no-stream ds_escala_jupyter 2>&1 || true
echo "=== dados ==="; ls -la dados/ 2>&1 | head; cat dados/manifesto.json 2>/dev/null | head -c 400
echo
echo "=== últimas linhas do log ==="; docker logs ds_escala_jupyter 2>&1 | tail -20 || true
