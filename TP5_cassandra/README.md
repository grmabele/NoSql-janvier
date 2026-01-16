# TP5 — Manipulation d’une Base Cassandra

## 1. Objectif
Mettre en œuvre une base Cassandra pour :
- Créer un keyspace et une table `velib_status`
- Insérer des données depuis l’API Vélib Paris
- Comprendre le rôle de la clé de partition
- Observer les contraintes de requêtage propres à Cassandra

## 2. Architecture
- **Base de données** : Cassandra 4.1 (via Docker)
- **Keyspace** : `mobility`
- **Table** : `velib_status`
- **API source** : [Vélib Paris](https://opendata.paris.fr/explore/dataset/velib-emplacement-des-stations/)

## 3. Création du Keyspace et de la Table

```sql
-- Création du keyspace
CREATE KEYSPACE mobility
WITH replication = {'class': 'SimpleStrategy', 'replication_factor':1};

-- Utilisation du keyspace
USE mobility;

-- Création de la table velib_status
CREATE TABLE velib_status (
    station_id text,
    date timestamp,
    name text,
    lat double,
    lon double,
    bikes_available int,
    docks_available int,
    PRIMARY KEY (station_id, date)
);

4. Insertion des données

Script utilisé : TP5_velib_api.py

✅ Données insérées avec succès.

Les données insérées comprennent : station_id, date, name, lat, lon, bikes_available, docks_available.

5. Requêtes et observations

Exemples de requêtes exécutées dans cqlsh :

-- Avec clé de partition
SELECT * FROM velib_status WHERE station_id = '12027';

-- Requête sans clé de partition (interdite)
SELECT * FROM velib_status WHERE name = 'Montgallet - Charenton';

Analyse

Rôle de la clé de partition (station_id) :
La clé de partition détermine sur quel nœud du cluster les données sont stockées. Toutes les requêtes de lecture doivent inclure cette clé pour être efficaces.

Pourquoi Cassandra interdit certaines requêtes :
Sans clé de partition, Cassandra devrait scanner tous les nœuds pour trouver les données, ce qui est inefficace. Par sécurité et performance, elle bloque ce type de requêtes.

Différence avec une base relationnelle :
Contrairement à SQL, où on peut filtrer sur n’importe quelle colonne, Cassandra impose un modèle basé sur les requêtes prévues : la structure des tables doit être pensée pour les lectures attendues.

## 6. Captures d’écran

Exemple de table avec données insérées :

![Table velib_status](images/velib_table.png)

Exemple de requête avec clé de partition :

![Requête avec clé de partition](images/query_with_partition.png)

Exemple d’erreur lors d’une requête sans clé de partition :

![Requête sans clé de partition](images/query_without_partition.png)


7. Conclusion

Cassandra est optimisée pour les lectures et écritures distribuées rapides. La conception de la table doit toujours être centrée sur la clé de partition. Les requêtes doivent être planifiées dès la création du schéma pour garantir les performances.