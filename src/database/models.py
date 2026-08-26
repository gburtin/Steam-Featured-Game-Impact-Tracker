# the Python-side representation of your tables (games, featured_events, player_activity, game_metrics).
# If you go with SQLAlchemy ORM, these are class definitions; 
# if you go with SQLAlchemy Core (which your context.md already recommends as "very good learning"), 
# these would be Table objects instead. 
# Either way, this is what lets your load/ functions build an INSERT in Python rather than 
# hand-writing SQL strings each time.
from ctypes import ARRAY
import os
from xmlrpc.client import Boolean
from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class App(Base):
	__tablename__ = 'app'
	app_id = Column(Integer, primary_key=True, unique=True, nullable=False)
	name = Column(String, nullable=False)

class AppDetails(Base):
	__tablename__ = 'appdetails'
	app_id = Column(Integer, primary_key=True, unique=True, nullable=False)
	type = Column(String)
	is_free = Column(Boolean)
	publishers = Column(ARRAY(String))
	price_overview = Column(JSONB)
	release_date = Column(DateTime)

class Activity(Base):
	__tablename__ = 'activity'
	id = Column(Integer, primary_key=True, autoincrement=True)
	app_id = Column(Integer, ForeignKey('app.app_id'), nullable=False)
	current_players = Column(Integer)
	collected_at = Column(DateTime, nullable=False)

class Discount(Base):
	__tablename__ = 'discounts'
	id = Column(Integer, primary_key=True, autoincrement=True)
	app_id = Column(Integer, ForeignKey('app.app_id'), nullable=False)
	deal_type = Column(String)
	discount_percent = Column(Integer)
	original_price = Column(Numeric(10, 2))
	discount_price = Column(Numeric(10, 2))
	collected_at = Column(DateTime, nullable=False)
