#!/data/data/com.termux/files/usr/bin/sh
set -eu

PROJECT_NAME="math-courses-lab"
VENV_DIR="${HOME}/.virtualenvs/${PROJECT_NAME}"

printf '%s\n' "Installation des bibliothèques scientifiques compilées par Termux..."
pkg install -y python python-numpy python-scipy matplotlib

python -m venv --system-site-packages "$VENV_DIR"
"$VENV_DIR/bin/python" -m pip install --upgrade pip
"$VENV_DIR/bin/python" -m pip install -e ".[all]"

printf '%s\n' "Environnement prêt."
printf '%s\n' "Activation : . $VENV_DIR/bin/activate"
