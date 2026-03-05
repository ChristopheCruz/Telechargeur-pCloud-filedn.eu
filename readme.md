# Téléchargeur pCloud / filedn.eu

Script Python qui explore et télécharge automatiquement l'intégralité d'un
répertoire partagé sur **pCloud** (via le domaine `filedn.eu`) en utilisant
**Playwright** pour naviguer dans l'interface web et **requests** pour
effectuer les téléchargements.

---

## Fonctionnement

1. **Phase 1 — Exploration** : un navigateur Chromium (headless ou visible)
   parcourt récursivement les dossiers de l'URL source et collecte tous les
   liens de téléchargement.
2. **Phase 2 — Téléchargement** : chaque fichier est téléchargé avec une
   barre de progression et sauvegardé localement en respectant l'arborescence
   d'origine.
3. **Reprise automatique** : si un fichier existe déjà et n'est pas vide, il
   est ignoré (pas de double téléchargement).

---

## Paramètres

Le script accepte trois arguments en ligne de commande :

| Paramètre | Description                             | Défaut                                           |
| --------- | --------------------------------------- | ------------------------------------------------ |
| `--url`   | URL du dossier partagé pCloud           | `https://filedn.eu/l6D4NgA98xi4GH3bgNsrTfb/GEEK-ZONE/` |
| `--dest`  | Dossier de destination local            | `./GEEK-ZONE`                                    |
| `--delay` | Délai (secondes) entre chaque fichier   | `0.3`                                            |

Exemples d'utilisation directe :

```bash
# Avec les valeurs par défaut
python download_pcloud.py

# Avec URL et dossier personnalisés
python download_pcloud.py --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest "./mes-fichiers"

# Avec délai réduit
python download_pcloud.py --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest "./out" --delay 0.1
```

---

## Prérequis — Linux / macOS

| Outil  | Version | Installation                                    |
| ------ | ------- | ----------------------------------------------- |
| Python | 3.8+    | `sudo apt install python3 python3-pip python3-venv` (Debian/Ubuntu) |
| pip    | inclus  | `sudo apt install python3-pip`                  |

Vérification :

```bash
python3 --version
pip3 --version
```

## Prérequis — Windows

| Outil  | Version | Installation                                    |
| ------ | ------- | ----------------------------------------------- |
| Python | 3.8+    | [python.org](https://www.python.org/) — cocher **"Add Python to PATH"** |
| pip    | inclus  | fourni avec Python                              |

Vérification (invite de commandes ou PowerShell) :

```bat
python --version
pip --version
```

> **Note WSL** : si vous utilisez le Sous-système Windows pour Linux (WSL),
> suivez les instructions Linux ci-dessus.

---

## Lancement rapide

### Linux / macOS

```bash
# Avec les valeurs par défaut
bash run.sh

# Avec paramètres personnalisés
bash run.sh --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest "./mes-fichiers"
bash run.sh --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest "./out" --delay 0.1
```

### Windows

```bat
REM Avec les valeurs par défaut
run.bat

REM Avec paramètres personnalisés
run.bat --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest ".\mes-fichiers"
run.bat --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest ".\out" --delay 0.1
```

Les scripts `run.sh` / `run.bat` effectuent automatiquement :

- la création de l'environnement virtuel `.venv/` ;
- l'installation des dépendances (`requirements.txt`) ;
- l'installation de Chromium via Playwright ;
- le lancement du téléchargeur avec les paramètres transmis.

---

## Installation manuelle (optionnelle)

Si vous préférez ne pas utiliser les scripts de lancement automatiques :

### Étapes Linux / macOS

```bash
# Créer et activer un environnement virtuel
python3 -m venv .venv
source .venv/bin/activate

# Installer les dépendances Python
pip install -r requirements.txt

# Installer le navigateur Chromium utilisé par Playwright
python3 -m playwright install chromium

# Lancer le script
python3 download_pcloud.py --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest "./out"
```

> Sur certaines distributions, des dépendances système sont nécessaires.
> Si l'installation échoue : `python3 -m playwright install-deps chromium`

### Étapes Windows

```bat
REM Créer et activer un environnement virtuel
python -m venv .venv
.venv\Scripts\activate.bat

REM Installer les dépendances Python
pip install -r requirements.txt

REM Installer le navigateur Chromium utilisé par Playwright
python -m playwright install chromium

REM Lancer le script
python download_pcloud.py --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest ".\out"
```

---

## Structure du projet

```text
.
├── download_pcloud.py   # Script principal
├── requirements.txt     # Dépendances Python
├── run.sh               # Lanceur Linux / macOS
├── run.bat              # Lanceur Windows
└── readme.md            # Ce fichier
```

---

## Dépendances

| Paquet       | Rôle                                                 |
| ------------ | ---------------------------------------------------- |
| `playwright` | Pilotage du navigateur Chromium pour explorer pCloud |
| `requests`   | Téléchargement HTTP des fichiers                     |

---

## Problèmes courants

| Symptôme | Solution |
| -------- | -------- |
| `Playwright non installé` | `pip install playwright && playwright install chromium` |
| `Aucun fichier détecté` | Vérifier que l'URL `--url` est accessible dans un navigateur |
| Dépendances système manquantes (Linux) | `python3 -m playwright install-deps chromium` |
| Téléchargement bloqué | Augmenter le `timeout` dans `download_file()` (défaut : 120 s) |
| Erreur de permission (Linux) | `chmod +x run.sh` |
| `python` introuvable (Linux) | Utiliser `python3` — ou créer un alias : `alias python=python3` |

---

## Licence

Usage personnel. Respectez les conditions d'utilisation de pCloud / filedn.eu.
