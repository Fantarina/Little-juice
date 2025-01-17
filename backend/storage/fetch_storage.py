import random
import time
import json
import paho.mqtt.client as mqtt
from datetime import datetime

# Constants
DB_PATH = "weather_data.db"  # SQLite database file
BROKER = "localhost"  # MQTT broker address
PORT = 1883  # MQTT port
TOPIC = "storage/quantity"  # MQTT topic
RESTOCK_THRESHOLD = 1000  # Full capacity
MIN_DECREASE_RATE = 0  # Minimum amount to decrease in each cycle (can be 0)
MAX_DECREASE_RATE = 50  # Maximum amount to decrease in each cycle

def simulate_storage_level(current_quantity):
    """Simulates the fluctuation in storage with randomness in decrease and occasional restocking."""
    if current_quantity > 0:
        # Randomly decide whether to decrease or not (MIN_DECREASE_RATE could be 0)
        decrease_amount = random.randint(MIN_DECREASE_RATE, MAX_DECREASE_RATE)
        
        # If decrease_amount is 0, the quantity stays the same
        new_quantity = current_quantity - decrease_amount

        if new_quantity < 0:
            new_quantity = 0
    else:
        new_quantity = 0

    # Occasionally restock the storage back to full capacity
    if random.random() < 0.1:  # 10% chance to restock
        new_quantity = RESTOCK_THRESHOLD

    return new_quantity

def publish_storage_quantity():
    """Publishes the current storage quantity to MQTT."""
    # Start with a random quantity
    storage_quantity = random.randint(500, 1000)  # Starting with a random value between 500 and 1000

    client = mqtt.Client()
    client.connect(BROKER, PORT)

    while True:
        # Simulate a fluctuation
        storage_quantity = simulate_storage_level(storage_quantity)

        # Prepare the message with timestamp and current storage quantity
        message = {
            "time": datetime.now().isoformat(),
            "quantity": storage_quantity
        }

        # Publish the message to the "storage/quantity" topic
        client.publish(TOPIC, json.dumps(message))
        print(f"Published: {message}")

        # Wait for 30 minutes before sending the next update
        time.sleep(30 * 60)  # 30 minutes

if __name__ == "__main__":
    publish_storage_quantity()
