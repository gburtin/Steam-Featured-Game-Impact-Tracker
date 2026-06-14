```
Steam-Featured-Game-Impact-Tracker/
├── src/
│   ├── extract/
│   │   ├── scraping_homepage.py
│   │   └── api_steam.py
│   ├── load/
│   │   └── postgres.py
│   ├── transform/
│   ├── database/
│   │   ├── connection.py
│   │   └── models.py
│   └── utils/
├── sql/
│   ├── schema.sql
│   ├── seed.sql
│   └── queries/
├── data/
│   ├── raw/
│   │   ├── homepage/
│   │   └── steam_api/
│   └── processed/
├── logs/
├── notebooks/
├── tests/
├── .env
├── .env.example
├── requirements.txt
├── README.md
└── context.md
```

# Rôle de chaque zone

- extract: scraping homepage + appels API.
- src/load/: insertion PostgreSQL.
- src/database/: connexion, helpers, éventuellement modèles.
- sql/: tout le SQL versionné, surtout schema.sql.
- raw: fichiers bruts archivés.
- data/processed/: données nettoyées intermédiaires si besoin.
- logs/: exécution et erreurs.
- tests/: tests de fonctions critiques comme app_id, parsing prix, etc.