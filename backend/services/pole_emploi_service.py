import requests, os

AUTH_URL = "https://entreprise.pole-emploi.fr/connexion/oauth2/access_token?realm=/partenaire"
API_URL = "https://api.pole-emploi.io/partenaire/offresdemploi/v2/offres/search"

CLIENT_ID = os.getenv("POLE_EMPLOI_CLIENT_ID")
CLIENT_SECRET = os.getenv("POLE_EMPLOI_CLIENT_SECRET")

def get_access_token():
    data = {
        "grant_type": "client_credentials",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "scope": "api_offresdemploiv2 o2dsoffre"
    }
    r = requests.post(AUTH_URL, data=data)
    r.raise_for_status()
    return r.json()["access_token"]

def get_pole_emploi_offers(commune: str, motsCles: str):
    token = get_access_token()
    headers = {"Authorization": f"Bearer {token}"}
    params = {"commune": commune, "motsCles": motsCles}
    r = requests.get(API_URL, headers=headers, params=params)
    r.raise_for_status()
    offers = []
    for item in r.json().get("resultats", []):
        offers.append({
            "source": "pole_emploi",
            "source_id": item.get("id"),
            "titre": item.get("intitule"),
            "entreprise": item.get("entreprise", {}).get("nom"),
            "lieu": item.get("lieuTravail", {}).get("libelle"),
            "description": item.get("description"),
            "date_publication": item.get("dateCreation"),
            "url_source": item.get("origineOffre", {}).get("urlOrigine"),
        })
    return {"count": len(offers), "offres": offers}
