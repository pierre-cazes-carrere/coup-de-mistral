from pathlib import Path

import pandas as pd

DOSSIER = Path("data/raw/hourly")
CANDIDATES = Path("data/processed/candidates.csv")
SORTIE = Path("data/processed/ranking.csv")
ID_MARIGNANE = "13054001"

# Critères (à écrire dans le document de cadrage AVANT de lancer le script)
DEBUT = pd.Timestamp("2016-01-01 00:00")
FIN = pd.Timestamp("2025-12-31 23:00")
HEURES_ATTENDUES = int((FIN - DEBUT) / pd.Timedelta(hours=1)) + 1
VARIABLES = ["FF", "DD", "FXI", "PMER"]
COMPLETUDE_MIN = 95.0  # % minimum, pour chaque variable

candidats = pd.read_csv(CANDIDATES, dtype={"Id_station": str})
ids = set(candidats["Id_station"]) | {ID_MARIGNANE}

# Lecture par morceaux : les fichiers sont trop gros pour tout charger d'un coup
colonnes = ["NUM_POSTE", "AAAAMMJJHH"] + VARIABLES
morceaux = []
for fichier in sorted(DOSSIER.glob("*.csv.gz")):
    print("Lecture de", fichier.name)
    for morceau in pd.read_csv(fichier, sep=";", usecols=colonnes,
                               dtype=str, chunksize=500_000):
        morceau = morceau[morceau["NUM_POSTE"].isin(ids)]
        if not morceau.empty:
            morceaux.append(morceau)

df = pd.concat(morceaux, ignore_index=True)
df["date"] = pd.to_datetime(df["AAAAMMJJHH"], format="%Y%m%d%H")
df = df[(df["date"] >= DEBUT) & (df["date"] <= FIN)]

avant = len(df)
df = df.drop_duplicates(subset=["NUM_POSTE", "date"])
print("Doublons supprimés :", avant - len(df))

for variable in VARIABLES:
    df[variable] = pd.to_numeric(df[variable], errors="coerce")

# Par station : heures présentes et valeurs renseignées pour chaque variable
resume = df.groupby("NUM_POSTE").agg(
    heures_presentes=("date", "count"),
    **{f"{v}_ok": (v, "count") for v in VARIABLES},
)
for variable in VARIABLES:
    resume[f"{variable}_%"] = (resume[f"{variable}_ok"] / HEURES_ATTENDUES * 100).round(1)

# On repart de la liste complète : une station absente des fichiers apparaît à 0 %
base = candidats[["Id_station", "Nom_usuel", "Dist_km"]]
marignane = pd.DataFrame([{"Id_station": ID_MARIGNANE,
                           "Nom_usuel": "MARIGNANE", "Dist_km": 0.0}])
base = pd.concat([marignane, base], ignore_index=True)
table = base.merge(resume, left_on="Id_station", right_index=True, how="left")

pourcentages = [f"{v}_%" for v in VARIABLES]
table[pourcentages] = table[pourcentages].fillna(0)
table["heures_presentes"] = table["heures_presentes"].fillna(0).astype(int)
table["eligible"] = (table[pourcentages] >= COMPLETUDE_MIN).all(axis=1)
table = table.sort_values(["eligible", "PMER_%", "FXI_%"], ascending=False)

affichage = ["Id_station", "Nom_usuel", "Dist_km", "heures_presentes"] + pourcentages + ["eligible"]
print(f"\nHeures attendues par station : {HEURES_ATTENDUES}")
print(table[affichage].to_string(index=False))
print("\nStations éligibles (candidates + Marignane) :", int(table["eligible"].sum()))

SORTIE.parent.mkdir(parents=True, exist_ok=True)
table.to_csv(SORTIE, index=False, sep=";")
print("Résultat enregistré dans", SORTIE)