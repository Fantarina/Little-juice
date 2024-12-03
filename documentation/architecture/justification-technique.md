
# Justification Technique - LITTLE JUICE

## 1. Objectif

Ce document présente et justifie les choix technologiques effectués pour le projet LITTLE JUICE, en alignement avec les besoins fonctionnels, les contraintes techniques, et les objectifs du client.


## 2. Technologies et Justifications

### Protocoles et Communication : MQTT
- **Pourquoi ce choix ?**
  - Protocole léger et optimisé pour les communications IoT.
  - Approche "publish/subscribe" idéale pour la gestion des capteurs et des notifications.
  - Compatible avec des environnements à faible bande passante et faible latence.
- **Alternatives envisagées :**
  - HTTP : Trop lourd pour des communications fréquentes.
  - WebSocket : Complexité inutile pour ce projet.


### Backend : Python
- **Pourquoi ce choix ?**
  - Écosystème riche avec des frameworks adaptés à notre besoin (Flask, FastAPI).
  - Syntaxe intuitive, facilitant la collaboration et la productivité.
  - Intégration native avec PostgreSQL et bibliothèques pour MQTT.
- **Alternatives envisagées :**
  - Node.js : Performant, mais demande une expertise avancée pour des tâches spécifiques.
  - Java : Moins flexible pour un projet de courte durée.


### Frontend et Mobile : Flutter
- **Pourquoi ce choix ?**
  - Solution unique pour développer des applications mobiles (Android, iOS) et web.
  - Performances élevées grâce à la compilation native pour mobile et CanvasKit pour le web.
  - Widgets natifs permettant une interface utilisateur cohérente et moderne.
  - Simplifie la gestion des ressources et améliore la productivité grâce au "hot reload".
- **Alternatives envisagées :**
  - React Native : Moins performant sur Android et nécessite un "bridge" pour interagir avec les composants natifs.
  - Kotlin/Java : Limité au développement Android natif, réduisant la flexibilité future.


### Bases de Données : PostgreSQL
- **Pourquoi ce choix ?**
  - Base de données relationnelle robuste et évolutive.
  - Gestion avancée des types de données et des relations complexes.
  - Sécurité et performances adaptées à un projet de taille moyenne.
- **Alternatives envisagées :**
  - MySQL : Similaire, mais PostgreSQL offre un meilleur support pour les types avancés.
  - MongoDB : Moins adapté pour des relations complexes entre entités.

### Outils de Développement
- **GitLab**
  - Gestion des versions, des issues, et des pipelines CI/CD intégrés.
  - Facilite la collaboration et assure la traçabilité des développements.
- **Docker**
  - Uniformisation des environnements de développement et de production.
  - Simplifie le déploiement grâce à la conteneurisation.


## 3. Interfaces et API

### Endpoints API Backend

| **Méthode** | **URL**          | **Description**                     |
|-------------|------------------|-------------------------------------|
| GET         | /api/stocks      | Récupérer le niveau des stocks      |
| GET         | /api/weather     | Récupérer les données météo         |
| POST        | /api/alerts      | Déclencher une alerte               |
| POST        | /api/sensors     | Recevoir des données capteurs       |

### MQTT Topics

| **Topic**             | **Description**                        |
|-----------------------|----------------------------------------|
| sensors/stocks        | Données des capteurs sur les stocks   |
| weather/forecast      | Données météorologiques               |
| alerts/notifications  | Notifications push                    |


## 4. Synthèse

### Pertinence des Choix
- Tous les choix technologiques sont alignés avec les besoins du projet : scalabilité, fiabilité, et simplicité.
- L'utilisation de Flutter pour un développement unique des interfaces (web et mobile) optimise les ressources.

### Facilité d'Adoption
- Les technologies choisies (Python, Flutter, PostgreSQL) sont bien documentées et disposent d'une communauté active, facilitant leur maîtrise rapide par l'équipe.

### Évolutivité
- Les solutions proposées garantissent une capacité d'adaptation et d'ajout de nouvelles fonctionnalités sans complexité excessive.


## 5. Annexe
- [Documentation MQTT](https://mqtt.org)
- [Guide PostgreSQL](https://www.postgresql.org/docs/)
- [Documentation Flutter](https://flutter.dev/docs)
- [GitLab CI/CD](https://docs.gitlab.com/ee/ci/)