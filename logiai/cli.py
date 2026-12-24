"""Prédit le risque de retard à partir d'un fichier JSON."""
import argparse
import json
import sys
from pathlib import Path

from logiai.config import ALERT_THRESHOLD
from logiai.predict import Predictor


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="logiai-predict")
    parser.add_argument("fichier", help="fichier JSON d'une livraison")
    args = parser.parse_args(argv)
    chemin = Path(args.fichier)
    if not chemin.exists():
        print(f"Fichier introuvable : {chemin}", file=sys.stderr)
        return 1
    try:
        livraison = json.loads(chemin.read_text(encoding="utf-8"))
        resultat = Predictor().predict(livraison)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Prédiction impossible : {exc}", file=sys.stderr)
        return 1
    proba = resultat["probabilite_retard"]
    seuil = resultat.get("seuil", ALERT_THRESHOLD)
    etat = "ALERTE" if resultat.get("alerte", proba >= seuil) else "NORMAL"
    print(f"Probabilité de retard : {round(proba * 100)} % ({etat})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
