# Little Juice - Système de Gestion et Notifications


## Description du Projet

Ce projet est une solution logicielle développée pour **Little Juice**, une entreprise spécialisée dans la vente de jus de fruits. L’objectif est de fournir un système intelligent qui collecte, traite et affiche les données des stocks et des prévisions météorologiques, tout en alertant les utilisateurs via des notifications en cas d’événements importants.

## Fonctionnalités principales 

- Suivi des stocks de matières premières avec alertes pour seuils critiques.
- Récupération et traitement des prévisions météorologiques (via des API).
- Notification des utilisateurs sur leurs smartphones en cas d'événements significatifs.
- Application Web et mobile pour consulter les données et visualiser les alertes.
- Stockage sécurisé et structuré des données.

## Architecture

Le projet est composé de quatre entités principales :

1. Application Android
    - Affiche les notifications push et permet la consultation des données.
2. Serveur MQTT
    - Reçoit les données des capteurs et les prévisions météo.
3. Serveur d’application
    - Stocke, traite les données, et génère des alertes. Fournit des pages Web pour la visualisation.
4. Serveur de notifications
    - Envoie des notifications push aux utilisateurs.

## Technologies Utilisées

- Backend :
    - MQTT Broker (Eclipse Mosquitto)
    - Python pour le traitement des données
    - SQLite ou autre base adaptée

- Frontend :
    - Application Web 
    - Application mobile Android native 

- Notifications :
    - Serveur ntfy ou équivalent pour les push notifications

- APIs :
    - Open-Meteo, wttr.in pour les prévisions météo

***

## Prérequis

Avant de commencer, assurez-vous d’avoir installé :

- Serveur MQTT : Eclipse Mosquitto ou autre
- Environnement de développement backend : Node.js ou Python
- Environnement frontend : Node.js avec un gestionnaire de packages comme npm/yarn
- API pour la météo : Accès aux endpoints d’Open-Meteo ou wttr.in

## Auteurs

ROCHAT Lise & ANDRIAMISAINA Davidra
