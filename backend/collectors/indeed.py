import requests
from bs4 import BeautifulSoup
from typing import List
from datetime import datetime
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

def fetch_indeed(query: str = "developpeur", location: str = "France", limit: int = 20) -> List[dict]:
    """
    Exemple minimal : scrapes les résultats Indeed (structure susceptible de changer).
    Utilise des pauses pour réduire le risque de blocage.
    """
    base = "https://www.indeed.com/jobs"
    params = {"q": query, "l": location}
    r = requests.get(base, params=params, headers=HEADERS, timeout=15)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    offers = []
    cards = soup.select(".jobsearch-SerpJobCard")[:limit]
    for c in cards:
        title = c.select_one(".title a")
        comp = c.select_one(".sjcl .company")
        loc = c.select_one(".location")
        link = title["href"] if title and title.has_attr("href") else None
        url = f"https://www.indeed.com{link}" if link else None
        offers.append({
            "source": "indeed",
            "source_id": c.get("data-jk"),
            "titre": title.get_text(strip=True) if title else None,
            "entreprise": comp.get_text(strip=True) if comp else None,
            "lieu": loc.get_text(strip=True) if loc else None,
            "description": None,
            "date_publication": None,
            "url_source": url
        })
        time.sleep(0.5)  # pause courte par card
    return offers
