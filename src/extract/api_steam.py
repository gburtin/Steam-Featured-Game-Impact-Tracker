import requests
import json
import os
from dotenv import load_dotenv

GetNumberOfCurrentPlayersUrl = "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/"
GetSchemaForGameUrl = "https://api.steampowered.com/ISteamUserStats/GetSchemaForGame/v2/"

def get_schema_for_game(app_id, api_key):
	params = {
		"appid": app_id,
		"key": api_key
	}
	response = requests.get(GetSchemaForGameUrl, params=params)
	if response.status_code == 200:
		data = response.json()
		print(f"API Response for App ID {app_id}: {json.dumps(data, indent=2)}")  # Debugging line
		if "game" in data and "availableGameStats" in data["game"]:
			return data["game"]["availableGameStats"]
	return None

def get_number_of_current_players(app_id, api_key):
	params = {
		"appid": app_id,
		"key": api_key
	}
	response = requests.get(GetNumberOfCurrentPlayersUrl, params=params)
	if response.status_code == 200:
		data = response.json()
		# print(f"API Response for App ID {app_id}: {json.dumps(data, indent=2)}")  # Debugging line
		if "response" in data and "player_count" in data["response"]:
			return data["response"]["player_count"]
	return None

def get_api_key():
	load_dotenv()  # Load environment variables from .env file
	api_key = os.getenv("STEAM_API_KEY")
	if not api_key:
		raise ValueError("STEAM_API_KEY environment variable not set")
	return api_key

if __name__ == "__main__":
	app_ids = [3527290]  # Example PEAK app ID
	for app_id in app_ids:
		count = get_number_of_current_players(app_id, get_api_key())
		print(f"PEAK ({app_id}) - Current Players: {count}")
		# get_schema_for_game(app_id, get_api_key())
		