import os
import subprocess

def start_mqtt_broker(config_path="/home/lse/Documents/little-juice/backend/mqtt/mqtt-config.conf"):
    """
    Démarre le broker MQTT Mosquitto avec un fichier de configuration.
    """
    try:
        print(f"Démarrage de Mosquitto avec la configuration : {config_path}")
        subprocess.run(["mosquitto", "-c", config_path], check=True)
        print("Broker MQTT démarré avec succès.")
    except subprocess.CalledProcessError as e:
        print(f"Erreur lors du démarrage du broker : {e}")
    except FileNotFoundError:
        print("Mosquitto n'est pas installé ou introuvable dans PATH.")

if __name__ == "__main__":
    start_mqtt_broker()
