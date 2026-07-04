# Steam Featured Games Impact Tracker

# Summary for CV
Steam Promotion Impact Tracker

Conception d'un pipeline ETL permettant de collecter quotidiennement les jeux mis en avant sur Steam, d'historiser les données de fréquentation et de mesurer l'impact des promotions sur l'activité des joueurs. Développement sous Python, PostgreSQL et Docker avec modélisation relationnelle et automatisation des traitements.

---

# Implementation Progress

## Session 1 — May 20, 2026

### ✅ Completed
- **Environment setup**: Python venv configured with `requests`, `beautifulsoup4`, `json`.
- **Scraper prototype**: `src/extract/scraping_homepage.py` functional.
  - Fetches Steam homepage and extracts featured games from `special_offers` section.
  - Parses two card types: spotlight deals and daily deals.
  - Extracts: `app_id`, `name`, `discount_percent`, `original_price`, `discounted_price`, `game_url`, `collected_at`.
- **Data normalization**: Added utility functions `parse_price()`, `parse_discount()`, `get_currency()`.
  - Handles whitespace normalization (including non-breaking spaces `\u00A0`).
  - Converts price strings to floats, discount percentages to integers.
- **Bronze layer**: Raw JSON snapshot saved to `data/raw/homepage/special_offers/<timestamp>/featured_games.json`.
  - Also saves HTML snapshot of parsed section for debugging.
- **Encoding & format**: JSON output uses UTF-8 encoding with `ensure_ascii=False` for readability.

### 🚧 Next Steps
1. Implement **Player Activity API pipeline** (`src/extract/players.py`) using `GetNumberOfCurrentPlayers` with `STEAM_API_KEY`.
2. Design PostgreSQL schema and implement `load/` layer.
3. Combine scraped featured games + API player counts into `featured_events` table.
4. Automate with cron scheduling.

### Notes
- HTML structure from Steam may change; sélecteurs are documented in code for maintenance.
- No logging layer yet; plan to add before cron automation.
- Tests/validation for `app_id` extraction recommended before DB insertion.

---

## Project Overview

Personal data engineering project built to:
- learn practical data engineering concepts,
- understand ETL pipelines,
- improve SQL skills,
- learn Docker and data architecture,
- and create a strong portfolio project for a junior data engineer CV.

The project should remain:
- realistic,
- technically clean,
- achievable in ~2 weeks,
- focused on data engineering rather than data science.

The project will be progressively developed to learn:
- APIs,
- light web scraping,
- SQL modeling,
- batch pipelines,
- Docker,
- data architecture,
- historical data storage.

The project will be published on GitHub.

---

# Business Problem

## Main Question

> What is the impact of being featured in Steam's "Discounts & Events" homepage section on player activity during the following days?

---

# Hypothesis

> Being featured in Steam's "Discounts & Events" section temporarily increases a game's player activity.

---

# Project Goal

Build an automated ETL pipeline that:
1. detects games featured on Steam,
2. collects related game data,
3. tracks player activity over time,
4. stores data in PostgreSQL,
5. analyzes player activity evolution after promotion exposure.

The project should demonstrate:
- external data ingestion,
- batch automation,
- simple data architecture,
- clean SQL storage,
- historical tracking,
- ETL pipelines,
- Dockerization,
- SQL analytics.

---

# Project Scope

## Included

### Featured Games Collection
Retrieve games appearing in:
- Steam homepage
- "Discounts & Events" section

---

### Player Activity Tracking
Track historical:
- current player count

---

### Metadata Collection
Collect additional metadata for analytics:
- price
- discount
- genres
- tags
- release date
- review count
- owners estimate

---

### Historical Storage
Data must be stored as time snapshots.

The project should preserve:
- promotion history,
- player activity history.

---

### Simple Bronze/Silver Architecture
- raw JSON/HTML storage,
- transformed SQL tables.

---

### SQL Analytics
Compute:
- player activity evolution before/after promotion,
- impact based on discount percentage,
- impact based on initial popularity,
- impact based on game genre.

---

### Visualization
Simple Streamlit dashboard or Jupyter notebooks.

---

# Out of Scope

The project should NOT include:
- machine learning,
- Kafka,
- Spark,
- complex cloud infrastructure,
- Kubernetes,
- real-time streaming,
- microservices,
- complex orchestration like Airflow,
- NLP/sentiment analysis,
- massive scraping systems.

---

# Data Sources

## 1. Steam Homepage

### URL
https://store.steampowered.com/

### Usage
Light scraping of:
- "Discounts & Events" section

### Data Collected
- app_id
- game name
- discount percentage
- discounted price
- game URL
- timestamp

### Technical Approach
- requests
- BeautifulSoup

---

## 2. Steam Web API

### URL
https://developer.valvesoftware.com/wiki/Steam_Web_API

### Usage
Retrieve:
- current player count

### Main Endpoint
GetNumberOfCurrentPlayers

### Data Collected
- app_id
- current_players
- timestamp

---

## 3. Steam Store API

### Usage
Retrieve metadata:
- genres
- release date
- price
- discount
- publishers
- review data

---

## 4. SteamSpy API

### URL
https://steamspy.com/api.php

