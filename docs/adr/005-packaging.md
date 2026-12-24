# ADR 005 Distribution de LogiAI

Statut : retenu.
Nous distribuons le code sous forme de wheel Python.
Le pyproject.toml utilise des bornes minimales avec >=.
Ces bornes laissent le collègue résoudre des versions compatibles.
Des versions figées partout limiteraient cette liberté.
Les requirements.txt utilisent == pour reproduire l’environnement choisi.
Des bornes seules rendraient les reconstructions moins prévisibles.
Le modèle reste dans models/ et évolue séparément du code.
Le mettre dans le wheel imposerait une nouvelle distribution à chaque entraînement.
