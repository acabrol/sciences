#!/usr/bin/env sh
set -eu

PYTHON_BIN="${PYTHON_BIN:-python}"
EXTRAS="${1:-all}"
PROJECT_NAME="math-courses-lab"

if [ -n "${VIRTUAL_ENV_DIR:-}" ]; then
    VENV_DIR="$VIRTUAL_ENV_DIR"
elif [ -n "${TERMUX_VERSION:-}" ] || printf '%s' "$PWD" | grep -q '^/storage/emulated/'; then
    VENV_DIR="${HOME}/.virtualenvs/${PROJECT_NAME}"
else
    VENV_DIR=".venv"
fi

"$PYTHON_BIN" -m venv "$VENV_DIR"
"$VENV_DIR/bin/python" -m pip install --upgrade pip
"$VENV_DIR/bin/python" -m pip install -e ".[$EXTRAS]"

printf '%s\n' "Environnement prêt."
printf '%s\n' "Activation : . $VENV_DIR/bin/activate"
printf '%s\n' "Vérification : mathlab doctor"
