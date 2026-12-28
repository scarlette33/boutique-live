"""Fabrique un samedi fictif. Aucune donnee reelle, aucune vraie enseigne."""

import random

OUVERTURE, FERMETURE = 11, 19  # la derniere heure commence a 18 h

# Affluence type d'un samedi, heure par heure (1.0 = moyenne)
AFFLUENCE = {11: 0.5, 12: 0.7, 13: 0.8, 14: 1.1, 15: 1.4, 16: 1.5, 17: 1.2, 18: 0.8}

BOUTIQUES = [
    {"id": "canal", "nom": "Maison Orsel, Canal", "objectif": 3200,
     "entrees_heure": 24, "transformation": 0.10, "panier": 165, "indice": 1.6,
     "chute_a": 14},  # le scenario : tout va bien le matin, puis ca decroche
    {"id": "opera", "nom": "Maison Orsel, Opéra", "objectif": 4200,
     "entrees_heure": 30, "transformation": 0.11, "panier": 170, "indice": 1.7,
     "chute_a": None},
    {"id": "lyon", "nom": "Maison Orsel, Lyon", "objectif": 2400,
     "entrees_heure": 18, "transformation": 0.12, "panier": 145, "indice": 1.1,
     "chute_a": None},
]


def simuler_journee(boutique):
    """Meme boutique = meme journee : pratique pour rejouer une panne a l'identique."""
    hasard = random.Random(boutique["id"])
    journee = []
    reste = 0.0
    for heure in range(OUVERTURE, FERMETURE):
        entrees = round(boutique["entrees_heure"] * AFFLUENCE[heure] * hasard.uniform(0.9, 1.1))
        taux = boutique["transformation"]
        if boutique["chute_a"] and heure >= boutique["chute_a"]:
            taux *= 0.2
        # On garde les fractions de vente pour l'heure suivante
        reste += entrees * taux
        ventes = int(reste)
        reste -= ventes
        articles = sum(1 + (hasard.random() < boutique["indice"] - 1) for _ in range(ventes))
        ca = sum(round(boutique["panier"] * hasard.uniform(0.7, 1.4)) for _ in range(ventes))
        journee.append({"heure": heure, "entrees": entrees, "ventes": ventes,
                        "articles": articles, "ca": ca})
    return journee


def part_attendue(heure):
    """Part de la journee normalement realisee a la fin de l'heure indiquee."""
    faites = sum(v for h, v in AFFLUENCE.items() if h <= heure)
    return faites / sum(AFFLUENCE.values())
