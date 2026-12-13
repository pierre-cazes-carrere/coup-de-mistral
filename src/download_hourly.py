import logging
import time
from pathlib import Path

import requests

API_URL = "https://www.data.gouv.fr/api/1/datasets/donnees-climatologiques-de-base-horaires/"
DEPARTEMENTS = ["13", "84", "26", "07", "30"]
PERIODES = ["2010-2019", "2020-2024", "2025-2026"]
DOSSIER = Path("data/raw/hourly")
PAUSE_SECONDES = 1  # pause entre deux téléchargements, par politesse envers le serveur

Path("logs").mkdir(exist_ok=True)
DOSSIER.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename="logs/download_hourly.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def log(niveau, message):
    """Écrit dans le fichier de log ET à l'écran : le script ne se tait jamais."""
    logging.log(niveau, message)
    print(message)


def lister_ressources():
    """Renvoie un dictionnaire {titre du fichier: adresse de téléchargement}."""
    reponse = requests.get(API_URL, timeout=60)
    reponse.raise_for_status()
    return {res["title"]: res["url"] for res in reponse.json()["resources"]}


def telecharger(url, destination):
    """Télécharge par morceaux dans un fichier .part, renommé à la fin."""
    temporaire = destination.with_name(destination.name + ".part")
    with requests.get(url, stream=True, timeout=60) as reponse:
        reponse.raise_for_status()
        with open(temporaire, "wb") as fichier:
            for morceau in reponse.iter_content(chunk_size=1024 * 1024):
                fichier.write(morceau)
    temporaire.replace(destination)


def main():
    try:
        ressources = lister_ressources()
    except requests.RequestException as exc:
        log(logging.ERROR, f"Impossible de lister les fichiers de data.gouv.fr : {type(exc).__name__}")
        raise SystemExit(1)

    telecharges, ignores, echecs = 0, 0, 0
    for dep in DEPARTEMENTS:
        for periode in PERIODES:
            titre = f"HOR_departement_{dep}_periode_{periode}"
            url = ressources.get(titre)
            if url is None:
                log(logging.WARNING, f"{titre} : introuvable dans le catalogue")
                echecs += 1
                continue

            destination = DOSSIER / url.rsplit("/", 1)[-1]
            if destination.exists():
                log(logging.INFO, f"{destination.name} : déjà présent, ignoré")
                ignores += 1
                continue

            try:
                telecharger(url, destination)
                taille = destination.stat().st_size
                log(logging.INFO, f"{destination.name} : téléchargé ({taille} octets)")
                telecharges += 1
            except requests.RequestException as exc:
                log(logging.ERROR, f"{destination.name} : échec ({type(exc).__name__})")
                echecs += 1
            time.sleep(PAUSE_SECONDES)

    log(logging.INFO, f"Terminé : {telecharges} téléchargés, {ignores} ignorés, {echecs} échecs")
    if echecs:
        raise SystemExit(1)


if __name__ == "__main__":
    main()