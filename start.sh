#!/bin/bash

# Start the MQTT broker setup (this may exit after setting up the broker)
echo "Starting MQTT broker setup..."
python3 ./backend/mqtt/broker_setup.py &

# Start the storage subscriber in the background
echo "Starting storage subscriber..."
python3 ./backend/mqtt/storage_subscriber.py &

# Start the weather subscriber in the background
echo "Starting weather subscriber..."
python3 ./backend/mqtt/weather_subscriber.py &

# Run the fetch_storage script in the background (this should keep running)
echo "Starting storage fetch..."
python3 ./backend/storage/fetch_storage.py &

# Run the fetch_weather script in the background (this should keep running)
echo "Starting weather fetch..."
python3 ./backend/weather/fetch_weather.py &

# Start the web application
echo "Starting flask app..."
python3 frontend/app.py &

# The script ends, allowing the background tasks to run indefinitely
echo "All tasks are now running in the background."
