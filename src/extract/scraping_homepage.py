# fetch HTML de https://store.steampowered.com/
# sauvegarder snapshot HTML dans data/raw/homepage/YYYYMMDD_HHMMSS.html
# parser avec BeautifulSoup
# localiser la section "Discounts & Events" (rechercher éléments de la page contenant ce titre, ou endpoint /api/featured si disponible)
# pour chaque carte jeu dans la section:
# extraire name
# extraire app_id (souvent présent dans le lien href /app/<app_id>/...)
# extraire game_url
# ajouter collected_at = now
# afficher en console et/ou écrire en JSON/CSV dans data/featured/YYYYMMDD_HHMMSS.json

import re

import requests
from bs4 import BeautifulSoup
from datetime import datetime
import os
import json


def scrape_steam_homepage():
	url = "https://store.steampowered.com/"
	response = requests.get(url)

	if response.status_code != 200:
		print(f"Erreur lors de la récupération de la page: {response.status_code}")
		return

	html_content = response.text
	soup = BeautifulSoup(html_content, 'html.parser')

	# Localiser la section "Discounts & Events"
	discounts_section = soup.find('div', class_='special_offers')
	if not discounts_section:
		print("Special Offers section not found on the homepage.")
		return

	games_data = []
	game_cards_spotlight = discounts_section.find_all('div', class_='home_area_spotlight')
	gamecards_daily_deals = discounts_section.find_all('a', class_='store_capsule daily_deal')

	# spotlight cards
	# appid: div, data-ds-appid
	# name: img, alt
	# game_url: a, href
	# deal_type: span, class_='spotlight_title'
	# deal_body: div, class_='spotlight_body' 

	# daily deal cards
	# appid: a, data-ds-appid
	# name: img, alt
	# game_url: a, href
	# deal_type: div, class_='dailydeal_desc'
	# deal_body: N/A

	for card in game_cards_spotlight:
		app_id = card.get('data-ds-appid', None)
		name = card.find('img')['alt'] if card.find('img') else None
		game_url = card.find('a')['href'] if card.find('a') else None
		deal_type = card.find('span', class_='spotlight_title').text.strip() if card.find('span', class_='spotlight_title') else None
		deal_body = card.find('div', class_='spotlight_body').text.strip() if card.find('div', class_='spotlight_body') else None

		games_data.append({
			'card_type': 'spotlight',
			'app_id': app_id,
			'name': name,
			'game_url': game_url,
			'deal_type': deal_type,
			'deal_body': deal_body,
			'collected_at': datetime.now().isoformat()
		})

	for card in gamecards_daily_deals:
		app_id = card.get('data-ds-appid', None)
		name = card.find('img')['alt'] if card.find('img') else None
		game_url = card['href'] if card.has_attr('href') else None
		deal_type = card.find('div', class_='dailydeal_desc').text.strip() if card.find('div', class_='dailydeal_desc') else None
		deal_body = None

		games_data.append({
			'card_type': 'daily_deal',
			'app_id': app_id,
			'name': name,
			'game_url': game_url,
			'deal_type': deal_type,
			'deal_body': deal_body,
			'collected_at': datetime.now().isoformat()
		})

	# Afficher les données en console
	# for game in games_data:
	# 	print(game)

	# Sauvegarder les données dans un fichier JSON
	timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
	output_dir = f"data/raw/homepage/special_offers/{timestamp}"
	os.makedirs(output_dir, exist_ok=True)
	
	# imprimer games_data dans un fichier JSON
	with open(f"{output_dir}/featured_games.json", 'w', encoding='utf-8') as f:
		json.dump(games_data, f, indent=4, ensure_ascii=False)
	
	# imprimer discounts_section dans un fichier pour debug
	with open(f"{output_dir}/special_offers_section_snapshot.html", 'w', encoding='utf-8') as f:
		f.write(discounts_section.prettify())
	
	return games_data

if __name__ == "__main__":
	scrape_steam_homepage()