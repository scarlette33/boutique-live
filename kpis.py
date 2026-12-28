"""Le coeur metier : calcul des KPIs et regles terrain.

C'est le fichier a savoir expliquer en entretien.
"""

# --- Seuils : a ajuster avec ton experience de boutique ---
SEUIL_CHUTE = 0.6            # alerte si la transformation recente passe sous 60 % de la cible
ENTREES_MINIMUM = 15         # en dessous, trop peu de visiteurs pour conclure
SEUIL_INDICE_VENTE = 1.3     # articles par vente
VENTES_MINIMUM = 5           # en dessous, l'indice de vente ne veut rien dire
SEUIL_RETARD = 0.8           # alerte si moins de 80 % du CA attendu a cette heure


def diviser(a, b):
    """Division qui renvoie None quand elle n'a pas de sens (ex. zero visiteur)."""
    return a / b if b else None


def calculer_kpis(heures, objectif_jour, part_attendue):
    """heures : liste de {'heure', 'entrees', 'ventes', 'articles', 'ca'}.

    part_attendue : part du CA de la journee normalement faite a cette heure (0 a 1).
    """
    entrees = sum(h["entrees"] for h in heures)
    ventes = sum(h["ventes"] for h in heures)
    articles = sum(h["articles"] for h in heures)
    ca = sum(h["ca"] for h in heures)
    return {
        "entrees": entrees,
        "ventes": ventes,
        "ca": ca,
        "transformation": diviser(ventes, entrees),
        "panier_moyen": diviser(ca, ventes),
        "indice_vente": diviser(articles, ventes),
        "ca_par_visiteur": diviser(ca, entrees),
        "avancement": diviser(ca, objectif_jour * part_attendue),
    }


def trouver_alertes(heures, kpis, cible_transformation):
    """Compare les chiffres aux seuils et renvoie des conseils concrets."""
    alertes = []

    # On regarde les 2 dernieres heures : le cumul du matin cacherait la chute.
    recentes = heures[-2:]
    entrees = sum(h["entrees"] for h in recentes)
    ventes = sum(h["ventes"] for h in recentes)
    if entrees >= ENTREES_MINIMUM and ventes / entrees < cible_transformation * SEUIL_CHUTE:
        alertes.append({
            "titre": "La transformation chute",
            "constat": f"{ventes} vente(s) pour {entrees} entrées sur les 2 dernières heures.",
            "conseil": "Installe la personne en cabine avec sa sélection et pendant qu'elle se change trouve lui 3 nouvelles options similaire.",
        })

    if kpis["ventes"] >= VENTES_MINIMUM and kpis["indice_vente"] < SEUIL_INDICE_VENTE:
        alertes.append({
            "titre": "Peu de ventes complémentaires",
            "constat": f"{kpis['indice_vente']:.1f} article par vente.".replace(".", ",", 1),
            "conseil": "Propose une silhouette complète dès la cabine, pas à la caisse.",
        })

    if kpis["avancement"] is not None and kpis["avancement"] < SEUIL_RETARD:
        alertes.append({
            "titre": "Retard sur l'objectif",
            "constat": f"{kpis['avancement'] * 100:.0f} % du CA attendu à cette heure.",
            "conseil": "Rappelle les clientes qui ont une pièce mise de côté.",
        })
    return alertes
