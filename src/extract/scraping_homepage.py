# fetch HTML de https://store.steampowered.com/
# sauvegarder snapshot HTML dans data/raw/homepage/YYYYMMDD_HHMMSS.html
# parser avec BeautifulSoup
# localiser la section "Discounts & Events" (rechercher éléments de la page contenant ce titre, ou endpoint /api/featured si disponible)
# pour chaque carte jeu dans la section:
# extraire name
# extraire app_id (souvent présent dans le lien href /app/<app_id>/...)
# extraire discount_percent (ou 0 si absent)
# extraire discounted_price et original_price si disponibles
# extraire game_url
# ajouter collected_at = now
# afficher en console et/ou écrire en JSON/CSV dans data/featured/YYYYMMDD_HHMMSS.json

import re

import requests
from bs4 import BeautifulSoup
from datetime import datetime
import os
import json

PRICE_RE = re.compile(r"[-+]?[0-9]+[.,]?[0-9]*")

def get_currency(text):
	if not text: return None
	# extraire le symbole monétaire (tout ce qui n'est pas un chiffre, une virgule ou un point)
	m = re.search(r"[^\d.,]+", text.replace("\u00A0"," ").strip())
	return m.group(0).strip() if m else None

def parse_price(text):
    if not text: return None
    # garder le premier nombre trouvé, remplacer virgule par point
    m = PRICE_RE.search(text.replace("\u00A0"," ").strip())
    return float(m.group(0).replace(",", ".")) if m else None

def parse_discount(text):
    if not text: return 0
    try:
        return int(re.sub(r"[^\d-]+", "", text))
    except ValueError:
        return 0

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
	# itemkey: div, data-ds-itemkey
	# name: img, alt
	# img_url: img, data-image-url
	# game_url: a, href
	# deal_type: span, class_='spotlight_title'
	# deal_body: div, class_='spotlight_body' 
	# discount_percent: div, class_='discount_pct'
	# currency
	# original_price: div, class_='discount_original_price'
	# discount_price: div, class_='discounted_final_price'

	# daily deal cards
	# appid: a, data-ds-appid
	# itemkey: a, data-ds-itemkey
	# name: img, alt
	# img_url: img, data-image-url
	# game_url: a, href
	# deal_type: div, class_='dailydeal_desc'
	# deal_body: N/A
	# discount_percent: div, class_='discount_pct'
	# currency
	# original_price: div, class_='discount_original_price'
	# discount_price: div, class_='discounted_final_price'

	for card in game_cards_spotlight:
		app_id = card.get('data-ds-appid', None)
		item_key = card.get('data-ds-itemkey', None)
		name = card.find('img')['alt'] if card.find('img') else None
		img_url = card.find('img')['data-image-url'] if card.find('img') else None
		game_url = card.find('a')['href'] if card.find('a') else None
		deal_type = card.find('span', class_='spotlight_title').text.strip() if card.find('span', class_='spotlight_title') else None
		deal_body = card.find('div', class_='spotlight_body').text.strip() if card.find('div', class_='spotlight_body') else None
		discount_percent = parse_discount(card.find('div', class_='discount_pct').text.strip()) if card.find('div', class_='discount_pct') else 0
		original_price = card.find('div', class_='discount_original_price').text.strip() if card.find('div', class_='discount_original_price') else None
		discount_price = card.find('div', class_='discount_final_price').text.strip() if card.find('div', class_='discount_final_price') else None
		parse_discount_price = parse_price(discount_price)
		parse_original_price = parse_price(original_price)
		currency = get_currency(original_price)

		games_data.append({
			'card_type': 'spotlight',
			'app_id': app_id,
			'item_key': item_key,
			'name': name,
			'img_url': img_url,
			'game_url': game_url,
			'deal_type': deal_type,
			'deal_body': deal_body,
			'discount_percent': discount_percent,
			'original_price': parse_original_price,
			'discount_price': parse_discount_price,
			'currency': currency,
			'collected_at': datetime.now().isoformat()
		})

	for card in gamecards_daily_deals:
		app_id = card.get('data-ds-appid', None)
		item_key = card.get('data-ds-itemkey', None)
		name = card.find('img')['alt'] if card.find('img') else None
		img_url = card.find('img')['data-image-url'] if card.find('img') else None
		game_url = card['href'] if card.has_attr('href') else None
		deal_type = card.find('div', class_='dailydeal_desc').text.strip() if card.find('div', class_='dailydeal_desc') else None
		deal_body = None
		discount_percent = parse_discount(card.find('div', class_='discount_pct').text.strip()) if card.find('div', class_='discount_pct') else 0
		original_price = card.find('div', class_='discount_original_price').text.strip() if card.find('div', class_='discount_original_price') else None
		discount_price = card.find('div', class_='discount_final_price').text.strip() if card.find('div', class_='discount_final_price') else None
		parsed_original_price = parse_price(original_price)
		parsed_discount_price = parse_price(discount_price)
		currency = get_currency(original_price)

		games_data.append({
			'card_type': 'daily_deal',
			'app_id': app_id,
			'item_key': item_key,
			'name': name,
			'img_url': img_url,
			'game_url': game_url,
			'deal_type': deal_type,
			'deal_body': deal_body,
			'discount_percent': discount_percent,
			'original_price': parsed_original_price,
			'discount_price': parsed_discount_price,
			'currency': currency,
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