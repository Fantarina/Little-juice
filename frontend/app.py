from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

# Paths to the database files
DB_STORAGE = "/home/lse/Documents/little-juice/backend/mqtt/storage_data.db"
DB_WEATHER = "/home/lse/Documents/little-juice/backend/mqtt/weather_data.db"


@app.route('/')
def home():
    """Page d'accueil affichant les dernières données et le graphe combiné."""
    try:
        # Dernières données
        conn = sqlite3.connect(DB_STORAGE)
        cursor = conn.cursor()
        cursor.execute("SELECT time, quantity FROM storage ORDER BY time DESC LIMIT 1")
        latest_stock = cursor.fetchone()
        cursor.execute("SELECT time, quantity FROM storage")
        all_stock = cursor.fetchall()
        conn.close()

        conn = sqlite3.connect(DB_WEATHER)
        cursor = conn.cursor()
        cursor.execute("SELECT time, temperature FROM weather ORDER BY time DESC LIMIT 1")
        latest_weather = cursor.fetchone()
        cursor.execute("SELECT time, temperature FROM weather")
        all_weather = cursor.fetchall()
        conn.close()
    except sqlite3.OperationalError:
        latest_stock = None
        latest_weather = None
        all_stock = []
        all_weather = []

    return render_template("index.html", stock=latest_stock, weather=latest_weather, stock_data=all_stock, weather_data=all_weather)


@app.route('/stock')
def stock():
    """Stock page with a table and graph of stock levels."""
    conn = sqlite3.connect(DB_STORAGE)
    cursor = conn.cursor()
    cursor.execute("SELECT time, quantity FROM storage")
    data = cursor.fetchall()
    conn.close()

    return render_template("stock.html", data=data)


@app.route('/temperature')
def temperature():
    """Temperature page with a table and graph of temperatures."""
    conn = sqlite3.connect(DB_WEATHER)
    cursor = conn.cursor()
    cursor.execute("SELECT time, temperature FROM weather")
    data = cursor.fetchall()
    conn.close()

    return render_template("temperature.html", data=data)


if __name__ == "__main__":
    app.run(debug=True)
