# Steam Featured Game Impact Tracker

An ETL pipeline that tracks games featured in Steam's "Discounts & Events" homepage section and measures the impact of that visibility on player activity over time.

**Hypothesis:** being featured on Steam's homepage temporarily increases a game's player activity.

## Architecture

```
Steam Homepage (scraping) ─┐
Steam Web API              ├─▶ Extractors ─▶ Bronze (raw JSON/HTML) ─▶ PostgreSQL (Silver) ─▶ SQL analytics ─▶ Dashboard
Steam Store API            ┘
```

- **Bronze layer**: raw, timestamped snapshots of scraped HTML and API responses — kept for reproducibility and debugging.
- **Silver layer**: normalized PostgreSQL tables (`games`, `featured_events`, `player_activity`, `game_metrics`) for historical, queryable data.

## Tech stack

- **Extraction**: Python, `requests`, `BeautifulSoup`
- **Storage**: PostgreSQL, SQLAlchemy
- **Orchestration**: cron (batch pipelines, no streaming/Airflow by design)
- **Environment**: Docker / Docker Compose
- **Analytics**: SQL (CTEs, window functions), Streamlit dashboard

## Project status

Active learning project — data engineering fundamentals (APIs, SQL modeling, batch ETL, Docker).

- [x] Homepage scraping (featured games, discounts, prices)
- [x] Steam Web/Store API integration (player counts, app catalog, game metadata)
- [ ] PostgreSQL load layer
- [ ] Dockerized environment
- [ ] SQL analytics + dashboard

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # then fill in STEAM_API_KEY
```
