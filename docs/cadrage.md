# Cadrage de la collecte – Coup de Mistral, phase 1

> **Mode d'emploi de ce squelette (à supprimer à la fin).**
> Les blocs « À RÉDIGER » sont à écrire avec tes mots : c'est toi qui défendras ce document seul devant le jury, et les phrases que tu n'as pas écrites sont celles que tu sauras le moins expliquer.
> Les tableaux et les chiffres viennent de tes scripts, de tes logs et de ton historique Git. Relis-les en comparant avec tes sorties, et corrige ce qui ne correspond pas.
> Les mentions « à vérifier » sont des points que je n'ai pas pu confirmer dans la documentation officielle.

**Auteur :** … · **Date :** … · **Dépôt :** https://github.com/pierre-cazes-carrere/coup-de-mistral

---

## 1. Contexte et objectif

> **À RÉDIGER (4 à 6 lignes).** Dis ce que vise le projet Coup de Mistral (prévoir la veille si le mistral soufflera à Marseille le lendemain, puis alerter les usagers), ce que couvre cette phase 1 (collecter, nettoyer, stocker, exposer les données), et pourquoi on commence par les données.

---

## 2. Définition opérationnelle du mistral

### 2.1 Définition retenue

> Un jour (en UTC) est un **jour de mistral à Marignane** si, pendant au moins **1 heure** de ce jour, la **rafale maximale horaire dépasse 32 nœuds** (16,5 m/s, soit 59 km/h) avec une **direction comprise entre 270° et 360°**.

Sur 2016-2025, cette définition donne environ **69 jours par an** (environ 19 % des jours).

### 2.2 Les trois paramètres

| Paramètre | Valeur retenue | Source | Justification |
|---|---|---|---|
| Seuil de rafale | > 32 nœuds (16,5 m/s ≈ 59 km/h) | Définition de Météo-France | _À RÉDIGER : pourquoi tu t'alignes sur Météo-France plutôt que sur une définition non officielle._ |
| Secteur de direction | de 270° à 360° | « Vent de nord-ouest » (Météo-France) | _À RÉDIGER : un quart de cercle centré sur 315° (le nord-ouest), avec une marge large. Appuie-toi sur ton exploration : en resserrant à 290°-350°, on perd 2 à 3 jours par an sur 69._ |
| Durée minimale | 1 heure | Façon de compter des bulletins mensuels de Météo-France (extraits lus, **à vérifier** dans les bulletins complets) | _À RÉDIGER : pourquoi 1 h, et la limite que tu assumes (une rafale isolée compte)._ |

**Précisions à écrire :**
- La rafale doit **dépasser** le seuil (strictement), comme dans la formulation de Météo-France.
- Variables utilisées : `FXI` (rafale maximale horaire, en m/s) et `DXI` (direction de cette rafale). Ce sens est déduit des noms et des valeurs : **à vérifier** dans la documentation des données climatologiques.
- Conversions : 1 nœud = 0,514444 m/s = 1,852 km/h.
- Les bulletins parlent de 60 km/h alors que 32 nœuds valent 59 km/h : écart minime, à citer parmi les explications possibles des petits écarts au Palier 2.

### 2.3 Ce que montre l'exploration (script `src/explore_mistral.py`)

Jours de mistral par an à Marignane, 2016-2025, selon les trois paramètres :

| Seuil | Secteur | 1 h | 3 h | 6 h |
|---|---|---|---|---|
| 25 nœuds (46 km/h) | 270-360 | 111,9 | 78,5 | 58,7 |
| 25 nœuds (46 km/h) | 290-020 | 106,1 | 75,4 | 55,6 |
| 25 nœuds (46 km/h) | 290-350 | 105,2 | 75,1 | 55,3 |
| **32 nœuds (59 km/h)** | **270-360** | **68,7** | 45,8 | 31,1 |
| 32 nœuds (59 km/h) | 290-020 | 66,4 | 44,7 | 30,5 |
| 32 nœuds (59 km/h) | 290-350 | 66,4 | 44,6 | 30,4 |
| 40 nœuds (74 km/h) | 270-360 | 33,9 | 20,5 | 13,5 |
| 40 nœuds (74 km/h) | 290-020 | 33,4 | 20,4 | 13,5 |
| 40 nœuds (74 km/h) | 290-350 | 33,4 | 20,4 | 13,5 |

