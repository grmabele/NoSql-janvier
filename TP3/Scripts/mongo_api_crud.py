import os
import requests
from pymongo import MongoClient
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("MONGO_DBNAME")

# Connexion MongoDB
client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db.villes_france

# =====================
# API : récupération des villes
# =====================
def fetch_cities_from_api(city_name):
    url = "https://api-adresse.data.gouv.fr/search/"
    params = {"q": city_name, "limit": 5}
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()["features"]

# =====================
# CREATE
# =====================
def create_city(city):
    doc = {
        "nom": city["properties"]["city"],
        "code_postal": city["properties"]["postcode"],
        "latitude": city["geometry"]["coordinates"][1],
        "longitude": city["geometry"]["coordinates"][0]
    }
    result = collection.insert_one(doc)
    print(f"Ville ajoutée : {doc['nom']} (id={result.inserted_id})")

# =====================
# READ
# =====================
def read_cities():
    print("\nVilles en base :")
    for city in collection.find():
        print(city)

# =====================
# UPDATE
# =====================
def update_city(city_name, new_postcode):
    collection.update_one(
        {"nom": city_name},
        {"$set": {"code_postal": new_postcode}}
    )
    print(f"Ville {city_name} mise à jour")

# =====================
# DELETE
# =====================
def delete_city(city_name):
    collection.delete_one({"nom": city_name})
    print(f"Ville {city_name} supprimée")

# =====================
# MAIN
# =====================
if __name__ == "__main__":
    print("\n--- API + MongoDB CRUD ---")

    cities = fetch_cities_from_api("Paris")

    for city in cities:
        create_city(city)

    read_cities()
    update_city("Paris", "75000")
    delete_city("Paris")






