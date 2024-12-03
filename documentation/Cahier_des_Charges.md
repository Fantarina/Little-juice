# Cahier des Charges Professionnel

## 1. Présentation du Projet

### Contexte
Little Juice, une entreprise spécialisée dans la vente de jus de fruits, souhaite une solution logicielle complète pour :
- **Gérer les stocks de matières premières** et générer des alertes lorsqu’un seuil critique est atteint.
- **Analyser l’impact des conditions météorologiques** sur les ventes grâce à des données collectées automatiquement.

### Objectifs Stratégiques
- **Optimiser la gestion des stocks** pour éviter les ruptures et le gaspillage.
- **Améliorer la prise de décision commerciale** grâce à une analyse précise des tendances météorologiques.



## 2. Périmètre

### Inclus dans le Périmètre
- Suivi des stocks via des capteurs simulés.
- Récupération et traitement des données météorologiques.
- Notification des utilisateurs sur smartphone Android.
- Développement d’une application web et mobile.

### Hors Périmètre
- Intégration avec des ERP existants.
- Compatibilité iOS pour les notifications.



## 3. Livrables

### Documentations
- Cahier des charges (ce document).
- Justification des choix technologiques.
- Diagrammes d'architecture (UML, flux).

### Développements
1. Backend :
   - Serveur MQTT pour la gestion des données capteurs.
   - API REST pour l’accès et le traitement des données.
   - Base de données sécurisée.
2. Frontend :
   - Application web accessible via navigateur.
   - Application mobile Android.

### Déploiement
- Services hébergés sur un serveur dédié.
- Notifications push pour les alertes critiques.



## 4. Contraintes

### Techniques
- Protocole de communication : **MQTT**.
- Langages : Python pour le backend, JavaScript (React.js) pour le frontend.
- Base de données : PostgreSQL.

### Délais
- Début : **26 novembre 2024**
- Fin : **10 décembre 2024**

### Ressources
- Serveur dédié pour les tests et le déploiement.
- Équipe projet : 2-3 membres.



## 5. Architecture Technique

### Description des Entités
1. **Smartphone Android** :
   - Réception des notifications push.
   - Consultation des données via une interface mobile.
2. **Serveur MQTT** :
   - Collecte et transmission des données capteurs.
3. **Serveur d’Application** :
   - Stockage et traitement des données.
   - API pour la communication avec les applications clientes.
4. **Serveur de Notifications** :
   - Gestion des alertes et notifications push.

### Diagramme de Flux (Référence)
Un diagramme d'architecture détaillé sera annexé pour clarifier les interactions.



## 6. Planification

| **Tâche**                            | **Responsable** | **Début**       | **Fin**         |
|--|--|--|--|
| Analyse des besoins et cadrage       | Équipe projet   | 26/11/2024      | 27/11/2024      |
| Rédaction du cahier des charges      | Équipe projet   | 27/11/2024      | 28/11/2024      |
| Configuration du serveur MQTT        | Backend         | 28/11/2024      | 01/12/2024      |
| Développement des APIs backend       | Backend         | 01/12/2024      | 04/12/2024      |
| Développement frontend (web/mobile)  | Frontend        | 04/12/2024      | 07/12/2024      |
| Intégration et tests                 | Équipe projet   | 08/12/2024      | 09/12/2024      |
| Déploiement                          | Équipe projet   | 09/12/2024      | 10/12/2024      |



## 7. Critères de Réussite

- **Performance** : Rapidité des notifications (latence < 1s).
- **Fiabilité** : Taux de disponibilité des services > 99%.
- **Satisfaction utilisateur** : Interfaces intuitives et ergonomiques.
- **Documentation** : Exhaustive et accessible.



## 8. Annexes

### Références Techniques
- [MQTT](https://mqtt.org)
- [Open-Meteo API](https://open-meteo.com/en/docs)
- [Ntfy Notifications](https://ntfy.sh)

### API Utilisées
- Open-Meteo pour les données météorologiques.
- MQTT pour la communication des capteurs.



## 9. Auteur

- **Nom** : Rochat Lise
- **Date** : 03 Décembre 2024
- **Version** : 2.0

