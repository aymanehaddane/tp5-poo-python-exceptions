from csv_reader import charger_csv
from csv_reader import FichierIntrouvableException, LigneInvalideException, PrixNegatifException

try:
    articles = charger_csv("articles.csv")
    for article in articles:
        print(f"Article {article['id']} : {article['nom']} - {article['prix']}€")
except FichierIntrouvableException as e:
    print("Erreur fichier:", e)
except LigneInvalideException as e:
    print("Erreur de format:", e)
except PrixNegatifException as e:
    print("Erreur de prix:", e)
