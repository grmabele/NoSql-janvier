import os
import requests
from datetime import datetime
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("MONGO_DBNAME")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db.villes_france

def fetch_cities(city_name, limit=5):
    url = "https://api-adresse.data.gouv.fr/search/"
    params = {"q": city_name, "limit": limit}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()["features"]

def insert_city(city):
    doc = {
        "nom": city["properties"]["city"],
        "code_postal": city["properties"]["postcode"],
        "latitude": city["geometry"]["coordinates"][1],
        "longitude": city["geometry"]["coordinates"][0],
        "timestamp": datetime.utcnow()  # Horodatage UTC
    }
    collection.insert_one(doc)
    print(f"Ajouté : {doc['nom']} à {doc['timestamp']}")

if __name__ == "__main__":
    cities = fetch_cities("Paris")
    for city in cities:
        insert_city(city)



