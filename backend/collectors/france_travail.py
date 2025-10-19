import requests
from datetime import datetime
from typing import List

def fetch_france_travail(query: str = "developpeur", limit: int = 50) -> List[dict]:
    """
    Exemple générique : si France Travail fournit une API JSON, utilisez-la.
    Ici, placeholder : adapte l'URL / params selon l'API officielle.
    """
    API_URL = "https://api.francetravail.example/offers"  # <--- remplacer si tu as l'URL réelle
    params = {"q": query, "limit": limit}
    resp = requests.get(API_URL, params=params, timeout=15)
    resp.raise_for_status()
    data = resp.json()
    # adapter selon la structure renvoyée ; retourne liste d'objets standardisés
    offers = []
    for item in data.get("results", []):
        offers.append({
            "source": "france_travail",
            "source_id": item.get("id"),
            "titre": item.get("title") or item.get("titre"),
            "entreprise": item.get("company") or item.get("employer"),
            "lieu": item.get("location"),
            "description": item.get("description") or "",
            "date_publication": item.get("date") or None,
            "url_source": item.get("url") or item.get("apply_url"),
        })
    return offers
