
# Intégration de Notifications avec Ntfy

Pour recevoir des notifications on utilise **ntfy**. Les notifications permettent d’être alerté sur l'application mobile lorsque des événements critiques se produisent, ici une baisse de stock ou une température élevée.

## **1. Envoi des Notifications**
Les notifications sont envoyées via des requêtes HTTP à un serveur ntfy (à `https://ntfy.sh`).

### **2.1 Tester une notification avec `curl`**
Vous pouvez tester rapidement les notifications avec une commande `curl` depuis le terminal.

- **Notification de stock :**
  ```bash
  curl -d "Stock level is critically low! Only 50 units left." https://ntfy.sh/storage_alerts -H "Title: Stock Alert"
  ```

- **Notification météo :**
  ```bash
  curl -d "Temperature alert: 35°C recorded!" https://ntfy.sh/weather_updates -H "Title: Heat Warning"
  ```
