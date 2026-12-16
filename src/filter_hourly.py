import logging
from pathlib import Path

import pandas as pd

DOSSIER = Path("data/raw/hourly")
SORTIE = Path("data/processed/hourly_filtered.csv")
ECHANTILLON = Path("data/sample/hourly_sample.csv")

# Les 6 stations retenues : la référence et les 5 stations éligibles en amont
STATIONS = {
    "13054001": "MARIGNANE",
    "84007005": "AVIGNON",
    "84031001": "CARPENTRAS",
    "84087001": "ORANGE",
    "26198001": "MONTELIMAR",
    "26064001": "VALENCE-CHABEUIL",
}

# Période retenue : celle sur laquelle les stations ont été validées (rank_stations.py)
DEBUT = pd.Timestamp("2016-01-01 00:00")
FIN = pd.Timestamp("2025-12-31 23:00")

# Colonnes conservées : identité de la station, heure, vent, rafale, pression
# (chaque mesure est accompagnée de sa colonne de qualité, qui commence par Q)
COLONNES = ["NUM_POSTE", "NOM_USUEL", "LAT", "LON", "ALTI", "AAAAMMJJHH",
            "FF", "QFF", "DD", "QDD", "FXI", "QFXI", "DXI", "QDXI",
            "PMER", "QPMER", "PSTAT", "QPSTAT"]

Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    filename="logs/filter_hourly.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def log(niveau, message):
    """Écrit dans le fichier de log ET à l'écran : le script ne se tait jamais."""
    logging.log(niveau, message)
    print(message)


fichiers = sorted(DOSSIER.glob("*.csv.gz"))
if not fichiers:
    log(logging.ERROR, "Aucun fichier dans data/raw/hourly : lance d'abord download_hourly.py")
    raise SystemExit(1)

lignes_lues = 0
morceaux = []
for fichier in fichiers:
    lues_fichier = 0
    try:
        for morceau in pd.read_csv(fichier, sep=";", usecols=COLONNES,
                                   dtype=str, chunksize=500_000):
            lues_fichier += len(morceau)
            morceau = morceau[morceau["NUM_POSTE"].isin(STATIONS)]
            if not morceau.empty:
                morceaux.append(morceau)
    except (ValueError, OSError, EOFError) as exc:
        log(logging.ERROR, f"{fichier.name} : lecture impossible ({type(exc).__name__})")
        raise SystemExit(1)
    lignes_lues += lues_fichier
    log(logging.INFO, f"{fichier.name} : {lues_fichier} lignes lues")

if not morceaux:
    log(logging.ERROR, "Aucune ligne trouvée pour les stations demandées")
    raise SystemExit(1)

df = pd.concat(morceaux, ignore_index=True)
apres_stations = len(df)

# Règle 1 : on garde seulement la période retenue
df["date_utc"] = pd.to_datetime(df["AAAAMMJJHH"], format="%Y%m%d%H")
df = df[(df["date_utc"] >= DEBUT) & (df["date_utc"] <= FIN)]
apres_periode = len(df)

# Règle 2 : on supprime les doublons (même station, même heure)
df = df.drop_duplicates(subset=["NUM_POSTE", "date_utc"])
apres_doublons = len(df)

df = df.sort_values(["NUM_POSTE", "date_utc"])

log(logging.INFO, f"Lignes lues au total : {lignes_lues}")
log(logging.INFO, f"Lignes des {len(STATIONS)} stations retenues : {apres_stations} "
                  f"({lignes_lues - apres_stations} écartées : autres stations)")
log(logging.INFO, f"Lignes dans la période {DEBUT.date()} à {FIN.date()} : {apres_periode} "
                  f"({apres_stations - apres_periode} écartées : hors période)")
log(logging.INFO, f"Lignes après doublons : {apres_doublons} "
                  f"({apres_periode - apres_doublons} écartées : doublons)")

log(logging.INFO, "Lignes par station :")
for numero, nombre in df.groupby("NUM_POSTE").size().items():
    log(logging.INFO, f"  {numero} {STATIONS[numero]} : {nombre}")
absentes = [n for n in STATIONS if n not in set(df["NUM_POSTE"])]
for numero in absentes:
    log(logging.WARNING, f"  {numero} {STATIONS[numero]} : AUCUNE ligne")

SORTIE.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(SORTIE, sep=";", index=False)
log(logging.INFO, f"Fichier écrit : {SORTIE}")

# Petit échantillon (une semaine) à versionner : les gros fichiers n'iront pas sur GitHub
echantillon = df[(df["date_utc"] >= "2024-01-01") & (df["date_utc"] < "2024-01-08")]
ECHANTILLON.parent.mkdir(parents=True, exist_ok=True)
echantillon.to_csv(ECHANTILLON, sep=";", index=False)
log(logging.INFO, f"Échantillon écrit : {ECHANTILLON} ({len(echantillon)} lignes)")