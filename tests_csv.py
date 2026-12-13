import os
import unittest
from csv_reader import charger_csv
from csv_reader import FichierIntrouvableException, LigneInvalideException, PrixNegatifException


class TestChargerCsv(unittest.TestCase):
    def setUp(self):
        self.chemin = "test_articles.csv"

    def tearDown(self):
        if os.path.exists(self.chemin):
            os.remove(self.chemin)

    def creer_fichier(self, contenu):
        with open(self.chemin, "w", encoding="utf-8") as fichier:
            fichier.write(contenu)

    def test_csv_valide(self):
        self.creer_fichier("1;Stylo;1.5\n2;Cahier;3.2\n3;Sac;25\n")
        articles = charger_csv(self.chemin)
        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0], {"id": "1", "nom": "Stylo", "prix": 1.5})

    def test_lignes_vides_ignorees(self):
        self.creer_fichier("1;Stylo;1.5\n\n2;Cahier;3.2\n")
        articles = charger_csv(self.chemin)
        self.assertEqual(len(articles), 2)

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("fichier_absent.csv")

    def test_colonne_manquante(self):
        self.creer_fichier("1;Stylo\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    def test_colonne_en_trop(self):
        self.creer_fichier("1;Stylo;1.5;bleu\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    def test_prix_texte(self):
        self.creer_fichier("1;Stylo;abc\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    def test_prix_negatif(self):
        self.creer_fichier("1;Stylo;-5\n")
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.chemin)


if __name__ == "__main__":
    unittest.main()
