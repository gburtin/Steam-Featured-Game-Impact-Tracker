# Planning réaliste — 2 semaines

Immédiat: 
- définir l’architecture exacte du repo,
- définir les endpoints/API exacts,
- définir le schéma SQL détaillé,
- définir le workflow ETL précis.

# Objectif :

finir un vrai projet data engineering propre, documenté et montrable sur GitHub.

Avec ton niveau et ~4h/jour, il faut :

- prioriser le pipeline,
- apprendre progressivement,
- éviter la sur-ingénierie,
- sécuriser un MVP rapidement.

Le principe du planning :

- chaque étape produit quelque chose qui fonctionne,
- tu apprends une notion à la fois,
- le projet reste montrable même si tu t’arrêtes avant la fin.

# Vue globale des 2 semaines
Phase	Objectif
J1-J2	Comprendre les APIs + scraping
J3-J4	PostgreSQL + modèle SQL
J5-J6	Premier pipeline complet
J7	Refactor + architecture propre
J8-J9	Dockerisation
J10-J11	Historisation + analytics SQL
J12	Dashboard Streamlit
J13	README + clean code
J14	Buffer / finition

# Semaine 1 → “faire fonctionner le pipeline”

Le but : avoir un pipeline minimal fonctionnel AVANT Docker et dashboard.

## JOUR 1 — Exploration APIs & scraping
### Objectif

Comprendre :

- comment récupérer les données,
- quelles données sont disponibles,
- comment identifier les jeux.

### À apprendre
APIs
- requêtes GET,
- JSON,
- headers,
- status codes.
Scraping
- BeautifulSoup,
- HTML parsing,
- CSS selectors.

### Tâches
#### A. Tester Steam homepage scraping

Page :
Steam Store Homepage

Objectif :
extraire :

- nom jeu,
- lien,
- app_id,
- discount.

#### B. Tester Steam API

Récupérer :

- current players.

#### C. Créer un notebook ou script exploratoire

Exemple :
```
exploration/
  test_scraping.py
  test_api.py
```

### Fin J1 = succès si tu peux afficher :
```
Game: Hades
AppID: 1145360
Current Players: 12453
Discount: 50%
```


## JOUR 2 — Design SQL + PostgreSQL
### Objectif

Comprendre :

- modélisation SQL,
- tables,
- relations,
- historisation.

### À apprendre
SQL
- PRIMARY KEY
- FOREIGN KEY
- indexes
- TIMESTAMP
- INSERT

### Tâches
#### A. Installer PostgreSQL

Local d’abord.
PAS Docker tout de suite.

#### B. Créer les tables
- games
- featured_events
- player_activity
- game_metrics

#### C. Tester insertions Python → PostgreSQL

Avec :

psycopg2
ou
SQLAlchemy.

Je recommande :

SQLAlchemy Core

Très bon apprentissage.

### Fin J2 = succès si

Tu peux :

- scraper un jeu,
- l’insérer en DB,
- faire un SELECT.

## JOUR 3 — Premier pipeline FEATURED GAMES
### Objectif

Construire un premier vrai ETL.

### À apprendre
- ETL
- Extract
- Transform
- Load

### Tâches

Créer :
```
src/
  extract/
  transform/
  load/
Pipeline
Extract
```
Scrape Steam homepage.

Transform

Nettoyer :

- app_id,
- prix,
- discount.
- Load

Insert SQL.

### Fin J3 = succès si

Commande :
```
python main.py
```
remplit correctement PostgreSQL.

## JOUR 4 — Pipeline PLAYER ACTIVITY
### Objectif

Historiser l’activité joueurs.

### À apprendre
Time-series data

Pourquoi :

INSERT snapshots,
jamais UPDATE.

### Tâches

Pour chaque jeu featured :

appeler Steam API,
récupérer current_players,
INSERT avec timestamp.
### Fin J4 = succès si

Table :

player_activity

contient plusieurs snapshots.

## JOUR 5 — Pipeline METADATA
### Objectif

Enrichir les jeux.

### À apprendre
Data normalization

Séparer :

- jeux,
- événements,
- métriques.

### Tâches

Récupérer :

- genres,
- release date,
- reviews,
- owners estimate.

via :

Steam Store API,
SteamSpy.

### Fin J5 = succès si

Tu peux faire :
```
SELECT *
FROM games
JOIN game_metrics
```

## JOUR 6 — SQL analytics
### Objectif

Commencer la vraie analyse.

### À apprendre
SQL analytique
GROUP BY
AVG
JOIN
CTE

### Tâches

Créer requêtes :

#### A.

Variation moyenne joueurs :

avant feature,
après feature.
#### B.

Top boosts d’activité.

#### C.

Impact selon discount.

### Fin J6 = succès si

Tu obtiens :

- vrais insights,
- vrais résultats.

## JOUR 7 — Refactor propre
### Objectif

Transformer scripts bricolés → mini projet pro.

### À apprendre
Architecture Python
config,
utils,
logging.

### Tâches

Structure finale :
```
src/
  extract/
  transform/
  load/
  database/
  utils/

sql/
data/
notebooks/
Ajouter :
.env
config.py
logs simples.
```

### Fin semaine 1 = MVP VALIDÉ

Tu dois déjà avoir :

scraping,
API,
PostgreSQL,
historisation,
SQL analytics.

Même sans Docker.

Très important psychologiquement.

# Semaine 2 → “rendre le projet professionnel”
## JOUR 8 — Docker Compose
### Objectif

Dockeriser la stack.

### À apprendre
Docker
images
containers
volumes
networking

### Tâches

Dockeriser :

PostgreSQL
app Python

### Fin J8 = succès si
docker compose up

fait fonctionner le pipeline.

## JOUR 9 — Scheduling cron
### Objectif

Automatiser les pipelines.

### À apprendre
Batch processing
cron
automation

### Tâches

Créer :

- cron featured_games
- cron player_activity.

### Fin J9 = succès si

Les données se collectent automatiquement.

## JOUR 10 — Bronze/Silver architecture
### Objectif

Faire du vrai data engineering.

### À apprendre
Data lake concepts
raw
cleaned
transformed

### Tâches

Sauvegarder :

- raw JSON,
- raw HTML snapshots.

### Fin J10 = succès si

Tu as :

data/raw/

## JOUR 11 — Analytics avancées
### Objectif

Produire des insights intéressants.

### Tâches

Calculer :

uplift J+1
uplift J+7
impact selon discount
impact selon popularité initiale.

## JOUR 12 — Dashboard Streamlit
### Objectif

Visualiser les résultats.

### À apprendre
Streamlit

Très simple.

### Tâches

Créer :

- courbes joueurs,
- top featured games,
- évolution activité.

IMPORTANT

Petit dashboard seulement.

## JOUR 13 — README + screenshots
### Objectif

Transformer le projet en portfolio.

### Tâches

README avec :

architecture,
schéma SQL,
stack,
setup,
screenshots,
pipeline explanation.

## JOUR 14 — Buffer / polish
### Objectif

Finir proprement.