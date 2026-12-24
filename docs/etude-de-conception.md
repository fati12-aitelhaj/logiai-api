# Étude de conception LogiAI

## Besoin

## Données

## Modèle et métriques

## Critères d’acceptation

## Cycle de vie

## Architecture

```text
Entraînement local
  data/livraisons.csv → logiai.train → models/model.joblib
                                          + model_info.json

Utilisation locale
  livraison.json → logiai-predict → package logiai → models/

Docker Compose
  Navigateur → port 8080 → conteneur Nginx (page web)
                               │ POST /v1/predict
                               ▼
                        conteneur API FastAPI
                               │
                        package logiai installé
                               │
                        /app/models/ et /app/data/
```

Le wheel contient le code Python. Le modèle et les données sont fournis à côté. Dans le conteneur, LOGIAI_HOME désigne /app. La commande locale utilise le dossier courant ou la valeur de LOGIAI_HOME.

## Choix technologiques

## Risques et éthique

## Limites
