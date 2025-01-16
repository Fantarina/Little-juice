
# Intégration de Notifications avec Ntfy

Pour recevoir des notifications on utilise **ntfy**. Les notifications permettent d’être alerté sur l'application mobile lorsque des événements critiques se produisent, ici une baisse de stock ou une température élevée.


### **Integration des notifications dans le code Python**
Les scripts Python du projet utilisent une fonction pour envoyer des notifications lorsque des seuils critiques sont atteints.


**Notification de stock dans `fetch_storage.py` :**

```python
def check_storage_and_notify(quantity):
    if quantity < 100:
        send_ntfy_notification(
            topic="storage_alerts",
            message=f"Stock level critical: only {quantity} units left!",
            title="Stock Alert"
        )
```

**Notification météo dans `fetch_weather.py` :**

```python
def check_weather_and_notify(temp):
    if temp > 30:
        send_ntfy_notification(
            topic="weather_updates",
            message=f"Temperature alert: {temp}°C recorded!",
            title="Heat Alert"
        )
```

## **4. Capture d’écran**


- **Notification de stock :**
  ![Exemple de notification de stock](chemin/vers/image_stock.png)

- **Notification météo :**
  ![Exemple de notification météo](chemin/vers/image_weather.png)


