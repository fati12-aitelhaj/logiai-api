# Proposition de description de la pull request

## Atelier 6 Package LogiAI

Le projet déclare le package logiai, ajoute la commande logiai-predict et installe le package dans l’image de l’API. Le modèle reste fourni séparément.

## Vérifications

Les 18 tests locaux passent. Le wheel a été construit et installé dans un second environnement. La prédiction a été vérifiée avec LOGIAI_HOME.

La construction Docker et la vérification de la page web restent à effectuer sur une machine disposant d’un moteur Docker accessible.
