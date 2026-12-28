# Boutique Live

Tableau de bord qui repère un samedi qui décroche **pendant** la journée, et propose une action à l'équipe.
Enseigne et chiffres entièrement fictifs.

## Lancer l'appli

Il faut Python 3.9 ou plus récent. Rien d'autre à installer.

1. Ouvre un terminal dans ce dossier.
2. Mac : `python3 app.py`. Windows : `py app.py`.
3. Ouvre http://localhost:8000 et déplace le curseur de l'heure.
4. Pour arrêter : `Ctrl+C`.

## Vérifier que tout marche

Mac : `python3 -m unittest -v`. Windows : `py -m unittest -v`.
Les 4 tests doivent afficher `ok`.

## Les fichiers

| Fichier | Rôle |
|---|---|
| `kpis.py` | calculs et règles terrain |
| `simulateur.py` | invente la journée des 3 boutiques |
| `app.py` | serveur web |
| `index.html` | l'écran |
| `test_kpis.py` | tests automatiques |
| `Dockerfile` | recette pour l'installer n'importe où |

## Mettre en ligne

1. Crée un dépôt GitHub et déposes-y ces fichiers.
2. Chez un hébergeur qui accepte Docker (Render, par exemple), crée un service web relié à ce dépôt.
3. Indique `/sante` comme adresse de vérification (« health check »).
4. Ouvre l'adresse fournie par l'hébergeur.

## Premier exercice

Dans `kpis.py`, change `SEUIL_CHUTE` ou l'un des conseils, relance les tests, puis relance l'appli.
