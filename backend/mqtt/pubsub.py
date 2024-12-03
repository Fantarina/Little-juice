import paho.mqtt.client as mqtt
import json
import time

# Charger la configuration MQTT
CONFIG_PATH = "mqtt-config.json"
with open("mqtt-config.json", "r") as config_file:
    config = json.load(config_file)

MQTT_BROKER = config["host"]
MQTT_PORT = config["port"]
PUBLISH_TOPICS = config["topics"]["publish"]
SUBSCRIBE_TOPICS = config["topics"]["subscribe"]

# Callback pour la réception des messages
def on_message(client, userdata, msg):
    print(f"Message reçu sur {msg.topic}: {msg.payload.decode()}")

# Configurer le client MQTT
client = mqtt.Client()

def connect_to_broker():
    """
    Connecte le client au broker MQTT.
    """
    try:
        client.connect(MQTT_BROKER, MQTT_PORT)
        print(f"Connecté au broker MQTT : {MQTT_BROKER}:{MQTT_PORT}")
    except Exception as e:
        print(f"Erreur lors de la connexion au broker MQTT : {e}")

# Souscription aux topics
def subscribe_to_topics():
    """
    Souscrit aux topics définis dans la configuration.
    """
    for topic in SUBSCRIBE_TOPICS:
        client.subscribe(topic)
        print(f"Abonné au topic : {topic}")
    client.on_message = on_message

# Publication sur les topics
def publish_messages():
    """
    Publie des messages sur les topics définis dans la configuration.
    """
    for topic in PUBLISH_TOPICS:
        message = f"Message automatique pour {topic}"
        client.publish(topic, message)
        print(f"Message publié sur {topic}: {message}")
        time.sleep(1)  # Simule un délai entre les publications

if __name__ == "__main__":
    connect_to_broker()
    subscribe_to_topics()
    print("Client MQTT prêt. En attente des messages...")
    
    # Lancer la boucle pour recevoir les messages
    client.loop_start()
    
    # Simuler la publication de messages
    publish_messages()
    
    # Permet au client de rester actif
    time.sleep(5)
    client.loop_stop()
    print("Terminé.")
