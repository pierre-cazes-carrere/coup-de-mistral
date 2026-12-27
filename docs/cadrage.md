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

|Paramètre|Valeur retenue|Source|Justification|
|-|-|-|-|
|Seuil de rafale|> 32 nœuds (16,5 m/s ≈ 59 km/h)|Définition de Météo-France|*À RÉDIGER : pourquoi tu t'alignes sur Météo-France plutôt que sur une définition non officielle.*|
|Secteur de direction|de 270° à 360°|« Vent de nord-ouest » (Météo-France)|*À RÉDIGER : un quart de cercle centré sur 315° (le nord-ouest), avec une marge large. Appuie-toi sur ton exploration : en resserrant à 290°-350°, on perd 2 à 3 jours par an sur 69.*|
|Durée minimale|1 heure|Façon de compter des bulletins mensuels de Météo-France (extraits lus, **à vérifier** dans les bulletins complets)|*À RÉDIGER : pourquoi 1 h, et la limite que tu assumes (une rafale isolée compte).*|

**Précisions à écrire :**

* La rafale doit **dépasser** le seuil (strictement), comme dans la formulation de Météo-France.
* Variables utilisées : `FXI` (rafale maximale horaire, en m/s) et `DXI` (direction de cette rafale). Ce sens est déduit des noms et des valeurs. Un document de correspondance Météo-France / INRAE décrit `FXI` comme le vent maximal instantané (en m/s) et `DXI` comme sa direction (« rose de 360 ») : c'est une source indirecte, **à confirmer** dans la documentation officielle des données horaires.
* Conversions : 1 nœud = 0,514444 m/s = 1,852 km/h.
* Les bulletins parlent de 60 km/h alors que 32 nœuds valent 59 km/h : écart minime, à citer parmi les explications possibles des petits écarts au Palier 2.

### 2.3 Ce que montre l'exploration (script `src/explore_mistral.py`)

Jours de mistral par an à Marignane, 2016-2025, selon les trois paramètres :

|Seuil|Secteur|1 h|3 h|6 h|
|-|-|-|-|-|
|25 nœuds (46 km/h)|270-360|111,9|78,5|58,7|
|25 nœuds (46 km/h)|290-020|106,1|75,4|55,6|
|25 nœuds (46 km/h)|290-350|105,2|75,1|55,3|
|**32 nœuds (59 km/h)**|**270-360**|**68,7**|45,8|31,1|
|32 nœuds (59 km/h)|290-020|66,4|44,7|30,5|
|32 nœuds (59 km/h)|290-350|66,4|44,6|30,4|
|40 nœuds (74 km/h)|270-360|33,9|20,5|13,5|
|40 nœuds (74 km/h)|290-020|33,4|20,4|13,5|
|40 nœuds (74 km/h)|290-350|33,4|20,4|13,5|

Ce tableau donne le nombre moyen de jours de mistral par an à Marignane (2016-2025) pour 27 définitions possibles (3 seuils × 3 secteurs × 3 durées).

Le paramètre qui fait le plus varier le résultat est le **seuil de rafale** : à durée et secteur identiques, on passe d'environ 112 jours par an à 25 nœuds à environ 34 jours à 40 nœuds. Mais ce seuil n'est pas libre : la définition de Météo-France fixe le mistral à plus de 32 nœuds. Il reste donc le secteur et la durée. Le **secteur** modifie très peu les valeurs (de 66 à 69 jours par an à 32 nœuds et 1 h), alors que la **durée** les fait fortement varier (environ 69 jours pour 1 h, 46 pour 3 h et 31 pour 6 h). Le paramètre qui reste vraiment à choisir est donc la durée minimale.

Ce tableau montre aussi pourquoi la question « combien de jours de mistral par an ? » n'a pas de réponse unique : elle dépend de la définition.

### 2.4 Alternatives écartées

