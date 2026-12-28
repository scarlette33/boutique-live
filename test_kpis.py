"""Lancer avec : python3 -m unittest -v"""

import unittest

from app import etat_boutiques
from kpis import calculer_kpis, trouver_alertes


def heure(entrees, ventes, articles, ca):
    return {"heure": 11, "entrees": entrees, "ventes": ventes, "articles": articles, "ca": ca}


class TestKpis(unittest.TestCase):
    def test_calculs(self):
        k = calculer_kpis([heure(100, 10, 15, 1500)], 3000, 0.5)
        self.assertAlmostEqual(k["transformation"], 0.10)
        self.assertAlmostEqual(k["panier_moyen"], 150)
        self.assertAlmostEqual(k["indice_vente"], 1.5)
        self.assertAlmostEqual(k["ca_par_visiteur"], 15)
        self.assertAlmostEqual(k["avancement"], 1.0)

    def test_boutique_vide_ne_plante_pas(self):
        k = calculer_kpis([heure(0, 0, 0, 0)], 3000, 0.1)
        self.assertIsNone(k["transformation"])
        self.assertIsNone(k["panier_moyen"])

    def test_alerte_quand_la_transformation_chute(self):
        heures = [heure(20, 4, 8, 900), heure(30, 0, 0, 0), heure(30, 1, 2, 150)]
        k = calculer_kpis(heures, 1000, 1)
        titres = [a["titre"] for a in trouver_alertes(heures, k, 0.10)]
        self.assertEqual(titres, ["La transformation chute"])

    def test_scenario_du_samedi(self):
        def alertes(h):
            return [[a["titre"] for a in b["alertes"]] for b in etat_boutiques(h)]
        self.assertNotIn("La transformation chute", alertes(13)[0])
        self.assertIn("La transformation chute", alertes(15)[0])
        self.assertEqual(alertes(15)[1], [])


if __name__ == "__main__":
    unittest.main()
