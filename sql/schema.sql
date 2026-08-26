-- the raw DDL: 
-- CREATE TABLE games (...), CREATE TABLE featured_events (...), etc., with real types/constraints/indexes.
-- This is the source of truth for your database structure, versioned in git 
-- and it's literally what you'd mount into Postgres's docker-entrypoint-initdb.d/ 
-- so docker compose up creates the tables automatically on first run (from the Docker plan earlier).

CREATE DATABASE IF NOT EXISTS steam_tracker;

CREATE TABLE app IF NOT EXISTS (
	app_id INT NOT NULL UNIQUE,
	name TEXT NOT NULL
);

CREATE TABLE appdetails IF NOT EXISTS (
	app_id INT NOT NULL UNIQUE,
	type TEXT,
	is_free BOOLEAN,
	publishers TEXT[],
	release_date TIMESTAMP,
	FOREIGN KEY (app_id) REFERENCES app(app_id)
);

CREATE TABLE activity IF NOT EXISTS (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    app_id INT NOT NULL,
    current_players INT,
    collected_at TIMESTAMP NOT NULL DEFAULT NOW(),
    FOREIGN KEY (app_id) REFERENCES app(app_id)
);

CREATE TABLE discounts IF NOT EXISTS (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    app_id INT NOT NULL,
    deal_type TEXT,
    discount_percent INTEGER,
    original_price NUMERIC(10,2),
    discount_price NUMERIC(10,2),
    collected_at TIMESTAMP NOT NULL DEFAULT NOW(),
    FOREIGN KEY (app_id) REFERENCES app(app_id)
);
