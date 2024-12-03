
# Diagrammes UML - LITTLE JUICE

## 1. Diagramme de cas d'utilisation
**Description** : Présente les différentes interactions entre les utilisateurs et le système.

```plaintext
+---------------+           +-------------------------+
| Utilisateur   | --------> | Application Mobile      |
+---------------+           +-------------------------+
                                    |
                                    v
+-------------------------+      +--------------------+
| Serveur d'Application   | ---> | Base de Données    |
+-------------------------+      +--------------------+
```

## 2. Diagramme de séquence
**Description** : Décrit le flux principal d'envoi des données et notifications.

```plaintext
Utilisateur -> Application Mobile : Consultation des données
Application Mobile -> API Backend : Requête GET /api/stocks
API Backend -> Base de Données : Lecture des niveaux de stock
Base de Données -> API Backend : Données retournées
API Backend -> Application Mobile : Réponse JSON
Application Mobile -> Utilisateur : Affichage des données
```

## 3. Diagramme de classes
**Description** : Structure des classes principales du backend.

```plaintext
+-------------------+
|   StockService    |
+-------------------+
| - getStocks()     |
| - updateStocks()  |
+-------------------+
           |
           v
+----------------------+
|   AlertService       |
+----------------------+
| - createAlert()      |
| - sendNotification() |
+----------------------+
```
