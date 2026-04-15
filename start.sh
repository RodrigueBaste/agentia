#!/bin/bash

# Configuration de l'environnement virtuel
VENV_DIR=".venv"

echo "DEMARRAGE DU PROJET - EVALUATION TP"

# 2. Lancement Infrastructure
echo "[1/4] Docker Compose (PostgreSQL)..."
docker-compose up -d

# 3. Environnement Python
if [ ! -d "$VENV_DIR" ]; then
    echo "[2/4] Initialisation VENV..."
    python3 -m venv $VENV_DIR
fi

if [ -d "$VENV_DIR/Scripts" ]; then
    VENV_BIN="$VENV_DIR/Scripts"
else
    VENV_BIN="$VENV_DIR/bin"
fi

echo "[2/4] Installation des packages (requirements.txt)..."
"$VENV_BIN/pip" install -r requirements.txt --quiet

# 4. Peuplement Base de Données
# Note: init_db.py contient maintenant une boucle d'attente intelligente pour PG
echo "[3/4] Initialisation des tables et donnees..."
export PYTHONPATH=$PYTHONPATH:$(pwd)
"$VENV_BIN/python" init_db.py

# 5. Lancement Final
echo "[4/4] Lancement du menu interactif..."
"$VENV_BIN/python" main.py