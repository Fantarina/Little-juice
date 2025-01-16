import requests
import paho.mqtt.client as mqtt
import json
import time

# Constants
URL = "https://api.open-meteo.com/v1/forecast?latitude=-21.341515&longitude=55.489028&hourly=temperature_2m"
BROKER = "localhost"  # MQTT broker address
TOPIC = "weather/temperature"
DELAY = 3600  # 1 hour in seconds
NTFY_SERVER = "https://ntfy.sh"
NTFY_TOPIC = "weather_updates"  # Sujet pour les notifications météo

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

def fetch_weather_data():
    """Fetches weather data from the Open-Meteo API."""
    try:
        response = requests.get(URL)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching weather data: {e}")
        return None

def parse_weather_data(weather_data):
    """Parses hourly weather data into a list of {time, temperature} pairs."""
    try:
        hourly_data = weather_data.get("hourly", {})
        times = hourly_data.get("time", [])
        temperatures = hourly_data.get("temperature_2m", [])
        
        if not times or not temperatures:
            print("Error: Missing 'time' or 'temperature_2m' in weather data.")
            return []
        
        return [{"time": t, "temperature": temp} for t, temp in zip(times, temperatures)]
    except Exception as e:
        print(f"Error parsing weather data: {e}")
        return []

def check_weather_and_notify(temp):
    """Vérifie si la température dépasse un seuil et envoie une notification."""
    if temp > 30:
        send_ntfy_notification(
            topic=NTFY_TOPIC,
            message=f"Temperature alert: {temp}°C recorded!",
            title="Heat Alert"
        )

def publish_weather_data(client, data):
    """Publishes weather data to the MQTT topic."""
    for entry in data:
        temperature = entry["temperature"]
        check_weather_and_notify(temperature)  # Vérification et notification
        message = json.dumps(entry)
        client.publish(TOPIC, message)
        print(f"Published: {message}")

def main():
    client = mqtt.Client(protocol=mqtt.MQTTv311)
    client.connect(BROKER)

    while True:
        print("Fetching weather data...")
        weather_data = fetch_weather_data()
        if weather_data:
            parsed_data = parse_weather_data(weather_data)
            if parsed_data:
                publish_weather_data(client, parsed_data)
            else:
                print("No data to process.")
        else:
            print("Failed to fetch weather data.")
        
        print(f"Waiting for {DELAY // 60} minutes before the next fetch...")
        time.sleep(DELAY)

if __name__ == "__main__":
    main()
