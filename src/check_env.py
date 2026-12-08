import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("METEOFRANCE_API_KEY")
print("Clé chargée :", key is not None)
print("Longueur de la clé :", len(key) if key else 0)