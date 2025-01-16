import sqlite3
import paho.mqtt.client as mqtt
import json
import requests  # For sending Ntfy notifications
from datetime import datetime

# Constants
DB_PATH = "storage_data.db"  # SQLite database file
BROKER = "localhost"  # MQTT broker address
TOPIC = "storage/quantity"
STOCK_THRESHOLD = 0.3  # 30% of total capacity (1000) -> 300 units
NTFY_SERVER = "https://ntfy.sh"
NTFY_TOPIC = "storage_alerts"
NTFY_TITLE = "Stock Alert"

def setup_database():
    """Creates the SQLite database and storage table if not exists."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS storage (
            time TEXT PRIMARY KEY,
            quantity REAL
        )
    """)
    conn.commit()
    conn.close()

def save_to_database(entry):
    """Saves a single stock entry to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT OR IGNORE INTO storage (time, quantity) 
            VALUES (?, ?)
        """, (entry["time"], entry["quantity"]))
        conn.commit()
    except Exception as e:
        print(f"Error saving to database: {e}")
    finally:
        conn.close()

def send_ntfy_notification(message):
    """Sends a notification using Ntfy."""
    try:
        requests.post(
            f"{NTFY_SERVER}/{NTFY_TOPIC}",
            data=message,
            headers={"Title": NTFY_TITLE}
        )
        print(f"Ntfy notification sent: {message}")
    except Exception as e:
        print(f"Error sending Ntfy notification: {e}")

def check_stock_level(quantity):
    """Checks if the stock level is below the threshold and sends a notification."""
    if quantity < (STOCK_THRESHOLD * 1000):  # 30% of total capacity (1000)
        alert_message = f"ALERT! Stock level is critically low: {quantity} units"
        print(alert_message)
        send_ntfy_notification(alert_message)

def handle_message(message):
    """Processes incoming MQTT messages."""
    try:
        entry = json.loads(message.payload.decode())
        print(f"Received: {entry}")

        # Save the entry to the database
        save_to_database(entry)

        # Check if the stock level is below the threshold
        check_stock_level(entry["quantity"])

    except Exception as e:
        print(f"Error processing message: {e}")

def on_message(client, userdata, message):
    """Callback for incoming MQTT messages."""
    handle_message(message)

def main():
    setup_database()

    client = mqtt.Client()
    client.on_message = on_message
    client.connect(BROKER)

    # Subscribe to the "storage/quantity" topic
    client.subscribe(TOPIC)

    print("Listening for stock updates...")
    client.loop_forever()

if __name__ == "__main__":
    main()
