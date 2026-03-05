@echo off
REM ─────────────────────────────────────────────────────────────────────────────
REM  run.bat  —  Lanceur Windows
REM
REM  Usage :
REM    run.bat [--url <URL>] [--dest <DOSSIER>] [--delay <secondes>]
REM
REM  Exemples :
REM    run.bat
REM    run.bat --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest ".\out"
REM    run.bat --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest ".\out" --delay 0.5
REM ─────────────────────────────────────────────────────────────────────────────

setlocal enabledelayedexpansion

REM 1. Vérifier que Python est disponible
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python introuvable.
    echo          Installez-le depuis https://www.python.org/
    echo          Cochez "Add Python to PATH" lors de l'installation.
    pause
    exit /b 1
)

REM 2. Créer un environnement virtuel si absent
if not exist ".venv\" (
    echo [INFO] Creation de l'environnement virtuel...
    python -m venv .venv
)

REM 3. Activer l'environnement virtuel
call .venv\Scripts\activate.bat

REM 4. Installer / mettre à jour les dépendances
echo [INFO] Installation des dependances...
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt

REM 5. Installer le navigateur Chromium pour Playwright (une seule fois)
echo [INFO] Verification de Chromium (Playwright)...
python -m playwright install chromium

REM 6. Lancer le script en transmettant tous les arguments reçus
echo.
echo [INFO] Demarrage du telechargeur...
echo.
python download_pcloud.py %*

pause
