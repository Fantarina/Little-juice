import requests
import paho.mqtt.client as mqtt
import json
import time

# Constants
URL = "https://api.open-meteo.com/v1/forecast?latitude=-21.341515&longitude=55.489028&hourly=temperature_2m"
BROKER = "localhost"  # MQTT broker address
TOPIC = "weather/temperature"
DELAY = 3600  # 1 hour in seconds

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
        times = weather_data["hourly"]["time"]
        temperatures = weather_data["hourly"]["temperature_2m"]
        return [{"time": t, "temperature": temp} for t, temp in zip(times, temperatures)]
    except KeyError as e:
        print(f"Error parsing weather data: {e}")
        return []

def publish_weather_data(client, data):
    """Publishes weather data to the MQTT topic."""
    for entry in data:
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
        
        # Wait for 1 hour
        print(f"Waiting for {DELAY // 60} minutes before the next fetch...")
        time.sleep(DELAY)

if __name__ == "__main__":
    main()
