import base64
import json
import os
from datetime import datetime, timezone

import requests
from dotenv import load_dotenv

load_dotenv()

URL = "https://public-api.meteofrance.fr/public/DPObs/v1/liste-stations"
key = os.getenv("METEOFRANCE_API_KEY") or ""

print("Longueur :", len(key))
print("Espaces ou retours en bord de clé :", key != key.strip())
print("Guillemets dans la clé :", '"' in key or "'" in key)
print("Trois premiers caractères :", key[:3])

# Une clé de ce type est souvent un JWT : 3 segments séparés par des points.
parts = key.split(".")
print("Segments séparés par un point :", len(parts))
if len(parts) == 3:
    try:
        payload = parts[1] + "=" * (-len(parts[1]) % 4)
        data = json.loads(base64.urlsafe_b64decode(payload))
        print("Champs du contenu :", sorted(data.keys()))
        if "exp" in data:
            expiration = datetime.fromtimestamp(data["exp"], tz=timezone.utc)
            print("Expiration (UTC) :", expiration)
    except Exception as exc:
        print("Décodage impossible :", type(exc).__name__)

# On teste les deux façons d'envoyer la clé
tests = {
    "en-tête apikey": {"apikey": key.strip()},
    "en-tête Authorization Bearer": {"Authorization": f"Bearer {key.strip()}"},
}
for nom, headers in tests.items():
    reponse = requests.get(URL, headers=headers, timeout=30)
    print(nom, "->", reponse.status_code)