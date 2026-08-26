# the actual business logic: 
# functions like insert_featured_event(data), insert_player_activity(app_id, count). 
# These import the connection from database/connection.py (and optionally the table defs from models.py), 
# and are what your main.py orchestrator calls once extract/ has fetched something. 
# Small note: this is the planned name in structure.md — 
#   your actual file is currently load/postgresql.py, 
#   worth reconciling one way or the other so the doc matches reality.

import os
from sqlalchemy import insert
from sqlalchemy.orm import Session
from database.connection import get_engine

def insert_app(app_data):
	"""Inserts a new app into the 'app' table."""
	engine = get_engine()
	with Session(engine) as session:
		stmt = insert(App).values(app_data)
		session.execute(stmt)
		session.commit()

def insert_app_details(app_details_data):
	"""Inserts app details into the 'appdetails' table."""
	engine = get_engine()
	with Session(engine) as session:
		stmt = insert(AppDetails).values(app_details_data)
		session.execute(stmt)
		session.commit()

def insert_activity(activity_data):
	"""Inserts player activity data into the 'activity' table."""
	engine = get_engine()
	with Session(engine) as session:
		stmt = insert(Activity).values(activity_data)
		session.execute(stmt)
		session.commit()

def insert_discount(discount_data):
	"""Inserts discount data into the 'discounts' table."""
	engine = get_engine()
	with Session(engine) as session:
		stmt = insert(Discount).values(discount_data)
		session.execute(stmt)
		session.commit()

