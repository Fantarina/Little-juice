@echo off
REM Start the MQTT broker setup
echo Starting MQTT broker setup...
start "" python ./backend/mqtt/broker_setup.py

REM Start the storage subscriber in the background
echo Starting storage subscriber...
start "" python ./backend/mqtt/storage_subscriber.py

REM Start the weather subscriber in the background
echo Starting weather subscriber...
start "" python ./backend/mqtt/weather_subscriber.py

REM Run the fetch_storage script in the background
echo Starting storage fetch...
start "" python ./backend/storage/fetch_storage.py

REM Run the fetch_weather script in the background
echo Starting weather fetch...
start "" python ./backend/weather/fetch_weather.py

REM Start the web application
echo Starting flask app...
start "" python frontend/app.py

REM Notify that all tasks are running
echo All tasks are now running in the background.
pause
