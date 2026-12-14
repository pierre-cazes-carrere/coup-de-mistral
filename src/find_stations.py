from pathlib import Path

import numpy as np
import pandas as pd

# Départements autour du Rhône : à justifier dans ton cadrage
DEPARTEMENTS = ["13", "84", "26", "07", "30"]

# Seuils de présélection (mes choix de départ, à ajuster et justifier)
LONGITUDE_MIN = 4.5
LONGITUDE_MAX = 5.3
ALTITUDE_MAX = 250
OUVERTURE_AVANT = "2016-01-01"  # vise au moins 10 ans d'existence
DISTANCE_MIN_KM = 30            # une candidate doit être loin de Marignane

ID_MARIGNANE = "13054001"


def distance_km(lat1, lon1, lat2, lon2):
    """Distance à vol d'oiseau en km (formule de haversine)."""
    rayon_terre = 6371
    phi1, phi2 = np.radians(lat1), np.radians(lat2)
    d_phi = phi2 - phi1
    d_lambda = np.radians(lon2 - lon1)
    a = np.sin(d_phi / 2) ** 2 + np.cos(phi1) * np.cos(phi2) * np.sin(d_lambda / 2) ** 2
    return 2 * rayon_terre * np.arcsin(np.sqrt(a))


stations = pd.read_csv(
    "data/raw/liste_stations.csv",
    sep=";",
    dtype=str,  # garde les zéros initiaux des identifiants
)

# Nettoyage : on retire les espaces autour des noms de colonnes et des valeurs
stations.columns = stations.columns.str.strip()
stations = stations.apply(lambda colonne: colonne.str.strip())

# Conversion des nombres (errors="coerce" : une valeur illisible devient vide
# au lieu de faire planter le script)
stations["Latitude"] = pd.to_numeric(stations["Latitude"], errors="coerce")
stations["Longitude"] = pd.to_numeric(stations["Longitude"], errors="coerce")
stations["Altitude"] = pd.to_numeric(stations["Altitude"], errors="coerce")
stations["Departement"] = stations["Id_station"].str[:2]

print("Nombre de stations dans la liste :", len(stations))

# 1. Station de référence
marignane = stations[stations["Id_station"] == ID_MARIGNANE].iloc[0]
print("\n--- Station de référence : MARIGNANE ---")
print(marignane.to_string())

# 2. Distance de chaque station à Marignane
stations["Dist_km"] = distance_km(
    marignane["Latitude"], marignane["Longitude"],
    stations["Latitude"], stations["Longitude"],
).round(0)

# 3. Présélection des candidates en amont
masque = (
    stations["Departement"].isin(DEPARTEMENTS)
    & stations["Longitude"].between(LONGITUDE_MIN, LONGITUDE_MAX)
    & (stations["Altitude"] < ALTITUDE_MAX)
    & (stations["Date_ouverture"] < OUVERTURE_AVANT)
    & (stations["Latitude"] > marignane["Latitude"])   # au nord de Marignane
    & (stations["Dist_km"] >= DISTANCE_MIN_KM)         # et pas une voisine
)
shortlist = stations[masque].sort_values("Latitude", ascending=False)

print("\n--- Présélection (du nord au sud) ---")
colonnes = ["Id_station", "Nom_usuel", "Latitude", "Longitude",
            "Altitude", "Date_ouverture", "Dist_km"]
print(shortlist[colonnes].to_string(index=False))
print("\nNombre de stations présélectionnées :", len(shortlist))

# 4. Sauvegarde de la présélection pour le script de classement
Path("data/processed").mkdir(parents=True, exist_ok=True)
shortlist[colonnes].to_csv("data/processed/candidates.csv", index=False)
print("Présélection enregistrée dans data/processed/candidates.csv")