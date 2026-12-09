import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

URL = "https://public-api.meteofrance.fr/public/DPObs/v1/liste-stations"
api_key = os.getenv("METEOFRANCE_API_KEY")
if not api_key:
    raise SystemExit("Clé absente : vérifie ton .env")

response = requests.get(URL, headers={"apikey": api_key}, timeout=30)
print("Code de réponse :", response.status_code)

if response.status_code == 200:
    Path("data/raw").mkdir(parents=True, exist_ok=True)
    Path("data/raw/liste_stations.csv").write_bytes(response.content)
    # On affiche seulement les 5 premières lignes pour voir la structure
    for line in response.text.splitlines()[:5]:
        print(line)