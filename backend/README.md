# Milestone 2: Développement des composants backend - LITTLE JUICE

## Structure du projet backend 

```plaintext
backend/
├── mqtt/
│   ├── broker_setup.py        # Script Python pour gérer le broker
│   ├── pubsub.py              # Script Python pour publier/souscrire
│   ├── mqtt-config.conf       # Configuration native Mosquitto
│   ├── mqtt-config.json       # Configuration spécifique à l'application
│   └── docs/
│       └── mqtt-installation.md # Documentation associée
├── weather/
│   ├── fetch_weather.py
│   └── docs/
│       └── weather-api.md
├── storage/
│   ├── database.py
│   └── docs/
│       └── data-storage.md
├── processing/
│   ├── process_data.py
│   └── docs/
│       └── data-processing.md
└── tests/
    ├── test_mqtt.py
    ├── test_weather.py
    ├── test_storage.py
    └── test_processing.py
```