
# How-To : Utiliser Mosquitto

## Objectif
Publier et souscrire des messages avec Mosquitto.

## Étapes

### 1. Publier un message
```bash
mosquitto_pub -h localhost -t test/topic -m "Hello MQTT"
```

### 2. Souscrire à un topic
```bash
mosquitto_sub -h localhost -t test/topic
```

### 3. Utiliser `pubsub.py`
Ce script Python gère la publication et la souscription aux messages MQTT.

#### Lancer le script
1. Assurez-vous que `mqtt-config.json` contient les bons paramètres.
2. Exécutez le script :
   ```bash
   python pubsub.py
   ```

#### Tester la publication et la souscription
- Publiez automatiquement des messages sur les topics définis dans `mqtt-config.json`.
- Observez les messages reçus dans la console.

### Fichiers associés
- `pubsub.py` : Script Python pour gérer les messages MQTT.