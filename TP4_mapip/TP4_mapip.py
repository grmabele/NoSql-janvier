
import redis
import time

# Connexion à Redis (par défaut localhost:6379)
r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

print("=== TP4_mapip - Début ===\n")

# 1. Créer une clé User et la renommer
r.set("User", "Alice")
print("Clé User créée :", r.get("User"))
r.rename("User", "User:1")
print("Clé renommée :", r.get("User:1"))

# 2. Créer plusieurs utilisateurs et lister les clés
r.set("User:2", "Bob")
r.set("User:3", "Charlie")
r.set("User:4", "Diana")

print("\nToutes les clés Redis :", r.keys("*"))
print("Clés commençant par User :", r.keys("User*"))

# 3. Afficher les valeurs de plusieurs clés en une seule opération
values = r.mget("User:1", "User:2", "User:3")
print("\nValeurs de User:1, User:2, User:3 :", values)

# 4. Modifier une valeur existante en ajoutant du texte
r.append("User:1", " (VIP)")
print("Nouvelle valeur User:1 :", r.get("User:1"))

# 5. Créer une clé uniquement si elle n'existe pas déjà
result = r.set("User:1", "NouvelleValeur", nx=True)  # nx=True => set only if not exists
print("\nTenter de recréer User:1 avec NX :", result)
print("Valeur actuelle de User:1 :", r.get("User:1"))

# 6. Clé temporaire avec durée de vie
r.set("User:Temp", "Temporaire", ex=5)  # expire après 5 sec
print("\nClé temporaire User:Temp :", r.get("User:Temp"))
print("TTL restant :", r.ttl("User:Temp"), "secondes")
time.sleep(6)
print("Après expiration, User:Temp =", r.get("User:Temp"))

# 7. Simuler un utilisateur avec plusieurs clés
r.set("User:6", "Eve")
r.set("User:6:City", "Paris", ex=10)  # durée de vie limitée
r.set("User:6:Age", 30)
r.set("User:6:Activity", "Running")
print("\nClés User:6 et associées :", r.mget("User:6","User:6:City","User:6:Age","User:6:Activity"))

# 8. Créer plusieurs clés atomiquement si aucune n'existe
result = r.msetnx({"User:7":"Frank","User:8":"Grace"})
print("\nmsetnx pour User:7 et User:8 (atomique) :", result)
print("Valeurs actuelles :", r.mget("User:7","User:8"))

# 9. Créer un utilisateur en Hash
r.hset("User:9", mapping={"Name":"Hugo","Age":25,"City":"Lyon"})
print("\nHash User:9 :", r.hgetall("User:9"))

# 10. Créer une liste et effectuer opérations dans une transaction
with r.pipeline() as pipe:
    pipe.rpush("Tasks", "Task1", "Task2", "Task3")
    pipe.lpush("Tasks", "Urgent1")
    pipe.rpush("Tasks", "Task4")
    pipe.execute()

print("\nListe Tasks :", r.lrange("Tasks", 0, -1))

print("\n=== TP4_mapip - Fin ===")
