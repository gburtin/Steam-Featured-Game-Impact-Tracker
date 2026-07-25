import requests
import json
import os
from dotenv import load_dotenv

# Get the number of current players for a specific app ID using the Steam API: https://partner.steamgames.com/doc/webapi/isteamuserstats
GetNumberOfCurrentPlayersUrl = "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/"
# Get the game description: https://github.com/Revadike/InternalSteamWebAPI/wiki/Get-App-Details
GetAppDetailsUrl = "https://store.steampowered.com/api/appdetails/"
# Get the list of all apps using the Steam API: https://partner.steamgames.com/doc/webapi/IStoreService#GetAppList
GetAppListUrl = "https://api.steampowered.com/IStoreService/GetAppList/v1/"

def get_app_details(app_id):
	"""Gets the details of a specific app on Steam. This API is now rate limited to 200 requests per 5 minutes."""
	params = {
		"appids": app_id,
		"cc": "fr", # "cc": "fr", # Country code for France for EU currency and EU store availability
		"l": "english" # "l": "english" for English language of description
	}
	response = requests.get(GetAppDetailsUrl, params=params)
	if response.status_code == 200:
		data = response.json()
		# print(f"API Response for App ID {app_id}: {json.dumps(data, indent=2)}")  # Debugging line
		if str(app_id) in data and "data" in data[str(app_id)]:
			return data[str(app_id)]["data"]
		else:
			print(f"Unexpected response structure for app ID {app_id}.")
	else:
		print(f"Failed to retrieve app details for app ID {app_id}. Status code: {response.status_code}, Response: {response.text}")
	return None


def get_price_info(app_id):
	"""Gets the price information of a specific app on Steam."""
	details = get_app_details(app_id)
	if details and "price_overview" in details:
		return details["price_overview"]
	else:
		print(f"No price information available for app ID {app_id}.")
	return None


def get_number_of_current_players(app_id, api_key):
	"""Gets the total number of players currently active in the specified app on Steam."""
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
		else:
			print(f"Unexpected response structure for app ID {app_id}.")
	else:
		print(f"Failed to retrieve current player count for app ID {app_id}. Status code: {response.status_code}, Response: {response.text}")
	return None


def get_app_list(api_key, last_appid=0, max_results=5):
	"""Returns a list of all apps available on the Steam Store. By default only "Game" items will be returned.
	The number of results is limited, so multiple requests should be made to obtain the full list. 
	The results are returned in order of appid, subsequent requests should pass the last appid 
	returned by the previous request as the last_appid parameter."""
	params = {
		"key": api_key,
		"last_appid": last_appid,
		"max_results": max_results,
	}
	response = requests.get(GetAppListUrl, params=params)
	if response.status_code == 200:
		print("Successfully retrieved app list from Steam API.")  # Debugging line
		data = response.json()
		print(f"API Response for App List: {json.dumps(data, indent=2)}")  # Debugging line
		if "response" in data and "apps" in data["response"]:
			return {
				"apps": data["response"]["apps"],
				"have_more_results": data["response"].get("have_more_results", False),
				"last_appid": data["response"].get("last_appid")
			}
		else:
			print("Unexpected response structure when retrieving app list.")
	else:
		print(f"Failed to retrieve app list. Status code: {response.status_code}, Response: {response.text}")
	return None


def get_api_key():
	"""Retrieves the Steam API key from environment variables."""
	load_dotenv()  # Load environment variables from .env file
	api_key = os.getenv("STEAM_API_KEY")
	if not api_key:
		# raise ValueError("STEAM_API_KEY environment variable not set")
		print("STEAM_API_KEY environment variable not set.")
	return api_key


if __name__ == "__main__":
	try:
		api_key = get_api_key()
		print (f"Using Steam API Key: {api_key}")  # Debugging line
		app_list = get_app_list(api_key)
		if app_list:
			print("--------------------------------")
			print(f"Retrieved {len(app_list['apps'])} apps from the Steam API.")
			print(json.dumps(app_list, indent=2))  # Print the list of apps for debugging
			print("--------------------------------")
			for app in app_list["apps"]:
				app_id = app["appid"]
				count = get_number_of_current_players(app_id, api_key)
				print(f"App ID {app_id} - Current Players: {count}")
				print("Details for game:")
				details = get_app_details(app_id)
				if details:
					print(json.dumps(details, indent=2))
		else:
			print("No apps retrieved from the Steam API.")
	except Exception as e:
		print(f"An error occurred: {e}")

	# details = get_app_details(2840770)
	# if details:
	# 	print(json.dumps(details, indent=2))
	# else:
	# 	print("No app details retrieved for the specified app ID.")
