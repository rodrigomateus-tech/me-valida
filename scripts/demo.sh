#!/usr/bin/env sh
# Abre o ME.Valida no modo de demonstração (dados fictícios, sem internet).
# Uso, na raiz do repositório: sh scripts/demo.sh
set -e
cd "$(dirname "$0")/.."

if [ ! -d .venv ]; then
  echo "Criando o ambiente virtual em .venv..."
  python3 -m venv .venv
fi
. .venv/bin/activate
echo "Instalando as dependências..."
pip install --quiet -r requirements.txt

echo "Abra http://127.0.0.1:5000 no navegador. Para parar, use Ctrl+C."
ME_VALIDA_DEMO=1 exec flask --app validador.web run
