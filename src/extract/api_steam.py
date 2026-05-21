import requests
import json
import os

NumberOfCurrentPlayersUrl = "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/"

def get_number_of_current_players(app_id, api_key):
	params = {
		"appid": app_id,
		"key": api_key
	}
	response = requests.get(NumberOfCurrentPlayersUrl, params=params)
	if response.status_code == 200:
		data = response.json()
		if "response" in data and "player_count" in data["response"]:
			return data["response"]["player_count"]
	return None

def get_api_key():
	api_key = os.getenv("STEAM_API_KEY")
	if not api_key:
		raise ValueError("STEAM_API_KEY environment variable not set")
	return api_key