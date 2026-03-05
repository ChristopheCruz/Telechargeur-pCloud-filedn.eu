#!/usr/bin/env python3
"""
Téléchargeur pCloud/filedn.eu via Playwright (navigateur headless).

Installation :
    pip install playwright requests
    playwright install chromium

Usage :
    python download_pcloud.py --url <URL> --dest <DOSSIER> [--delay <secondes>]

Exemples :
    python download_pcloud.py --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest "./téléchargements"
    python download_pcloud.py --url "https://filedn.eu/xxx/MON-DOSSIER/" --dest "./out" --delay 0.5
"""

import argparse
import os
import time
import requests
from pathlib import Path
from urllib.parse import unquote, urljoin

DEFAULT_URL   = "https://filedn.eu/l6D4NgA98xi4GH3bgNsrTfb/GEEK-ZONE/"
DEFAULT_DEST  = "./GEEK-ZONE"
DEFAULT_DELAY = 0.3

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
})

file_map = {}  # { download_url: local_path }


def download_file(url, local_path):
    Path(local_path).parent.mkdir(parents=True, exist_ok=True)

    if Path(local_path).exists():
        size = Path(local_path).stat().st_size
        if size > 0:
            print(f"  ✅ Déjà présent : {Path(local_path).name} ({size/1024:.0f} Ko)")
            return True

    print(f"  ⬇️  {Path(local_path).name}", end="", flush=True)
    try:
        with session.get(url, stream=True, timeout=120) as r:
            r.raise_for_status()
            total      = int(r.headers.get("content-length", 0))
            downloaded = 0
            with open(local_path, "wb") as f:
                for chunk in r.iter_content(chunk_size=65536):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        if total:
                            pct = downloaded * 100 // total
                            print(f"\r  ⬇️  {Path(local_path).name}  {pct}%  ({downloaded/1024/1024:.1f}/{total/1024/1024:.1f} Mo)", end="", flush=True)
        print(f"\r  ✔  {Path(local_path).name}  ({downloaded/1024/1024:.1f} Mo)                    ")
        return True
    except Exception as e:
        print(f"\n  ❌ Échec : {e}")
        if Path(local_path).exists():
            Path(local_path).unlink()
        return False


def explore(page, url, local_base, depth=0):
    """Navigue dans un dossier pCloud et récupère les liens fichiers/dossiers."""
    indent = "  " * depth
    print(f"{indent}📁 Exploration : {url}")

    try:
        page.goto(url, wait_until="networkidle", timeout=30000)
        page.wait_for_timeout(2000)  # laisser le JS se charger
    except Exception as e:
        print(f"{indent}  ⚠️  Erreur de navigation : {e}")
        return

    links = page.query_selector_all("table a[href], td a[href], a[href]")

    found_dirs  = []
    found_files = []

    for link in links:
        href = link.get_attribute("href") or ""
        text = link.inner_text().strip()

        # Ignorer navigation et liens externes inutiles
        if not href or text in ("Parent directory", "pCloud", "") :
            continue
        if href.startswith("mailto:") or "pcloud.com" in href:
            continue

        # Construire URL complète
        if href.startswith("http"):
            full_url = href
        elif href.startswith("/"):
            full_url = "https://filedn.eu" + href
        else:
            full_url = urljoin(url, href)

        # Dossier ou fichier ?
        if href.endswith("/"):
            folder_name = unquote(href.rstrip("/").split("/")[-1])
            if folder_name:
                found_dirs.append((full_url, folder_name))
        else:
            filename = unquote(full_url.split("/")[-1].split("?")[0])
            if filename and "." in filename:
                local_path = os.path.join(local_base, filename)
                found_files.append((full_url, local_path))

    print(f"{indent}  → {len(found_dirs)} dossier(s), {len(found_files)} fichier(s)")

    # Enregistrer les fichiers
    for dl_url, local_path in found_files:
        file_map[dl_url] = local_path
        print(f"{indent}  📄 {Path(local_path).name}")

    # Récursion dans les sous-dossiers
    for sub_url, folder_name in found_dirs:
        sub_local = os.path.join(local_base, folder_name)
        explore(page, sub_url, sub_local, depth + 1)


def main():
    parser = argparse.ArgumentParser(
        description="Téléchargeur pCloud / filedn.eu via Playwright"
    )
    parser.add_argument(
        "--url",
        default=DEFAULT_URL,
        metavar="URL",
        help=f"URL du dossier partagé pCloud (défaut : {DEFAULT_URL})",
    )
    parser.add_argument(
        "--dest",
        default=DEFAULT_DEST,
        metavar="DOSSIER",
        help=f"Dossier de destination local (défaut : {DEFAULT_DEST})",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=DEFAULT_DELAY,
        metavar="SEC",
        help=f"Délai en secondes entre chaque téléchargement (défaut : {DEFAULT_DELAY})",
    )
    args = parser.parse_args()

    start_url  = args.url
    output_dir = args.dest
    delay      = args.delay

    print("=" * 60)
    print("  🚀 Téléchargeur pCloud / filedn.eu  [mode Playwright]")
    print("=" * 60)
    print(f"  Source : {start_url}")
    print(f"  Dest.  : {os.path.abspath(output_dir)}")
    print(f"  Délai  : {delay} s")
    print("=" * 60)

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("\n❌ Playwright non installé. Lancez :")
        print("   pip install playwright")
        print("   playwright install chromium")
        return

    print("\n🌐 Phase 1 — Exploration de l'arborescence...\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        explore(page, start_url, output_dir)
        browser.close()

    print(f"\n{'=' * 60}")
    print(f"  📦 {len(file_map)} fichier(s) à télécharger")
    print(f"{'=' * 60}\n")

    if not file_map:
        print("⚠️  Aucun fichier détecté.")
        print("    → Essayez d'ouvrir manuellement l'URL dans votre navigateur")
        print(f"       {start_url}")
        print("    → et vérifiez que des fichiers/dossiers sont bien listés.")
        return

    print("⬇️  Phase 2 — Téléchargement...\n")

    ok, fail = 0, 0
    for url, path in file_map.items():
        if download_file(url, path):
            ok += 1
        else:
            fail += 1
        time.sleep(delay)

    print(f"\n{'=' * 60}")
    print(f"  🎉 Terminé !  ✔ {ok} téléchargés  ❌ {fail} échoués")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
