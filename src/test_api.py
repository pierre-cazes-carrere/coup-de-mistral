import logging
import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://public-api.meteofrance.fr/public/DPObs/v1"
ROUTE = "/station/infrahoraire-6m"
ID_STATION = "13054001"  # Marignane (à vérifier dans la liste des stations)

Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    filename="logs/test_api.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

api_key = os.getenv("METEOFRANCE_API_KEY")
if not api_key:
    logging.error("METEOFRANCE_API_KEY absente du .env")
    raise SystemExit("Clé absente : vérifie ton .env")

try:
    response = requests.get(
        BASE_URL + ROUTE,
        params={"id_station": ID_STATION, "format": "json"},
        headers={"apikey": api_key, "accept": "*/*"},
        timeout=30,
    )
except requests.RequestException as exc:
    logging.error("Source indisponible : %s", type(exc).__name__)
    raise SystemExit("API injoignable, voir logs/test_api.log")

logging.info("GET %s id_station=%s -> %s", ROUTE, ID_STATION, response.status_code)
print("Code de réponse :", response.status_code)
print(response.text[:500])