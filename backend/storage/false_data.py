import random
import time
import json
import paho.mqtt.client as mqtt
from datetime import datetime, timedelta

# Constants
BROKER = "localhost"  # MQTT broker address
PORT = 1883  # MQTT port
TOPIC = "storage/quantity"  # MQTT topic
RESTOCK_THRESHOLD = 1000  # Full capacity
MIN_DECREASE_RATE = 0  # Minimum amount to decrease in each cycle (can be 0)
MAX_DECREASE_RATE = 50  # Maximum amount to decrease in each cycle

def simulate_storage_level(current_quantity):
    """Simulates the fluctuation in storage with randomness in decrease and occasional restocking."""
    if current_quantity > 0:
        decrease_amount = random.randint(MIN_DECREASE_RATE, MAX_DECREASE_RATE)
        new_quantity = max(0, current_quantity - decrease_amount)
    else:
        new_quantity = 0

    if random.random() < 0.1:  # 10% chance to restock
        new_quantity = RESTOCK_THRESHOLD

    return new_quantity

def publish_storage_quantity(entries=100):
    """Publishes simulated storage data to MQTT."""
    storage_quantity = random.randint(500, 1000)  # Start with a random quantity

    client = mqtt.Client()
    client.connect(BROKER, PORT)

    for i in range(entries):
        storage_quantity = simulate_storage_level(storage_quantity)

        # Generate a future timestamp, incrementing by 1 hour
        hours_offset = i * 1  # Increment by 1 hour for each entry
        timestamp = datetime.now() + timedelta(hours=hours_offset)

        message = {
            "time": timestamp.isoformat(),
            "quantity": storage_quantity
        }
        
        # Publish the message to the MQTT topic
        client.publish(TOPIC, json.dumps(message))
        print(f"Published: {message}")

        # Short delay between messages (optional, reduce for faster testing)

if __name__ == "__main__":
    publish_storage_quantity(entries=100)  # Publish 100 simulated messages
