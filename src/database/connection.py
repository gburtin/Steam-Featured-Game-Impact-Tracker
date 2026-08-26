# the single place that knows how to connect to Postgres:
# builds the connection string/engine from your env vars (POSTGRES_HOST, POSTGRES_USER, etc.), 
# and exposes something like get_engine() that every other file reuses. 
# This exists so connection details live in exactly one place 
# instead of every script hardcoding a connection string.

import os
from sqlalchemy import create_engine

def get_engine():
	"""Creates and returns a SQLAlchemy engine for connecting to the PostgreSQL database."""
	host = os.getenv("POSTGRES_HOST", "localhost")
	port = os.getenv("POSTGRES_PORT", "5432")
	user = os.getenv("POSTGRES_USER", "postgres")
	password = os.getenv("POSTGRES_PASSWORD", "password")
	dbname = os.getenv("POSTGRES_DB", "steam_data")

	connection_string = f"postgresql://{user}:{password}@{host}:{port}/{dbname}"
	engine = create_engine(connection_string)
	return engine
