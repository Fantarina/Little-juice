
# How-To : Installer Mosquitto

## Objectif
Installer le broker MQTT (Mosquitto) pour une utilisation locale ou en production.

## Étapes

### 1. Installation
#### Linux (Ubuntu/Debian)
1. Mettez à jour vos paquets :
   ```bash
   sudo apt update
   ```
2. Installez Mosquitto et ses clients :
   ```bash
   sudo apt install mosquitto mosquitto-clients
   ```
3. Vérifiez que Mosquitto est en cours d’exécution :
   ```bash
   sudo systemctl status mosquitto
   ```

#### Windows/macOS
1. Téléchargez le binaire depuis le [site officiel de Mosquitto](https://mosquitto.org/download/).
2. Suivez les instructions d’installation fournies.

### Fichiers associés
- `mqtt-config.conf` : Configuration native de Mosquitto.
- `broker_setup.py` : Script Python pour démarrer Mosquitto.