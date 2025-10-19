import requests
from bs4 import BeautifulSoup
from typing import List
import time

HEADERS = {"User-Agent": "Mozilla/5.0"}

def fetch_hellowork(query: str = "developpeur", limit: int = 20) -> List[dict]:
    search_url = f"https://www.hellowork.com/recherche/{query}/"
    r = requests.get(search_url, headers=HEADERS, timeout=15)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    offers = []
    cards = soup.select(".offer-card")[:limit]  # adapter le sélecteur
    for c in cards:
        title = c.select_one(".offer-title")
        comp = c.select_one(".company")
        loc = c.select_one(".location")
        url = c.select_one("a")["href"] if c.select_one("a") else None
        offers.append({
            "source": "hellowork",
            "source_id": None,
            "titre": title.get_text(strip=True) if title else None,
            "entreprise": comp.get_text(strip=True) if comp else None,
            "lieu": loc.get_text(strip=True) if loc else None,
            "description": None,
            "date_publication": None,
            "url_source": url
        })
        time.sleep(0.4)
    return offers
