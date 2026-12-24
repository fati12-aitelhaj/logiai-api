# Compte rendu de l’atelier 6

## Étape 1 Import avant installation

Depuis la racine du projet, Python trouve le dossier local logiai. Depuis son dossier parent, l’import échoue avec `ModuleNotFoundError: No module named 'logiai'` lorsque le package n’est pas installé.

Pour utiliser LogiAI, mon collègue doit installer le package et fournir le modèle dans le dossier models de la racine du projet, ou indiquer cette racine avec LOGIAI_HOME.

Après installation en mode éditable, l’import depuis le dossier parent fonctionne.

## Étape 4 Commande et pluie de 500 mm

Avec livraison.json, la commande affiche `Probabilité de retard : 73 % (ALERTE)`.

Avec livraison_pluie_500.json, elle affiche `Probabilité de retard : 100 % (ALERTE)`. La commande transmet les valeurs au modèle sans appliquer les bornes du schéma de l’API. Le modèle extrapole alors au-delà des valeurs observées à l’entraînement. Ce résultat est peu fiable.

L’API renvoie HTTP 422 pour ce même fichier. Le schéma impose une pluie comprise entre 0 et 100 mm. La réponse identifie le champ pluie_mm et sa borne supérieure.

## Étape 5 Distribution du wheel

Le wheel contient logiai/ et les métadonnées de distribution. Il ne contient ni models/, ni data/, ni tests/, ni .env.

Dans un second environnement avec les bibliothèques scientifiques déjà disponibles, le lancement sans LOGIAI_HOME a échoué avec `Prédiction impossible : [Errno 2] No such file or directory: '…\\models\\model.joblib'`. Le chemin est celui du dossier courant de cet environnement.

Après définition de LOGIAI_HOME vers la racine du projet, la commande a affiché `Probabilité de retard : 73 % (ALERTE)`.

## Étape 6 Conteneur

Le Dockerfile installe le package depuis /tmp/build, puis supprime ce répertoire. Le chemin attendu dans l’image est `/usr/local/lib/python3.14/site-packages/logiai/__init__.py`. Le répertoire /app doit contenir data et models.

La connexion au moteur Docker a été refusée sur cette machine. La construction, le chemin réel dans le conteneur et la page sur le port 8080 restent à vérifier avec Docker Compose. L’API de départ ne comporte pas de contrôle par clé, donc le résultat HTTP 401 indiqué dans la fiche n’a pas été reproduit.

## Vérifications locales

Les 18 tests passent avec l’installation éditable et le modèle généré. La construction du wheel et son installation dans un second environnement ont réussi. Les données et le modèle sont synthétiques.

Le dépôt Git distant et le coéquipier chargé de la revue ne sont pas disponibles dans cet espace. La pull request, la fusion et le tag restent à réaliser dans le dépôt de l’atelier.

## Ticket de sortie

Docker fournit un environnement d’exécution avec ses dépendances et ses services. Le package Python distribue le code et déclare ses dépendances.

Pour développer, utiliser `pip install -e .` afin que les modifications du code soient prises en compte. Pour livrer, construire et installer le wheel.

Le modèle et les données restent hors du wheel. Fournir le modèle et ses métadonnées séparément, puis indiquer leur emplacement avec LOGIAI_HOME. Les données sont utiles pour réentraîner le modèle.

Point à approfondir proposé pour le ticket individuel — comment versionner ensemble le modèle et le code lors d’une livraison.
