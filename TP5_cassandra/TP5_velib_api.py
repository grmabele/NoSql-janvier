import requests
from cassandra.cluster import Cluster
from datetime import datetime

# Connexion à Cassandra
cluster = Cluster(['127.0.0.1'])
session = cluster.connect('mobility')

# API Vélib (v2.1)
url = "https://opendata.paris.fr/api/explore/v2.1/catalog/datasets/velib-emplacement-des-stations/records?limit=20"
response = requests.get(url)
data = response.json()["results"]

# Insertion des données
for record in data:
    station_id = record["stationcode"]
    name = record["name"]
    lat = record["coordonnees_geo"]["lat"]
    lon = record["coordonnees_geo"]["lon"]

    # Données de disponibilité (peuvent être absentes sur ce dataset)
    bikes_available = record.get("numbikesavailable", 0)
    docks_available = record.get("numdocksavailable", 0)

    date = datetime.now()

    session.execute(
        """
        INSERT INTO velib_status (
            station_id,
            date,
            name,
            lat,
            lon,
            bikes_available,
            docks_available
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (
            station_id,
            date,
            name,
            lat,
            lon,
            bikes_available,
            docks_available
        )
    )

print("✅ Données Vélib insérées avec succès dans Cassandra.")
