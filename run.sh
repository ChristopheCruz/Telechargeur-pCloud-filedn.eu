#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────────────────────
#  run.sh  —  Lanceur Linux / macOS
#
#  Usage :
#    bash run.sh [--url <URL>] [--dest <DOSSIER>] [--delay <secondes>]
#
#  Exemples :
#    bash run.sh
#    bash run.sh --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest "./out"
#    bash run.sh --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest "./out" --delay 0.5
# ─────────────────────────────────────────────────────────────────────────────

set -e

# 1. Vérifier que Python 3 est disponible
if ! command -v python3 &>/dev/null; then
    echo "❌ Python 3 introuvable. Installez-le :"
    echo "   Debian/Ubuntu : sudo apt install python3 python3-pip python3-venv"
    echo "   Autres        : https://www.python.org/"
    exit 1
fi

# 2. Créer un environnement virtuel si absent
if [ ! -d ".venv" ]; then
    echo "🔧 Création de l'environnement virtuel..."
    python3 -m venv .venv
fi

# 3. Activer l'environnement virtuel
source .venv/bin/activate

# 4. Installer / mettre à jour les dépendances
echo "📦 Installation des dépendances..."
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt

# 5. Installer le navigateur Chromium pour Playwright (une seule fois)
echo "🌐 Vérification de Chromium (Playwright)..."
python3 -m playwright install chromium

# 6. Lancer le script en transmettant tous les arguments reçus
echo ""
echo "🚀 Démarrage du téléchargeur..."
echo ""
python3 download_pcloud.py "$@"
