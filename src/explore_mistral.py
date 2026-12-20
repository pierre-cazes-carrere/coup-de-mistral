from pathlib import Path

import pandas as pd

ENTREE = Path("data/processed/hourly_filtered.csv")
SORTIE = Path("data/processed/exploration_mistral.csv")
ID_MARIGNANE = "13054001"

# Variable de direction utilisée avec la rafale : DXI (direction de la rafale)
# ou DD (direction du vent moyen). À confirmer dans la documentation Météo-France.
COLONNE_DIRECTION = "DXI"

NOEUD_EN_MS = 0.514444   # 1 nœud = 0,514444 m/s
NOEUD_EN_KMH = 1.852     # 1 nœud = 1,852 km/h

# Les trois paramètres de la définition, avec quelques valeurs à comparer
SEUILS_NOEUDS = [25, 32, 40]                      # 32 = définition Météo-France
SECTEURS = {                                       # (début, fin) en degrés
    "270-360 (quart nord-ouest)": (270, 360),
    "290-350 (nord-ouest resserré)": (290, 350),
    "290-020 (nord-ouest à nord)": (290, 20),      # traverse le 0° (nord)
}
DUREES_HEURES = [1, 3, 6]                          # heures consécutives, dans un même jour


def dans_secteur(angles, debut, fin):
    """Vrai si l'angle est dans le secteur. Gère un secteur qui traverse 0° (ex. 290 à 20)."""
    if debut <= fin:
        return angles.between(debut, fin)
    return (angles >= debut) | (angles <= fin)


def plus_longue_serie(serie):
    """Longueur de la plus longue suite d'heures consécutives où la condition est vraie."""
    groupes = (serie != serie.shift()).cumsum()
    longueurs = serie.groupby(groupes).sum()
    return int(longueurs.max()) if len(longueurs) else 0


df = pd.read_csv(ENTREE, sep=";", dtype={"NUM_POSTE": str},
                 usecols=["NUM_POSTE", "date_utc", "FF", "FXI", "DD", "DXI"],
                 parse_dates=["date_utc"])
df = df[df["NUM_POSTE"] == ID_MARIGNANE].sort_values("date_utc").reset_index(drop=True)
df["jour"] = df["date_utc"].dt.date
n_annees = df["date_utc"].dt.year.nunique()
print(f"Marignane : {len(df)} heures, {df['jour'].nunique()} jours, {n_annees} années")
print(f"Direction utilisée avec la rafale : {COLONNE_DIRECTION}\n")


def jours_par_duree(condition):
    """Pour une condition horaire, compte les jours où elle dure au moins N heures de suite."""
    series = condition.groupby(df["jour"]).apply(plus_longue_serie)
    return {d: int((series >= d).sum()) for d in DUREES_HEURES}


lignes = []
for seuil in SEUILS_NOEUDS:
    seuil_ms = seuil * NOEUD_EN_MS
    for nom_secteur, (debut, fin) in SECTEURS.items():
        condition = (df["FXI"] > seuil_ms) & dans_secteur(df[COLONNE_DIRECTION], debut, fin)
        for duree, nb_jours in jours_par_duree(condition).items():
            lignes.append({"seuil_noeuds": seuil,
                           "seuil_kmh": round(seuil * NOEUD_EN_KMH),
                           "secteur": nom_secteur,
                           "duree_h": duree,
                           "jours_par_an": round(nb_jours / n_annees, 1)})

resultats = pd.DataFrame(lignes)
tableau = resultats.pivot_table(index=["seuil_noeuds", "seuil_kmh", "secteur"],
                                columns="duree_h", values="jours_par_an")
tableau.columns = [f"{d} h" for d in tableau.columns]
print("Jours de mistral par an à Marignane, selon la définition (rafale > seuil) :\n")
print(tableau.to_string())

# Pour comparaison : une définition « informelle » basée sur le vent MOYEN (FF)
# (d'après une source non officielle : au moins 5 m/s, secteur nord-ouest, 6 h de suite)
cond_info = (df["FF"] >= 5) & dans_secteur(df["DD"], 270, 360)
nb = jours_par_duree(cond_info)[6]
print(f"\nDéfinition informelle (vent moyen >= 5 m/s, secteur 270-360, 6 h) : "
      f"{round(nb / n_annees, 1)} jours par an")

SORTIE.parent.mkdir(parents=True, exist_ok=True)
resultats.to_csv(SORTIE, sep=";", index=False)
print("\nRésultats enregistrés dans", SORTIE)