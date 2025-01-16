import requests

# Configuration de ntfy
NTFY_SERVER = "https://ntfy.sh"  

def send_ntfy_notification(topic, message, title="Notification"):
    """
    Envoie une notification à un sujet ntfy.
    :param topic: Sujet (ex. 'storage_alerts' ou 'weather_updates').
    :param message: Contenu de la notification.
    :param title: Titre de la notification.
    """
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
