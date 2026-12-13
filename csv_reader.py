import os


class CsvException(Exception):
    def __init__(self, message):
        super().__init__(message)


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    if not os.path.exists(chemin):
        raise FichierIntrouvableException(f"Le fichier {chemin} est introuvable.")

    articles = []
    with open(chemin, "r", encoding="utf-8") as fichier:
        numero = 0
        for ligne in fichier:
            numero += 1
            ligne = ligne.strip()
            if ligne == "":
                continue

            colonnes = ligne.split(";")
            if len(colonnes) != 3:
                raise LigneInvalideException(f"Ligne {numero} : nombre de colonnes incorrect.")

            try:
                prix = float(colonnes[2])
            except ValueError:
                raise LigneInvalideException(f"Ligne {numero} : le prix n'est pas numérique.")

            if prix <= 0:
                raise PrixNegatifException(f"Ligne {numero} : le prix doit être supérieur à 0.")

            articles.append({"id": colonnes[0], "nom": colonnes[1], "prix": prix})

    return articles
