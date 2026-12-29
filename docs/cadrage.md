# Cadrage de la collecte – Coup de Mistral, phase 1

**Auteur :** Pierre Cazes-Carrere · **Date :** 29 décembre 2026 · **Dépôt :** https://github.com/pierre-cazes-carrere/coup-de-mistral

---

## 1. Contexte et objectif

Le projet Coup de Mistral vise à prévoir, dès la veille, si le mistral soufflera à Marseille le lendemain et avec quelle force, puis à alerter les usagers de la mer et des massifs.

Cette première phase ne contient pas de modèle. Elle construit la base du projet : collecter l'historique et les mesures récentes du vent depuis plusieurs sources publiques, les nettoyer, les stocker dans une base conforme au RGPD et les mettre à disposition par une API sécurisée.

On commence par les données parce qu'un modèle ne vaut jamais mieux que celles qui l'ont entraîné. Il faut aussi décider ce qu'on appelle un « jour de mistral » avant de chercher à le prévoir : selon la définition, le nombre de jours par an varie fortement (section 2.3).

---

## 2. Définition opérationnelle du mistral

### 2.1 Définition retenue

> Un jour (en UTC) est un **jour de mistral à Marignane** si, pendant au moins **1 heure** de ce jour, la **rafale maximale horaire dépasse 32 nœuds** (16,5 m/s, soit 59 km/h) avec une **direction comprise entre 270° et 360°**.

Sur 2016-2025, cette définition donne environ **69 jours par an** (environ 19 % des jours).

### 2.2 Les trois paramètres

|Paramètre|Valeur retenue|Source|Justification|
|-|-|-|-|
|Seuil de rafale|> 32 nœuds (16,5 m/s ≈ 59 km/h)|Définition de Météo-France|C'est la définition officielle, et presque le seuil des bulletins mensuels (60 km/h). Mes comptages restent donc comparables à une référence publiée.|
|Secteur de direction|de 270° à 360°|« Vent de nord-ouest » (Météo-France)|Quart de cercle centré sur 315°, le nord-ouest. La marge est large, mais ce choix pèse peu : resserrer à 290°-350° ne retire que 2 à 3 jours par an sur 69.|
|Durée minimale|1 heure|Bulletins mensuels de Météo-France|Les bulletins comptent les jours où le mistral dépasse 60 km/h en rafales, sans condition de durée. Une heure est la plus petite durée visible dans des données horaires, et c'est celle qui s'en approche le mieux (section 2.4). Limite assumée : une seule rafale suffit.|

**Précisions :**

* La rafale doit **dépasser** le seuil (strictement), comme dans la formulation de Météo-France.
* Variables utilisées : `FXI`, force maximale du vent instantané dans l'heure, mesurée à 10 m (en m/s), et `DXI`, direction de `FXI` (en degrés, « rose de 360 »). Ces définitions viennent du descriptif officiel des données horaires de Météo-France.
* Conversions : 1 nœud = 0,514444 m/s = 1,852 km/h.
* Les bulletins utilisent 60 km/h alors que 32 nœuds valent 59 km/h : cet écart minime peut expliquer une partie des petites différences de comptage.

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

### 2.4 Vérification avec les bulletins et alternatives écartées

J'ai comparé trois durées minimales aux nombres de jours de mistral à Marignane publiés dans dix bulletins mensuels :

|Mois|Bulletin|1 h|3 h|6 h|
|-|-|-|-|-|
|Janvier 2016|4|4|2|2|
|Juillet 2016|7|6|4|2|
|Février 2017|6|8|4|2|
|Novembre 2017|11|11|9|6|
|Septembre 2018|5|4|2|2|
|Septembre 2021|3|3|0|0|
|Octobre 2021|5|6|3|2|
|Décembre 2021|8|7|3|3|
|Mars 2022|2|2|0|0|
|Avril 2022|4|4|3|3|
|**Total**|**55**|**55**|**30**|**22**|

Avec 1 h, le total est identique et l'écart ne dépasse jamais 2 jours sur un mois. Avec 3 h ou 6 h, on manque environ la moitié des jours. Ce sont dix mois seulement, choisis parce que leur bulletin donne un nombre de jours de mistral au-dessus de 60 km/h à Marignane. J'ai laissé de côté ceux qui comptent autrement, comme juillet 2022, qui compte les jours de « vent fort » sans préciser la direction (6 jours, contre 4 avec ma définition). La comparaison complète sera scriptée au Palier 2.

