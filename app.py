"""Le serveur web. Lancer avec : python3 app.py"""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from kpis import calculer_kpis, trouver_alertes
from simulateur import BOUTIQUES, FERMETURE, OUVERTURE, part_attendue, simuler_journee

PAGE = Path(__file__).parent / "index.html"


def etat_boutiques(heure):
    """Situation de chaque boutique a la fin de l'heure demandee."""
    resultat = []
    for boutique in BOUTIQUES:
        heures = [h for h in simuler_journee(boutique) if h["heure"] <= heure]
        kpis = calculer_kpis(heures, boutique["objectif"], part_attendue(heure))
        resultat.append({
            "nom": boutique["nom"],
            "objectif": boutique["objectif"],
            "kpis": kpis,
            "alertes": trouver_alertes(heures, kpis, boutique["transformation"]),
            "heures": heures,
        })
    return resultat


class Serveur(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            self.repondre(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        elif url.path == "/sante":
            # Adresse appelee par l'hebergeur pour savoir si l'appli est vivante
            self.repondre_json(200, {"statut": "ok"})
        elif url.path == "/api/boutiques":
            try:
                heure = int(parse_qs(url.query).get("heure", ["15"])[0])
            except ValueError:
                heure = -1
            if OUVERTURE <= heure < FERMETURE:
                self.repondre_json(200, etat_boutiques(heure))
            else:
                self.repondre_json(400, {"erreur": f"heure entre {OUVERTURE} et {FERMETURE - 1}"})
        else:
            self.repondre_json(404, {"erreur": "page inconnue"})

    def repondre_json(self, code, donnees):
        self.repondre(code, json.dumps(donnees, ensure_ascii=False).encode(),
                      "application/json; charset=utf-8")

    def repondre(self, code, contenu, type_contenu):
        self.send_response(code)
        self.send_header("Content-Type", type_contenu)
        self.send_header("Content-Length", str(len(contenu)))
        self.end_headers()
        self.wfile.write(contenu)


if __name__ == "__main__":
    # L'hebergeur impose son port : on le lit dans l'environnement
    hote = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    print(f"Boutique Live : http://localhost:{port}  (Ctrl+C pour arrêter)", flush=True)
    try:
        ThreadingHTTPServer((hote, port), Serveur).serve_forever()
    except KeyboardInterrupt:
        print("\nServeur arrêté.")
