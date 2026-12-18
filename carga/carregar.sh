#!/usr/bin/env bash
# Gera o clickstream (um CSV por dia) e o manifesto. Roda DENTRO do container.
set -euo pipefail
cd /app
python carga/gerar_eventos.py "$@"
