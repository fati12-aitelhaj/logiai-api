# Atelier 6 Package LogiAI

Ce projet prédit le risque de retard d’une livraison. Le modèle fourni a été entraîné sur des données synthétiques. Le package Python, le modèle et les données sont séparés.

## Installation locale

Dans un terminal à la racine du projet. Python 3.14 est utilisé pour les versions figées dans requirements.txt et pour le modèle fourni.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e ".[api,dev]"
python -m pytest
logiai-predict livraison.json
```

Pour régénérer les données et le modèle, exécuter `python -m logiai.dataset` puis `python -m logiai.train`.
Pour utiliser le modèle depuis un autre dossier, définir `LOGIAI_HOME` avec le chemin absolu de la racine du projet.

## Construction du wheel

```powershell
python -m build
python -m zipfile -l dist/logiai-0.1.0-py3-none-any.whl
```

Installer le wheel avec `python -m pip install <chemin-du-wheel>`. Fournir aussi le dossier models et définir LOGIAI_HOME si le répertoire courant diffère de la racine.

## Exécution avec Docker

```powershell
docker compose up -d --build
docker compose ps
docker compose exec api python -c "import logiai; print(logiai.__file__)"
docker compose exec api ls /app
```

Ouvrir http://localhost:8080 pour utiliser la page web. Arrêter les conteneurs avec `docker compose down`.

## Documents

Les observations figurent dans COMPTE_RENDU.md. Les décisions et le schéma figurent dans docs/.
