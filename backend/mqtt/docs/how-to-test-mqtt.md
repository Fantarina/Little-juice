
# How-To: Tester le Fonctionnement Complet de l'Environnement MQTT

## Objectif
Vérifier que le broker MQTT (Mosquitto) et les scripts Python fonctionnent correctement :
- Publication automatique sur les topics définis.
- Souscription et réception des messages sur les topics spécifiés.

## Pré-requis
1. Assurez-vous que **Mosquitto** est démarré avec la configuration appropriée (`mqtt-config.conf`).
2. Les fichiers suivants doivent être en place :
   - `mqtt-config.json` (configuration pour les scripts Python).
   - `pubsub.py` (script de publication et souscription).

## Étape 1 : Vérification de la Publication Automatique

1. **Dans un premier terminal (Terminal 1)** :
   - Laissez le broker Mosquitto en cours d'exécution avec votre configuration :
     ```bash
     mosquitto -c /home/rochat/Documents/Esiroi/challenge-dev/little-juice/backend/mqtt/mqtt-config.conf
     ```

2. **Dans un autre terminal (Terminal 2)** :
   - Exécutez le script `pubsub.py` :
     ```bash
     python3 /home/rochat/Documents/Esiroi/challenge-dev/little-juice/backend/mqtt/pubsub.py
     ```

3. **Résultat attendu dans Terminal 2** :
   - Vous devriez voir des messages indiquant que le script publie des messages, par exemple :
     ```
     Message publié sur sensor/data: Message automatique pour sensor/data
     ```


## Étape 2 : Vérification de la Souscription

1. **Dans un troisième terminal (Terminal 3)** :
   - Publiez un message sur le topic `alerts/notifications` :
     ```bash
     mosquitto_pub -h localhost -t alerts/notifications -m "Test notification"
     ```

2. **Résultat attendu dans Terminal 2** :
   - Le script `pubsub.py` doit afficher le message reçu :
     ```
     Message reçu sur alerts/notifications: Test notification
     ```

## Étape 3 : Scénarios de Test Supplémentaires

### Test 1 : Publication sur un topic non souscrit
1. Publiez un message sur un topic non souscrit, par exemple `random/topic` :
   ```bash
   mosquitto_pub -h localhost -t random/topic -m "Test random"
   ```
2. **Résultat attendu** :
   - Aucun message ne doit apparaître dans la sortie de `pubsub.py`.

### Test 2 : Souscription à plusieurs topics
1. **Modifiez `mqtt-config.json`** pour inclure plusieurs topics dans `subscribe` :
   ```json
   "subscribe": ["alerts/notifications", "sensor/data"]
   ```

2. Relancez le script `pubsub.py` :
   ```bash
   python3 /home/rochat/Documents/Esiroi/challenge-dev/little-juice/backend/mqtt/pubsub.py
   ```

3. Publiez un message sur `sensor/data` :
   ```bash
   mosquitto_pub -h localhost -t sensor/data -m "New sensor message"
   ```

4. **Résultat attendu** :
   - Le message apparaît dans la sortie de `pubsub.py` :
     ```
     Message reçu sur sensor/data: New sensor message
     ```

## Étape 4 : Résolution des problèmes
### Problème : Le message n'apparaît pas dans la sortie
- **Vérifiez que Mosquitto est en cours d'exécution** :
  ```bash
  sudo systemctl status mosquitto
  ```
- **Vérifiez les permissions** du fichier `mqtt-config.json` et assurez-vous qu'il est correctement configuré.
- Relancez le script avec des logs supplémentaires pour déboguer.

## Résultats
Une fois les tests validés :
- Les messages publiés sur `sensor/data` sont affichés dans le terminal souscripteur.
- Les messages envoyés sur `alerts/notifications` sont reçus correctement.
- Aucun message sur un topic non souscrit n'apparaît.

Vous pouvez considérer que votre environnement MQTT est fonctionnel.
