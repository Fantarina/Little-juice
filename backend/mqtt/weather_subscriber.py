import sqlite3
import paho.mqtt.client as mqtt
import json
import requests
from datetime import datetime

# Constants
DB_PATH = "weather_data.db"  # SQLite database file
CONFIG_FILE = "./mqtt-config.json"  # MQTT configuration file
NTFY_SERVER = "https://ntfy.sh"  # Ntfy server URL
NTFY_TOPIC = "weather_updates"  # Topic for weather notifications

def send_ntfy_notification(topic, message, title="Notification"):
    """Envoie une notification à ntfy."""
    url = f"{NTFY_SERVER}/{topic}"
    headers = {
        "Title": title,
        "Priority": "high"
    }
    response = requests.post(url, data=message, headers=headers)
    if response.status_code == 200:
        print(f"Notification envoyée au topic {topic}")
    else:
        print(f"Erreur lors de l'envoi : {response.status_code} - {response.text}")


def load_config():
    """Loads MQTT configuration from the JSON file."""
    try:
        with open(CONFIG_FILE, "r") as file:
            return json.load(file)
    except Exception as e:
        print(f"Error loading configuration: {e}")
        return None

def setup_database():
    """Creates the SQLite database and weather table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather (
            time TEXT PRIMARY KEY,
            temperature REAL
        )
    """)
    conn.commit()
    conn.close()

def save_to_database(entry):
    """Saves a single weather entry to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT OR IGNORE INTO weather (time, temperature) 
            VALUES (?, ?)
        """, (entry["time"], entry["temperature"]))
        conn.commit()
    except Exception as e:
        print(f"Error saving to database: {e}")
    finally:
        conn.close()

def get_last_temperature(current_time):
    """
    Retrieves the last stored temperature for the given timestamp and 
    checks if the difference is significant.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        # Get the last recorded temperature for the same time of day
        cursor.execute("""
            SELECT temperature FROM weather WHERE time = ?
        """, (current_time,))
        result = cursor.fetchone()
        return result[0] if result else None
    except Exception as e:
        print(f"Error fetching last temperature: {e}")
        return None
    finally:
        conn.close()

def handle_message(message):
    """Processes incoming MQTT messages."""
    try:
        entry = json.loads(message.payload.decode())
        print(f"Received: {entry}")

        # Parse the time to check if it falls within the alert window (8 AM - 10 PM)
        current_time = datetime.fromisoformat(entry["time"])
        if 8 <= current_time.hour <= 22:
            last_temp = get_last_temperature(entry["time"])
            if last_temp is not None:
                temp_diff = abs(entry["temperature"] - last_temp)
                if temp_diff >= 3:
                    #### GESTION DES ALERTES ICI REMPLACER LE PRINT ####
                    send_ntfy_notification(
                        topic=NTFY_TOPIC,
                        message=f"Temperature alert: predication variation by more than 3°C!",
                        title="Forecast change"
                    )
        
        
        # Save the entry to the database
        save_to_database(entry)
    except Exception as e:
        print(f"Error processing message: {e}")

def on_message(client, userdata, message):
    """Callback for incoming MQTT messages."""
    handle_message(message)

def main():
    config = load_config()
    if not config:
        print("Failed to load configuration. Exiting...")
        return

    broker = config.get("broker", "localhost")
    topic = config.get("topic", "weather/temperature")

    setup_database()

    client = mqtt.Client(protocol=mqtt.MQTTv311)
    client.on_message = on_message
    client.connect(broker)
    client.subscribe(topic)

    print(f"Listening for weather updates on topic '{topic}' at broker '{broker}'...")
    client.loop_forever()

if __name__ == "__main__":
    main()
