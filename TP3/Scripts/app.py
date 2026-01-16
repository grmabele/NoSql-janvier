from flask import Flask, render_template, jsonify
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("MONGO_DBNAME")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db.villes_france

app = Flask(__name__, template_folder="../templates")  # ajuster si app.py est dans Scripts/

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/villes")
def get_villes():
    villes = list(collection.find())
    # Convertir ObjectId en string pour JSON
    for v in villes:
        v["_id"] = str(v["_id"])
    return jsonify(villes)

if __name__ == "__main__":
    app.run(debug=True)
