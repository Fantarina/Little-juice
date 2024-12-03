
# Justification technique - LITTLE JUICE

## Choix de Flutter pour l'application mobile

### Avantages
1. **Cross-platform** : Flutter permet de développer une seule base de code pour Android et iOS, bien que nous ciblions Android dans un premier temps.
2. **Performance** : Flutter utilise le moteur Dart, compilé en natif, offrant des performances proches des applications natives.
3. **Ergonomie** : L'écosystème Flutter inclut des widgets natifs et personnalisés, facilitant la création d'interfaces modernes et réactives.
4. **Communauté Active** : Large base d'utilisateurs et nombreuses ressources disponibles.
5. **Productivité** : Fonctionnalité de "hot reload" pour tester les modifications en temps réel.

### Technologies associées
- **Langage** : Dart, simple et puissant.
- **IDE** : Visual Studio Code ou Android Studio avec extensions Flutter.
- **Tests** : Support intégré pour les tests unitaires et UI.

### Pourquoi ne pas choisir react native ?
- Flutter offre une meilleure gestion des animations et des performances sur Android.
- Le "bridge" de React Native peut introduire une latence supplémentaire.

### Conclusion
Flutter est idéal pour ce projet grâce à sa productivité, ses performances et sa flexibilité pour créer une application robuste et évolutive.


## Interfaces et API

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


## Choix Techniques

### Technologies Utilisées
- **MQTT** : Communication légère et efficace entre capteurs et serveur.
- **REST API** : Interfaces pour les applications web et mobiles.
- **Base de Données** : PostgreSQL pour un stockage structuré et évolutif.

### Justification
1. **Scalabilité** : Architecture modulaire permettant une montée en charge.
2. **Simplicité** : Utilisation de protocoles standardisés (REST, MQTT).
3. **Performance** : PostgreSQL assure des requêtes rapides et fiables, même avec des volumes de données importants.
