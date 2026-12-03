#!/usr/bin/env bash
# Empacota uma skill em .zip pronto para enviar ao Claude.ai.
#
# Uso:
#   bash scripts/empacotar_skill.sh <pasta-da-skill>
#
# Resultado: dist/<nome-da-skill>.zip (a pasta da skill fica dentro do zip).
set -euo pipefail

if [ $# -ne 1 ]; then
  echo "Uso: bash scripts/empacotar_skill.sh <pasta-da-skill>" >&2
  exit 1
fi

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
ALVO="$(cd "$1" && pwd)"
NOME="$(basename "$ALVO")"

python3 "$RAIZ/scripts/validar_skill.py" "$ALVO"

mkdir -p "$RAIZ/dist"
SAIDA="$RAIZ/dist/$NOME.zip"
rm -f "$SAIDA"

(cd "$(dirname "$ALVO")" && zip -rq "$SAIDA" "$NOME" \
  -x "*/.DS_Store" "*/__pycache__/*" "*.pyc" "*/.git/*")

echo "📦 Pacote criado: dist/$NOME.zip"
