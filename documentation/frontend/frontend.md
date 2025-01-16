# Documentation du Dashboard Little Juice

Ce document fournit une description des pages du frontend **Little Juice**.


## URL de base
Le dashboard est accessible à l'adresse suivante : [http://127.0.0.1:5000](http://127.0.0.1:5000).

---

## Pages du Dashboard

### 1. **Page d'accueil**
**URL** : `/`

**Contenu** :
- Dernier relevé de stock.
- Dernier relevé de température.
- Graphique combiné :
  - Stock représenté sous forme d'histogramme.
  - Température représentée sous forme de courbe.

![Capture d'écran de la page d'accueil](./img/Capture%20d’écran%20du%202025-01-16%2002-37-41.png)

---

### 2. **Page Stock**
**URL** : `/stock`

**Contenu** :
- Tableau listant l'historique des données de stock (date et quantité).
- Graphique représentant l'évolution du stock dans le temps.

![Capture d'écran de la page Stock](./img/Capture%20d’écran%20du%202025-01-16%2002-37-49.png)

---

### 3. **Page Température**
**URL** : `/temperature`

**Contenu** :
- Tableau listant l'historique des données météorologiques (date et température).
- Graphique représentant l'évolution des températures dans le temps.

![Capture d'écran de la page Température](./img/Capture%20d’écran%20du%202025-01-16%2002-37-54.png)

---

## Notes
- Les données affichées sont mises à jour en temps réel grâce à l'intégration MQTT et les bases de données SQLite.
- Le menu fixe sur la gauche permet une navigation intuitive entre les différentes pages.
- Les graphiques interactifs sont générés avec la bibliothèque **Chart.js**.

## Lancement du Dashboard
Pour démarrer l'application, exécutez la commande suivante dans le terminal :
```bash
python app.py