> **À RÉDIGER (3 à 5 lignes).** Que montre ce tableau ? Quel paramètre fait le plus varier le nombre de jours, lequel le moins ? Fais le lien avec la question « combien de jours de mistral par an ? », dont la réponse dépend de la définition.

### 2.4 Alternatives écartées

| Alternative | Effet sur le comptage | Pourquoi écartée |
|---|---|---|
| Seuil de 25 ou 40 nœuds | environ 112 ou 34 jours par an | _À RÉDIGER_ |
| Durée de 3 h ou 6 h | environ 46 ou 31 jours par an | _À RÉDIGER (tu t'es alignée sur la façon de compter des bulletins)_ |
| Secteur resserré 290°-350° | 66,4 jours par an | _À RÉDIGER_ |
| Définition « informelle » (vent moyen d'au moins 5 m/s) | _à compléter avec la sortie du script_ | Source non officielle ; porte sur le vent moyen et non sur la rafale |
| Définition « dynamique » de l'article de *Climatologie* (2016) | environ 30 jours par an selon son résumé | _À RÉDIGER : elle repose sur la dynamique de l'atmosphère en altitude, alors que tes données sont des mesures de surface ; tu as préféré la définition officielle de Météo-France._ |

### 2.5 Limites de la définition

- Elle repose uniquement sur des **mesures de surface** : elle compte sans doute des jours de vent de nord-ouest qui ne sont pas du vrai mistral (environ 69 jours par an contre environ 30 pour la définition dynamique).
- Une **rafale isolée** (un orage, par exemple) suffit à compter un jour.
- Un « jour » est un jour **UTC**.
- La rafale et sa direction sont celles de **l'heure la plus forte** du jour, pas d'une moyenne.

---

## 3. Choix des stations

### 3.1 Station de référence

**Marseille-Marignane** (`13054001`), altitude 6 m, ouverte en 1920. C'est la station imposée par le sujet, celle où l'on mesure le mistral et où l'on étiquette les jours.

### 3.2 Pourquoi des stations en amont ?

> **À RÉDIGER (6 à 10 lignes, c'est une exigence du sujet).** Explique avec tes mots :
> - le trajet du mistral : de la zone anticyclonique et de la dépression jusqu'au couloir de la vallée du Rhône, puis vers la mer ;
> - pourquoi une station située plus au nord voit le vent **avant** Marignane (l'« avance » qu'elle apporte) ;
> - pourquoi l'écart de pression entre deux stations mesure la « poussée » qui alimente le vent ;
> - pourquoi les stations voisines de Marignane n'apportent pas d'avance (elles voient le vent en même temps qu'elle) ;
> - le compromis : plus une station est loin, plus l'avance est grande, mais plus le lien avec Marignane s'affaiblit.

### 3.3 Méthode de choix

**Étape 1 : présélection géographique** (script `src/find_stations.py`). Critères appliqués à la liste officielle de 2 148 stations :

| Critère | Valeur | Rôle |
|---|---|---|
| Départements | 13, 84, 26, 07, 30 | Région du couloir rhodanien |
| Longitude | de 4,5° à 5,3° | Dans l'axe de la vallée, hors reliefs latéraux |
| Altitude | inférieure à 250 m | Fond de vallée |
| Ouverture | avant 2016 | Historique d'au moins 10 ans |
| Position | au nord de Marignane | En amont |
| Distance à Marignane | d'au moins 30 km (formule de haversine) | Exclut les stations voisines |

Résultat : **31 stations candidates**. Ces seuils sont des choix de départ, que tu justifies dans ton rapport.

> **À RÉDIGER (3 lignes).** Explique la formule de haversine en une phrase (distance à vol d'oiseau sur une sphère, parce que les degrés de longitude et de latitude n'ont pas la même longueur).

**Étape 2 : classement sur les données** (script `src/rank_stations.py`). Pour chaque candidate, on mesure la complétude de `FF` (vent moyen), `DD` (direction), `FXI` (rafale) et `PMER` (pression ramenée au niveau de la mer) sur **2016-2025, soit 87 672 heures attendues**. Une station est éligible si les quatre variables atteignent **95 %**.

Le seuil de 95 % est conventionnel (il tolère environ 6 mois de trous cumulés). Le résultat n'en dépend pas : les stations sont soit à plus de 99 %, soit à 0 % pour la pression, donc la même liste de 5 sort pour n'importe quel seuil entre 1 % et 99,6 %.

### 3.4 Résultat du classement

Stations éligibles :

| Station | Identifiant | Distance à Marignane | FF | DD | FXI | PMER |
|---|---|---|---|---|---|---|
| Orange | 84087001 | 84 km | 100,0 % | 99,9 % | 100,0 % | 100,0 % |
| Valence-Chabeuil | 26064001 | 165 km | 99,9 % | 99,9 % | 99,9 % | 99,9 % |
| Carpentras | 84031001 | 73 km | 99,9 % | 99,7 % | 99,9 % | 99,9 % |
| Avignon | 84007005 | 58 km | 99,7 % | 99,6 % | 99,7 % | 99,9 % |
| Montélimar | 26198001 | 133 km | 100,0 % | 99,9 % | 100,0 % | 99,7 % |

La station de référence (Marignane) est à 100 % sur les quatre variables.

Stations écartées (26 sur 31) :
- **7 stations** mesurent le vent (plus de 99 %) mais **aucune pression** : Visan, Albon, Pujaut, Eyragues, Arles, Tarascon, Cabrières-d'Avignon.
- **Étoile** : environ 49 % de vent et pas de pression.
- **18 stations** n'ont aucune des quatre variables renseignées.

> **À RÉDIGER (3 à 5 lignes).** Commente : c'est la présence d'un capteur de pression qui sépare les stations, pas le réglage du seuil.

### 3.5 Décision

**Stations retenues : Marignane (référence) et les 5 stations éligibles.**

| Station | Identifiant | Latitude | Longitude | Altitude | Ouverture | Distance |
|---|---|---|---|---|---|---|
| Marignane | 13054001 | 43,437 | 5,2115 | 6 m | 1920-09-01 | 0 km |
| Avignon | 84007005 | 43,911 | 4,903 | 34 m | 1993-10-31 | 58 km |
| Carpentras | 84031001 | 44,084 | 5,058 | 98 m | 1963-08-26 | 73 km |
| Orange | 84087001 | 44,145 | 4,861 | 57 m | 1948-01-01 | 84 km |
| Montélimar | 26198001 | 44,581 | 4,733 | 73 m | 1920-06-23 | 133 km |
| Valence-Chabeuil | 26064001 | 44,915 | 4,972 | 163 m | 1973-01-01 | 165 km |

> **À RÉDIGER (3 à 5 lignes).** Justifie le choix de **garder les cinq** stations éligibles plutôt que d'en choisir trois. Idée de départ : toutes passent le même critère mesuré, aucune n'est écartée sur une intuition, et un éventuel tri plus fin se fera à l'étape de modélisation. Mentionne que le sujet demande « au moins trois » stations en amont.

### 3.6 Limites

- Les distances sont **à vol d'oiseau**, pas le long du couloir.
- Avignon, Carpentras et Orange sont à moins de 30 km les unes des autres : leurs mesures se ressembleront.
- La complétude est calculée **sur 10 ans d'un bloc** : je n'ai pas vérifié si les trous sont concentrés sur une saison (par exemple l'hiver, saison où le mistral est fréquent).
- Les **codes qualité** (`QFF`, `QPMER`...) ne sont pas encore utilisés : une valeur présente peut être marquée comme douteuse. À traiter au nettoyage (Palier 2).

---

## 4. Spécifications techniques de la collecte

### 4.1 Sources

| Type de source | Source | Format | Fréquence | Rôle | État |
|---|---|---|---|---|---|
| API REST | API Données d'observation v1 (portail Météo-France) | JSON, CSV ou GeoJSON | 6 min / horaire | Observations récentes | Premier appel réalisé |
| Fichiers | Données climatologiques de base horaires (data.gouv.fr) | CSV compressés (`.csv.gz`), par département et par période | Horaire | Historique sur 10 ans | Téléchargement et filtrage réalisés |
| Web | Bulletins climatologiques mensuels régionaux (Météo-France) | PDF | Mensuelle | Vérifier tes comptages de jours de mistral | À faire (Palier 2) |
| Base de données | Table de référence des stations | SQL | Statique | Stations utilisées par le script | À faire (Palier 2) |
| Big data | Données au pas de 6 minutes | Parquet, interrogé avec Spark SQL (PySpark) | 6 min | Grand volume | À faire (Palier 2) |

### 4.2 Contraintes d'accès

| Source | Compte | Authentification | Quota et limites |
|---|---|---|---|
| API Météo-France | Compte gratuit sur portail-api.meteofrance.fr | **Clé d'API**, envoyée dans l'en-tête `apikey` (l'en-tête `Authorization: Bearer` est refusé avec un 401 : test comparatif dans `src/diag_key.py`) | 50 requêtes par minute ; clé valable **jusqu'au 9 décembre 2027** ; l'API ne conserve que **24 h** de données |
| data.gouv.fr | Aucun | Aucune (API publique) | Pause d'une seconde entre deux téléchargements, par politesse |

À compléter : **conditions d'utilisation / licences** de chaque source (**à vérifier** sur les pages du jeu de données et du portail).

### 4.3 Volumes

- 15 fichiers téléchargés (5 départements × 3 périodes), environ **704 Mo** compressés.
- **21 414 368** lignes lues, dont **891 322** pour les 6 stations retenues. Après le filtre sur 2016-2025, il reste **526 002** lignes (aucun doublon), soit environ 87 600 heures par station.
- Le fichier 2025-2026 est **mis à jour tous les jours** : note la **date de téléchargement** dans le README.

### 4.4 Langages et outils

Python 3.13 (pandas, numpy, requests, python-dotenv), Git et GitHub. Prévus au Palier 2 et 3 : PySpark, PostgreSQL, FastAPI, pdfplumber.

> **À RÉDIGER (3 à 5 lignes).** Justifie quelques choix (pourquoi pandas pour ce volume, pourquoi lire les fichiers par morceaux, pourquoi PostgreSQL plus tard).

### 4.5 Secrets et gestion des erreurs

- Aucune clé dans le dépôt : `.env` ignoré par Git (vérifié avec `git check-ignore -v .env`), `.env.example` publié avec des valeurs bidon.
- Les scripts écrivent un log (`logs/`) et s'arrêtent avec une erreur explicite en cas d'échec : source injoignable, fichier absent, lecture impossible.
- Les téléchargements passent par un fichier temporaire `.part`, renommé à la fin, pour ne jamais prendre un fichier tronqué pour un fichier complet.

---

## 5. Scripts et traçabilité

| Script | Rôle | Commit |
|---|---|---|
| `src/check_env.py` | Vérifie que la clé est chargée, sans l'afficher | _à compléter_ |
| `src/test_api.py`, `src/list_stations.py` | Premier appel à l'API ; liste des stations | `9747aca` |
| `src/diag_key.py` | Compare les deux en-têtes d'authentification | `9747aca` |
| `docs/meteofrance_observation_swagger.json` | Documentation de l'API | `0f05520` |
| `src/download_hourly.py` | Télécharge les 15 fichiers d'historique | `deec01c` |
| `src/find_stations.py` | Présélection géographique des stations | `8473c06` |
| `src/rank_stations.py` | Classement sur les mesures réelles | `eb74378` |
| `src/filter_hourly.py` | Filtre l'historique sur les 6 stations et 2016-2025 | `30a91c5` |
| `src/explore_mistral.py` | Compte les jours de mistral selon la définition | _à compléter_ |

Ordre d'exécution : `download_hourly.py` → `find_stations.py` → `rank_stations.py` → `filter_hourly.py` → `explore_mistral.py`. (`list_stations.py` doit avoir tourné avant `find_stations.py`.)

---

## 6. Points à vérifier

- Sens exact de `FXI`, `DXI`, `FF`, `DD`, `PMER`, des codes qualité (`Q...`) et de la colonne `Pack`.
- Licences et conditions d'utilisation des sources.
- Façon de compter les jours de mistral dans les bulletins complets (durée, direction).
- Répartition des trous de données dans le temps.

## 7. Suite (Palier 2)

Les trois sources restantes (web, base de données, big data), les requêtes SQL et Spark SQL (`queries.md`), le script d'agrégation avec conversions d'unités et comptage des lignes écartées par règle, l'étiquette « jour de mistral » à Marignane et la comparaison avec les bulletins.
