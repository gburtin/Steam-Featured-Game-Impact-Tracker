# CREATE TABLE games (
# 	app_id INT NOT NULL UNIQUE,
# 	name TEXT NOT NULL
# );

# CREATE TABLE activity (
#     id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
#     app_id INT NOT NULL,
#     current_players INT,
#     collected_at TIMESTAMP NOT NULL DEFAULT NOW(),
# 	FOREIGN KEY (app_id) REFERENCES games(app_id)
# );

# CREATE TABLE discounts (
#     id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
#     app_id INT NOT NULL,
#     deal_type TEXT,
#     discount_percent INTEGER,
#     original_price NUMERIC(10,2),
#     discount_price NUMERIC(10,2),
#     collected_at TIMESTAMP NOT NULL DEFAULT NOW(),
#     FOREIGN KEY (app_id) REFERENCES games(app_id)
# );

def load_games_table(games_data):

def load_discounts_table(discounts_data):

def load_activity_table(activity_data):


def load_tables(games_data, activity_data, discounts_data):
	load_games_table(games_data)
	load_activity_table(activity_data)
	load_discounts_table(discounts_data)