**Alternatives écartées :**

|Alternative|Effet sur le comptage|Pourquoi écartée|
|-|-|-|
|Seuil de 25 ou 40 nœuds|environ 112 ou 34 jours par an|S'éloigne de la définition officielle : 25 nœuds compte des jours de vent modéré, 40 nœuds ne garde que les épisodes forts|
|Durée de 3 h ou 6 h|environ 46 ou 31 jours par an|Ne correspond pas aux bulletins : environ la moitié des jours manquent sur les dix mois comparés|
|Secteur resserré 290°-350°|66,4 jours par an|Change peu le résultat ; je garde le quart nord-ouest complet, plus simple à expliquer|
|Définition « informelle » (vent moyen d'au moins 5 m/s)|101,0 jours par an (secteur 270°-360°, 6 h de suite)|Source non officielle ; porte sur le vent moyen et non sur la rafale|
|Définition « dynamique » de l'article de *Climatologie* (2016)|environ 30 jours par an selon son résumé, contre 80 avec la définition antérieure|Elle s'appuie sur la dynamique de l'atmosphère pour séparer le mistral des autres vents de nord-ouest. Mes données sont des mesures de surface, qui ne permettent pas de l'appliquer|

### 2.5 Limites de la définition

* Elle repose uniquement sur des **mesures de surface** : elle compte sans doute des jours de vent de nord-ouest qui ne sont pas du vrai mistral (environ 69 jours par an contre environ 30 pour la définition dynamique).
* Une **rafale isolée** (un orage, par exemple) suffit à compter un jour.
* Un « jour » est un jour **UTC**. De plus, la ligne de l'heure H couvre l'heure qui **précède** H : la colonne `HXI` montre que la rafale de la ligne 00 h a presque toujours eu lieu entre 23 h et minuit, la veille. Rattacher cette ligne au jour précédent change très peu la moyenne (68,6 jours par an au lieu de 68,7), mais ce sera corrigé au Palier 2.
* Le test porte sur **chaque heure séparément** : un jour est compté dès qu'une heure remplit les deux conditions, avec la rafale maximale de cette heure et sa direction. Une rafale plus forte venue d'un autre secteur dans la même heure masque donc le mistral.

---

## 3. Choix des stations

### 3.1 Station de référence

**Marseille-Marignane** (`13054001`), altitude 6 m, ouverte en 1920. C'est la station imposée par le sujet, celle où l'on mesure le mistral et où l'on étiquette les jours.

### 3.2 Pourquoi des stations en amont ?

**Le trajet du mistral.** D'après les documents du projet, le mistral naît d'un anticyclone qui s'étend vers l'Espagne et le sud-ouest de la France, et d'une dépression qui se creuse vers le golfe de Gênes. L'air s'engouffre alors dans le couloir de la vallée du Rhône et accélère vers la mer.

**Le vent en amont.** Le mistral descend la vallée du nord vers la mer : une station située plus au nord peut donc voir le vent s'établir **avant** Marignane. Cette avance est toutefois courte. À 60 km/h, l'air parcourt les 165 km qui séparent Valence de Marignane en un peu moins de 3 heures. Le vent en amont aide donc surtout à anticiper de quelques heures ; à lui seul, il ne suffit pas pour prévoir la veille.

**L'écart de pression.** L'air va des hautes pressions vers les basses pressions : plus l'écart de pression entre deux stations est grand (pour une même distance), plus la « poussée » qui alimente le vent est forte. On l'obtient par une simple soustraction entre les pressions des deux stations, en pression ramenée au niveau de la mer pour comparer des stations d'altitudes différentes. Une paire de stations ne renseigne toutefois que sur la zone comprise entre elles : pour suivre ce qui se passe plus en amont, il faut une troisième station plus éloignée. L'évolution de ces écarts dans les heures qui précèdent est un indice utile, car la pression commande le vent au lieu de le constater. Pour une prévision la veille, il faudra sans doute compléter avec des écarts à plus grande échelle, entre l'anticyclone à l'ouest et la dépression du golfe de Gênes (section 3.6).

**Les stations voisines.** Les stations voisines de Marignane apportent peu pour anticiper : elles voient le vent en même temps qu'elle. C'est comme une course : si tout le monde voit la ligne d'arrivée en même temps, on ne peut pas savoir ce qui s'est passé pendant la course.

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

Résultat : **31 stations candidates**. Ces seuils sont des choix de départ : ils servent à réduire la liste avant de mesurer la qualité des données, qui décide à l'étape 2.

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
* Les trous ne sont pas répartis au hasard. Pour la rafale, Avignon en a 249 heures, dont 222 entre janvier et mars ; Carpentras en a 122, dont 102 en juillet. Pour la pression, Montélimar en a 200, dont 189 en avril. Cela reste faible sur 87 672 heures, mais il faudra en tenir compte.
* Les **codes qualité** ne sont pas encore utilisés. Selon le descriptif officiel : 0 = protégée, 1 = validée, 9 = filtrée, 2 = douteuse. Sur mes stations et ma période, aucune valeur de `FF`, `DD`, `FXI`, `DXI` ou `PMER` n'est marquée 2. La règle sera quand même écrite au Palier 2, pour les données futures.
* Toutes les stations sont dans l'**axe nord-sud** de la vallée. Pour prévoir la veille, je pourrai ajouter en phase 3 une station plus au nord (Lyon) et un axe ouest-est (Perpignan et Nice).

---

## 4. Spécifications techniques de la collecte

### 4.1 Sources

|Type de source|Source|Format|Fréquence|Rôle|État|
|-|-|-|-|-|-|
|API REST|API Données d'observation v1 (portail Météo-France)|JSON, CSV ou GeoJSON|6 min / horaire|Observations récentes|Premier appel réalisé|
|Fichiers|Données climatologiques de base horaires (data.gouv.fr)|CSV compressés (`.csv.gz`), par département et par période|Horaire|Historique sur 10 ans|Téléchargement et filtrage réalisés|
|Web|Bulletins climatologiques mensuels régionaux (Météo-France)|PDF|Mensuelle|Vérifier mes comptages de jours de mistral|Accès testé, extraction à faire (Palier 2)|
|Base de données|Table de référence des stations|SQL|Statique|Stations utilisées par le script|À faire (Palier 2)|
|Big data|Données climatologiques de base au pas de 6 minutes (data.gouv.fr)|CSV compressés, convertis en Parquet et interrogés avec Spark SQL (PySpark)|6 min|Grand volume ; repérer les rafales accompagnées de pluie|À faire (Palier 2)|

Les fichiers horaires ont subi un contrôle climatologique, d'après la page du jeu de données.

**Deux points découverts en vérifiant les sources :**

* **Le pas de 6 minutes ne contient que les précipitations**, pas le vent. Je l'utiliserai pour repérer les jours où la rafale coïncide avec de la pluie, donc peut-être avec un orage plutôt qu'avec du mistral. Cela répond à la limite de la rafale isolée (section 2.5).
* **Les bulletins changent de code et de contenu.** Dans l'adresse `BCMR_<code>_<AAAAMM>.pdf`, les bulletins PACA consultés portent le code 21 avant 2020 et le code 13 depuis janvier 2020 (le code 13 désignait la Lorraine auparavant). Le nombre de jours de mistral à Marignane n'y figure pas tous les mois : un mois sans chiffre sera noté « non publié », jamais estimé.

### 4.2 Contraintes d'accès

|Source|Compte|Authentification|Quota et limites|
|-|-|-|-|
|API Météo-France|Compte gratuit sur portail-api.meteofrance.fr|**Clé d'API**, envoyée dans l'en-tête `apikey` (l'en-tête `Authorization: Bearer` est refusé avec un 401 : test comparatif dans `src/diag_key.py`)|50 requêtes par minute ; clé valable **jusqu'au 9 décembre 2027** ; l'API ne conserve que **24 h** de données|
|Bulletins (donneespubliques.meteofrance.fr)|Aucun|Aucune (accès libre)|Un PDF par mois ; pause entre deux téléchargements, par politesse|
|data.gouv.fr|Aucun|Aucune (API publique)|Pause d'une seconde entre deux téléchargements, par politesse|

**Licences et conditions d'utilisation**

| Source | Licence | Obligation |
|---|---|---|
| Données climatologiques de base horaires (data.gouv.fr) | Licence Ouverte 2.0 (Etalab), lue sur la page du jeu de données | Citer Météo-France comme source |
| API Données d'observation (portail Météo-France) | **Non confirmée** : je n'ai pas trouvé la licence propre à cette API | Par prudence, citer Météo-France comme source |

D'autres jeux du portail Météo-France indiquent un accès sans redevance sous Licence Ouverte d'Etalab, avec « Météo-France » comme source à mentionner. Ce n'est pas une preuve pour l'API d'observation : ce point reste à lire sur le portail, une fois connecté (section 6).

### 4.3 Volumes

* 15 fichiers téléchargés (5 départements × 3 périodes), environ **704 Mo** compressés.
* **21 414 368** lignes lues, dont **891 322** pour les 6 stations retenues. Après le filtre sur 2016-2025, il reste **526 002** lignes (aucun doublon), soit environ 87 600 heures par station.
* Le fichier 2025-2026 est **mis à jour tous les jours** : sa date de téléchargement est enregistrée dans `logs/download_hourly.log` et sera reportée dans le README.

### 4.4 Langages et outils

Python 3.13 (pandas, numpy, requests, python-dotenv), Git et GitHub. Prévus au Palier 2 et 3 : PySpark, PostgreSQL, FastAPI, pdfplumber.

* **pandas** : après filtrage, il reste 526 002 lignes (6 stations sur 10 ans), ce qui tient largement en mémoire.
* **Lecture par morceaux** : les fichiers bruts contiennent 21 millions de lignes. Le script les lit par blocs de 500 000 et ne garde que les stations utiles, pour ne pas saturer la mémoire.
* **PySpark** : réservé aux données au pas de 6 minutes, bien plus volumineuses, comme le demande le sujet.
* **PostgreSQL** : imposé par le sujet. Mes données sont structurées et liées entre elles (une station, ses observations, ses journées étiquetées), ce qui correspond à une base relationnelle. Le choix sera détaillé au Palier 3.
* **FastAPI** : imposé par le sujet ; il génère la documentation OpenAPI demandée à partir du code.
* **pdfplumber** : extrait le texte des bulletins PDF.

### 4.5 Secrets et gestion des erreurs

* Aucune clé dans le dépôt : `.env` ignoré par Git (vérifié avec `git check-ignore -v .env`), `.env.example` publié avec des valeurs bidon.
* Les scripts de téléchargement et de filtrage écrivent un log (`logs/`) et s'arrêtent avec une erreur explicite en cas d'échec : source injoignable, fichier absent, lecture impossible.
* Les téléchargements passent par un fichier temporaire `.part`, renommé à la fin, pour ne jamais prendre un fichier tronqué pour un fichier complet.

---

## 5. Scripts et traçabilité

|Script|Rôle|Commit|
|-|-|-|
|`src/check_env.py`|Vérifie que la clé est chargée, sans l'afficher|`2cbc50b`|
|`src/test_api.py`, `src/list_stations.py`|Premier appel à l'API ; liste des stations|`9747aca`|
|`src/diag_key.py`|Compare les deux en-têtes d'authentification|`9747aca`|
|`docs/meteofrance_observation_swagger.json`|Documentation de l'API|`0f05520`|
|`src/download_hourly.py`|Télécharge les 15 fichiers d'historique|`deec01c`|
|`src/find_stations.py`|Présélection géographique des stations|`8473c06`|
|`src/rank_stations.py`|Classement sur les mesures réelles|`eb74378`|
|`src/filter_hourly.py`|Filtre l'historique sur les 6 stations et 2016-2025|`30a91c5`|
|`src/explore_mistral.py`|Compte les jours de mistral selon la définition|`fdc240f`|

Ordre d'exécution : `download_hourly.py` → `find_stations.py` → `rank_stations.py` → `filter_hourly.py` → `explore_mistral.py`. (`list_stations.py` doit avoir tourné avant `find_stations.py`.)

La comparaison avec les bulletins (2.4), la convention horaire (2.5), la répartition des trous et les codes qualité (3.6) viennent de vérifications ponctuelles, qui ne sont pas encore dans un script du dépôt. Elles seront intégrées aux scripts du Palier 2.

---

## 6. Points à vérifier

* Licence et conditions d'utilisation de l'API Données d'observation, à lire sur le portail (celle des fichiers horaires est vérifiée : Licence Ouverte 2.0).
* Comparaison avec tous les bulletins qui donnent un chiffre pour Marignane, et explication mois par mois des écarts.
* Nom des fichiers de la période en cours : `2025-2026` est écrit en dur dans `download_hourly.py` et pourrait changer avec la nouvelle année.

## 7. Suite (Palier 2)

Les trois sources restantes (web, base de données, big data), les requêtes SQL et Spark SQL (`queries.md`), le script d'agrégation avec conversions d'unités et comptage des lignes écartées par règle, l'étiquette « jour de mistral » à Marignane et la comparaison avec les bulletins.