|Alternative|Effet sur le comptage|Pourquoi écartée|
|-|-|-|
|Seuil de 25 ou 40 nœuds|environ 112 ou 34 jours par an|*À RÉDIGER*|
|Durée de 3 h ou 6 h|environ 46 ou 31 jours par an|*À RÉDIGER (tu t'es alignée sur la façon de compter des bulletins)*|
|Secteur resserré 290°-350°|66,4 jours par an|*À RÉDIGER*|
|Définition « informelle » (vent moyen d'au moins 5 m/s)|*à compléter avec la sortie du script*|Source non officielle ; porte sur le vent moyen et non sur la rafale|
|Définition « dynamique » de l'article de *Climatologie* (2016)|environ 30 jours par an selon son résumé|*À RÉDIGER : elle repose sur la dynamique de l'atmosphère en altitude, alors que tes données sont des mesures de surface ; tu as préféré la définition officielle de Météo-France.*|

### 2.5 Limites de la définition

* Elle repose uniquement sur des **mesures de surface** : elle compte sans doute des jours de vent de nord-ouest qui ne sont pas du vrai mistral (environ 69 jours par an contre environ 30 pour la définition dynamique).
* Une **rafale isolée** (un orage, par exemple) suffit à compter un jour.
* Un « jour » est un jour **UTC**.
* La rafale et sa direction sont celles de **l'heure la plus forte** du jour, pas d'une moyenne.

---

## 3. Choix des stations

### 3.1 Station de référence

**Marseille-Marignane** (`13054001`), altitude 6 m, ouverte en 1920. C'est la station imposée par le sujet, celle où l'on mesure le mistral et où l'on étiquette les jours.

### 3.2 Pourquoi des stations en amont ?

**Le trajet du mistral.** D'après les documents du projet, le mistral naît d'un anticyclone qui s'étend vers l'Espagne et le sud-ouest de la France, et d'une dépression qui se creuse vers le golfe de Gênes. L'air s'engouffre alors dans le couloir de la vallée du Rhône et accélère vers la mer.

**Le vent en amont.** Le mistral descend la vallée du nord vers la mer : une station située plus au nord voit donc le vent **avant** Marignane. Ce qu'elle mesure permet déjà d'estimer la probabilité qu'il y ait du mistral à Marignane plus tard.

**L'écart de pression.** L'air va des hautes pressions vers les basses pressions : plus l'écart de pression entre deux stations est grand (pour une même distance), plus la « poussée » qui alimente le vent est forte. On l'obtient par une simple soustraction entre les pressions des deux stations, en pression ramenée au niveau de la mer pour comparer des stations d'altitudes différentes. Une paire de stations ne renseigne toutefois que sur la zone comprise entre elles : pour suivre ce qui se passe plus en amont, il faut une troisième station plus éloignée.

**Les stations voisines.** Les stations voisines de Marignane n'apportent presque rien : elles voient le vent en même temps qu'elle. C'est comme une course : si tout le monde voit la ligne d'arrivée en même temps, on ne peut pas savoir ce qui s'est passé pendant la course.

**Le compromis.** Plus une station est loin, plus l'avance est grande, mais plus le lien avec Marignane s'affaiblit. Il faut donc des stations assez écartées, mais pas trop. L'idée retenue est de les échelonner de proche en proche le long de la vallée, comme un « saute-mouton », plutôt que d'utiliser une station très lointaine (Brest, par exemple) pour prédire le temps à Marseille. On peut s'attendre à ce que la prédiction soit plus fiable ainsi, mais c'est une hypothèse que les phases suivantes permettront de vérifier.

### 3.3 Méthode de choix

**Étape 1 : présélection géographique** (script `src/find_stations.py`). Critères appliqués à la liste officielle de 2 148 stations :

|Critère|Valeur|Rôle|
|-|-|-|
|Départements|13, 84, 26, 07, 30|Région du couloir rhodanien|
|Longitude|de 4,5° à 5,3°|Dans l'axe de la vallée, hors reliefs latéraux|
|Altitude|inférieure à 250 m|Fond de vallée|
|Ouverture|avant 2016|Historique d'au moins 10 ans|
|Position|au nord de Marignane|En amont|
|Distance à Marignane|d'au moins 30 km (formule de haversine)|Exclut les stations voisines|

Résultat : **31 stations candidates**. Ces seuils sont des choix de départ, que tu justifies dans ton rapport.

On utilise la formule de haversine parce que la Terre n'est pas plate : calculer une distance en traitant la latitude et la longitude comme des coordonnées sur un plan donnerait un résultat faux, d'autant que les degrés de longitude raccourcissent quand on s'éloigne de l'équateur. En réalité, la Terre est presque une sphère (légèrement aplatie) ; la formule la traite comme une sphère parfaite de rayon R = 6 371 km, ce qui donne une erreur d'environ 0,5 %, acceptable pour une présélection.

Le principe est le suivant : on relie Marignane (A) et Avignon (B) au centre de la Terre. Les deux rayons forment un angle θ (thêta), et la distance à vol d'oiseau est la longueur de l'arc de cercle entre A et B, soit R × θ. La formule calcule cet angle à partir des latitudes φ et des longitudes λ des deux points :

```
a = sin²(Δφ/2) + cos(φ1) × cos(φ2) × sin²(Δλ/2)
d = 2 × R × arcsin(√a)
```

Δφ et Δλ sont les écarts de latitude et de longitude. Le terme cos(φ1) × cos(φ2) tient compte du raccourcissement des degrés de longitude quand on monte en latitude.

**Étape 2 : classement sur les données** (script `src/rank_stations.py`). Pour chaque candidate, on mesure la complétude de `FF` (vent moyen), `DD` (direction), `FXI` (rafale) et `PMER` (pression ramenée au niveau de la mer) sur **2016-2025, soit 87 672 heures attendues**. Une station est éligible si les quatre variables atteignent **95 %**.

Le seuil de 95 % est conventionnel (il tolère environ 6 mois de trous cumulés). Le résultat n'en dépend pas : les stations sont soit à plus de 99 %, soit à 0 % pour la pression, donc la même liste de 5 sort pour n'importe quel seuil entre 1 % et 99,6 %.

### 3.4 Résultat du classement

Stations éligibles :

|Station|Identifiant|Distance à Marignane|FF|DD|FXI|PMER|
|-|-|-|-|-|-|-|
|Orange|84087001|84 km|100,0 %|99,9 %|100,0 %|100,0 %|
|Valence-Chabeuil|26064001|165 km|99,9 %|99,9 %|99,9 %|99,9 %|
|Carpentras|84031001|73 km|99,9 %|99,7 %|99,9 %|99,9 %|
|Avignon|84007005|58 km|99,7 %|99,6 %|99,7 %|99,9 %|
|Montélimar|26198001|133 km|100,0 %|99,9 %|100,0 %|99,7 %|

La station de référence (Marignane) est à 100 % sur les quatre variables.

Stations écartées (26 sur 31) :

* **7 stations** mesurent le vent (plus de 99 %) mais **aucune pression** : Visan, Albon, Pujaut, Eyragues, Arles, Tarascon, Cabrières-d'Avignon.
* **Étoile** : environ 49 % de vent et pas de pression.
* **18 stations** n'ont aucune des quatre variables renseignées.

Le seuil de 95 % de complétude sur 10 ans s'est révélé sans effet sur le résultat. Je l'avais choisi pour tolérer au maximum environ 6 mois d'absence cumulée et garder des données fiables, mais l'écart entre les stations est bien plus net : quand une station est équipée d'un capteur de pression, elle est renseignée plus de 99 % du temps. La vraie différence est donc la présence de ce capteur : 7 stations mesurent le vent mais n'ont aucune pression, une autre (Étoile) n'a du vent que la moitié du temps et pas de pression, et 18 stations n'ont aucune des quatre variables.

### 3.5 Décision

**Stations retenues : Marignane (référence) et les 5 stations éligibles.**

|Station|Identifiant|Latitude|Longitude|Altitude|Ouverture|Distance|
|-|-|-|-|-|-|-|
|Marignane|13054001|43,437|5,2115|6 m|1920-09-01|0 km|
|Avignon|84007005|43,911|4,903|34 m|1993-10-31|58 km|
|Carpentras|84031001|44,084|5,058|98 m|1963-08-26|73 km|
|Orange|84087001|44,145|4,861|57 m|1948-01-01|84 km|
|Montélimar|26198001|44,581|4,733|73 m|1920-06-23|133 km|
|Valence-Chabeuil|26064001|44,915|4,972|163 m|1973-01-01|165 km|

Le sujet demande au minimum 3 stations en amont, en plus de Marignane. À la fin de mes filtres, il en reste 5. J'aurais pu n'en choisir que 3 en fonction de leur emplacement, mais je préfère traiter un peu plus de données plutôt que de faire un tri selon ma propre intuition. Un tri supplémentaire pourra être fait plus tard, à l'étape de modélisation, si nécessaire.

### 3.6 Limites

* Les distances sont **à vol d'oiseau**, pas le long du couloir.
* Avignon, Carpentras et Orange sont à moins de 30 km les unes des autres : leurs mesures se ressembleront.
* La complétude est calculée **sur 10 ans d'un bloc** : je n'ai pas vérifié si les trous sont concentrés sur une saison (par exemple l'hiver, saison où le mistral est fréquent).
* Les **codes qualité** (`QFF`, `QPMER`...) ne sont pas encore utilisés : une valeur présente peut être marquée comme douteuse. À traiter au nettoyage (Palier 2).

---

## 4. Spécifications techniques de la collecte

### 4.1 Sources

|Type de source|Source|Format|Fréquence|Rôle|État|
|-|-|-|-|-|-|
|API REST|API Données d'observation v1 (portail Météo-France)|JSON, CSV ou GeoJSON|6 min / horaire|Observations récentes|Premier appel réalisé|
|Fichiers|Données climatologiques de base horaires (data.gouv.fr)|CSV compressés (`.csv.gz`), par département et par période|Horaire|Historique sur 10 ans|Téléchargement et filtrage réalisés|
|Web|Bulletins climatologiques mensuels régionaux (Météo-France)|PDF|Mensuelle|Vérifier tes comptages de jours de mistral|À faire (Palier 2)|
|Base de données|Table de référence des stations|SQL|Statique|Stations utilisées par le script|À faire (Palier 2)|
|Big data|Données au pas de 6 minutes|Parquet, interrogé avec Spark SQL (PySpark)|6 min|Grand volume|À faire (Palier 2)|

Les fichiers horaires ont subi un contrôle climatologique, d'après la page du jeu de données.

### 4.2 Contraintes d'accès

|Source|Compte|Authentification|Quota et limites|
|-|-|-|-|
|API Météo-France|Compte gratuit sur portail-api.meteofrance.fr|**Clé d'API**, envoyée dans l'en-tête `apikey` (l'en-tête `Authorization: Bearer` est refusé avec un 401 : test comparatif dans `src/diag_key.py`)|50 requêtes par minute ; clé valable **jusqu'au 9 décembre 2027** ; l'API ne conserve que **24 h** de données|
|data.gouv.fr|Aucun|Aucune (API publique)|Pause d'une seconde entre deux téléchargements, par politesse|

**Licences et conditions d'utilisation**

| Source | Licence | Obligation |
|---|---|---|
| Données climatologiques de base horaires (data.gouv.fr) | Licence Ouverte 2.0 (Etalab), lue sur la page du jeu de données | Citer Météo-France comme source |
| API Données d'observation (portail Météo-France) | **À CONFIRMER** sur la page de l'API du portail | **À CONFIRMER** |

D'autres jeux du portail Météo-France indiquent un accès sans redevance sous Licence Ouverte d'Etalab, avec « Météo-France » comme source à mentionner. Ce n'est pas une preuve pour l'API d'observation : la ligne ci-dessus reste à confirmer.

### 4.3 Volumes

* 15 fichiers téléchargés (5 départements × 3 périodes), environ **704 Mo** compressés.
* **21 414 368** lignes lues, dont **891 322** pour les 6 stations retenues. Après le filtre sur 2016-2025, il reste **526 002** lignes (aucun doublon), soit environ 87 600 heures par station.
* Le fichier 2025-2026 est **mis à jour tous les jours** : note la **date de téléchargement** dans le README.

### 4.4 Langages et outils

Python 3.13 (pandas, numpy, requests, python-dotenv), Git et GitHub. Prévus au Palier 2 et 3 : PySpark, PostgreSQL, FastAPI, pdfplumber.

> **Brouillon à reformuler avec tes mots :**
> - **pandas** : après filtrage, il reste 526 002 lignes (6 stations sur 10 ans), ce qui tient largement en mémoire. Spark est réservé aux données au pas de 6 minutes, trop volumineuses pour pandas (consigne du sujet).
> - **Lecture par morceaux** : les fichiers pèsent 704 Mo compressés et contiennent 21 millions de lignes. On ne garde que les lignes utiles au fur et à mesure, pour ne pas saturer la mémoire.
> - **PostgreSQL** : le sujet le demande pour la base et exige d'en justifier le choix, ce que je ferai au Palier 3.

### 4.5 Secrets et gestion des erreurs

* Aucune clé dans le dépôt : `.env` ignoré par Git (vérifié avec `git check-ignore -v .env`), `.env.example` publié avec des valeurs bidon.
* Les scripts de téléchargement et de filtrage écrivent un log (`logs/`) et s'arrêtent avec une erreur explicite en cas d'échec : source injoignable, fichier absent, lecture impossible.
* Les téléchargements passent par un fichier temporaire `.part`, renommé à la fin, pour ne jamais prendre un fichier tronqué pour un fichier complet.

---

## 5. Scripts et traçabilité

|Script|Rôle|Commit|
|-|-|-|
|`src/check_env.py`|Vérifie que la clé est chargée, sans l'afficher|*à compléter*|
|`src/test_api.py`, `src/list_stations.py`|Premier appel à l'API ; liste des stations|`9747aca`|
|`src/diag_key.py`|Compare les deux en-têtes d'authentification|`9747aca`|
|`docs/meteofrance_observation_swagger.json`|Documentation de l'API|`0f05520`|
|`src/download_hourly.py`|Télécharge les 15 fichiers d'historique|`deec01c`|
|`src/find_stations.py`|Présélection géographique des stations|`8473c06`|
|`src/rank_stations.py`|Classement sur les mesures réelles|`eb74378`|
|`src/filter_hourly.py`|Filtre l'historique sur les 6 stations et 2016-2025|`30a91c5`|
|`src/explore_mistral.py`|Compte les jours de mistral selon la définition|*à compléter*|

Ordre d'exécution : `download_hourly.py` → `find_stations.py` → `rank_stations.py` → `filter_hourly.py` → `explore_mistral.py`. (`list_stations.py` doit avoir tourné avant `find_stations.py`.)

---

## 6. Points à vérifier

* Sens exact de `FXI`, `DXI`, `FF`, `DD`, `PMER` (confirmation dans la documentation officielle des données horaires), des codes qualité (`Q...`) et de la colonne `Pack`.
* Licence et conditions d'utilisation de l'API Données d'observation (celle des fichiers horaires est vérifiée : Licence Ouverte 2.0).
* Façon de compter les jours de mistral dans les bulletins complets (durée, direction).
* Répartition des trous de données dans le temps.

## 7. Suite (Palier 2)

Les trois sources restantes (web, base de données, big data), les requêtes SQL et Spark SQL (`queries.md`), le script d'agrégation avec conversions d'unités et comptage des lignes écartées par règle, l'étiquette « jour de mistral » à Marignane et la comparaison avec les bulletins.

