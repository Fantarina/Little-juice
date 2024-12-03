
# Diagramme de Flux - LITTLE JUICE

## Flux Principal
**Description** : Représentation des flux de données entre les composants du système.

```plaintext
+-------------------+    +-------------------+    +-------------------+
| Capteurs (Simulés)| -> | Serveur MQTT      | -> | Serveur d'App      |
+-------------------+    +-------------------+    +-------------------+
                                    |
                                    v
                          +-------------------+
                          | Base de Données   |
                          +-------------------+
```

## Flux Secondaire
**Description** : Notifications push pour alertes critiques.

```plaintext
Serveur d'App -> Serveur de Notifications -> Smartphones Android
```
