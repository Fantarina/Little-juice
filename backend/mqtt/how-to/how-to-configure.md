
# How-To : Configurer Mosquitto

## Objectif
Configurer le broker MQTT (Mosquitto) pour répondre aux besoins spécifiques.

## Étapes

### 1. Créez un fichier de configuration
Fichier : `mqtt-config.conf`
```conf
listener 1883
allow_anonymous true
log_type all
log_dest file /var/log/mosquitto/mosquitto.log
```

### 2. Lancez Mosquitto avec le fichier de configuration
```bash
mosquitto -c /chemin/vers/mqtt-config.conf
```

### Fichiers associés
- `mqtt-config.json` : Contient les paramètres pour les scripts Python (ex. `pubsub.py`).