### Usage
Retrieve additional metrics:
- owners estimate
- average playtime
- tags

---

# Target Architecture

```text
Steam Homepage
Steam API
SteamSpy
      ↓
Python Extractors
      ↓
Raw Data Storage (Bronze)
      ↓
Transformation Layer
      ↓
PostgreSQL (Silver)
      ↓
SQL Analytics
      ↓
Streamlit Dashboard
```

---

# Data Architecture

## Bronze Layer
Raw unprocessed data storage.

### Stored Files
- raw JSON API responses
- raw HTML snapshots

### Example Structure

```text
data/
  raw/
    steam_api/
    steamspy/
    homepage/
```

Purpose:
- reproducibility,
- debugging,
- data lineage,
- ETL learning.

---

## Silver Layer
Cleaned and normalized PostgreSQL tables.

---

# Database Design

## Table: games

Main game dimension table.

```sql
games
- app_id (PK)
- name
- release_date
- publisher
- initial_price
- genres
- created_at
```

---

## Table: featured_events

Core business event table.

```sql
featured_events
- id
- app_id
- featured_at
- discount_percent
- discounted_price
- source_section
```

Purpose:
- track every featured appearance,
- preserve promotion history.

---

## Table: player_activity

Time-series activity table.

```sql
player_activity
- id
- app_id
- collected_at
- current_players
```

Purpose:
- historical activity tracking,
- before/after promotion analysis.

---

## Table: game_metrics

Additional metadata and enrichment.

```sql
game_metrics
- app_id
- review_count
- owners_estimate
- avg_playtime
- tags
- updated_at
```

---

# Pipelines

## Pipeline A — Featured Games Collector

### Frequency
Once per day.

### Source
Steam homepage.

### Responsibilities
- scrape featured games,
- extract app IDs,
- extract discounts and prices,
- store raw HTML,
- insert featured events.

### Output
- raw HTML snapshots,
- featured_events table updates.

---

## Pipeline B — Player Activity Tracker

### Frequency
Every 6 hours.

### Source
Steam Web API.

### Responsibilities
- retrieve current player count,
- store historical snapshots.

### Output
- player_activity table.

---

## Pipeline C — Metadata Enrichment

### Frequency
Once per day.

### Sources
Steam Store API + SteamSpy.

### Responsibilities
- enrich games metadata,
- retrieve genres,
- retrieve owners estimate,
- retrieve review count.

### Output
- games table updates,
- game_metrics table updates.

---

# Scheduling

## Orchestration Choice
Simple cron jobs.

Reason:
- simpler learning curve,
- better understanding of Python scripts,
- easier debugging,
- sufficient for MVP.

---

# Technology Stack

## Programming Language
- Python

---

## Database
- PostgreSQL

---

## Data Access
- SQLAlchemy (recommended)

---

## Web Requests
- requests

---

## Scraping
- BeautifulSoup

---

## Data Analysis
- pandas

---

## Visualization
- Streamlit

---

## Containerization
- Docker
- Docker Compose

---

## Scheduling
- cron

---

# Repository Structure

```text
project/
│
├── src/
│   ├── extract/
│   ├── transform/
│   ├── load/
│   ├── database/
│   ├── utils/
│   └── config/
│
├── data/
│   └── raw/
│
├── sql/
│
├── notebooks/
│
├── dashboard/
│
├── docker/
│
├── logs/
│
├── requirements.txt
│
├── docker-compose.yml
│
└── README.md
```

---

# Main Learning Objectives

## APIs
Learn:
- HTTP requests,
- JSON parsing,
- error handling,
- retries,
- API integration.

---

## SQL
Learn:
- joins,
- aggregations,
- indexes,
- constraints,
- time-series analysis,
- CTEs,
- window functions.

---

## Data Engineering Concepts
Learn:
- ETL pipelines,
- historical storage,
- batch processing,
- bronze/silver architecture,
- normalization,
- data modeling.

---

## Docker
Learn:
- containers,
- services,
- networking,
- persistent volumes.

---

# Expected Final Deliverables

## Mandatory
- functional ETL pipelines,
- PostgreSQL database,
- historical player tracking,
- Dockerized environment,
- SQL analytics queries,
- clean GitHub repository,
- detailed README.

---

## Optional Bonus
- Streamlit dashboard,
- advanced logging,
- monitoring,
- CI/CD,
- dbt integration,
- orchestration upgrade.

---

# Success Criteria

The project is considered successful if:
- pipelines run automatically,
- data is historically stored,
- SQL analysis produces meaningful insights,
- architecture is clean and understandable,
- Docker setup works reproducibly,
- repository is portfolio-ready.

---

# Out of scope

Le projet ne doit PAS inclure :

machine learning,
Kafka,
Spark,
cloud complexe,
Kubernetes,
temps réel,
microservices,
orchestration complexe type Airflow,
NLP/sentiment analysis,
gros scraping massif.

# Example CV Description

> Built automated ETL pipelines collecting Steam promotional data and player activity metrics using Python, PostgreSQL, Docker and SQL analytics.

Or:

> Designed a batch data pipeline to analyze the impact of Steam featured promotions on player engagement.
