import paho.mqtt.client as mqtt
import json

# Charger la configuration MQTT
CONFIG_PATH = "mqtt-config.json"
with open(CONFIG_PATH, "r") as f:
    config = json.load(f)

MQTT_BROKER = config["host"]
MQTT_PORT = config["port"]
PUBLISH_TOPICS = config["topics"]["publish"]
SUBSCRIBE_TOPICS = config["topics"]["subscribe"]

# Callback pour la réception des messages
def on_message(client, userdata, msg):
    print(f"Message reçu sur {msg.topic}: {msg.payload.decode()}")

# Configurer le client MQTT
client = mqtt.Client()

# Connecter au broker
client.connect(MQTT_BROKER, MQTT_PORT)

# S'abonner aux topics
for topic in SUBSCRIBE_TOPICS:
    client.subscribe(topic)

client.on_message = on_message

# Publier des messages sur les topics
def publish_messages():
    for topic in PUBLISH_TOPICS:
        payload = f"Message pour {topic}"
        client.publish(topic, payload)
        print(f"Message publié sur {topic}: {payload}")

# Lancer le client
if __name__ == "__main__":
    publish_messages()
    client.loop_forever()
