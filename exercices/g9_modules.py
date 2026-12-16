#Application 9.1 - Utiliser la bibliothèque standard
import math
import random
import csv
import outils
import pandas as pd
import statistics as st
from datetime import date, datetime


# Avec ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6], affichez la moyenne, la médiane et l'écart-type avec statistics.
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]

print(f"Moyenne : {st.mean(ca_journalier)}")
print(f"Médiane : {st.median(ca_journalier)}")
print(f"Ecart type : {st.stdev(ca_journalier)}")

# Combien de cartons de 12 pots faut-il pour livrer 70 pots de miel ? (math.ceil)
print(f"Nombre de cartons : {math.ceil(70 / 12)}")

# Convertissez "2026-02-07" en date, affichez-la au format 07/02/2026, puis affichez le nom du jour en français à l'aide de la liste jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"].
jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]

jour = datetime.strptime("2026-02-07", "%Y-%m-%d").date()

print(jour.strftime("%d/%m/%y"))
print(jours[jour.weekday()])

# Tirez au sort un magasin à auditer cette semaine, avec random.seed(6) avant le tirage. Relancez plusieurs fois : le résultat change-t-il ?
magasins = ["Clermont", "Riom", "Issoire"]
# for i in range(50):
#     random.seed(6)
#     print(random.choices(magasins))
#   Après 50, on obtient toujours le même résultat grâce à la seed

# Question de réflexion : dans le guide 3, vous avez calculé une médiane « à la main ». Quels sont les avantages d'utiliser statistics.median() ? Et l'intérêt d'avoir su le faire vous-même ?
#   Pas besoin de trier la liste avant de faire la mediane. L'avoir fait permet de comprendre ce qu'on calcul.

#Application 9.2 - Lire le catalogue
# Lisez donnees/catalogue_produits.csv avec csv.DictReader.
with open("donnees/catalogue_produits.csv", encoding="utf-8", newline="") as fichier:
    lecteur = csv.DictReader(fichier)
    produits = list(lecteur)

# Affichez le nombre de produits et le nom de chaque produit avec son prix converti en float.
print(f"Nombre de produits : {len(produits)}")

for produit in produits:
    print(f"{produit["produit"]} : {float(produit["prix_unitaire"]):.2f} €")

# Calculez le prix moyen du catalogue.
moyenne = st.mean(float(produit["prix_unitaire"]) for produit in produits)
print(f"Moyenne des prix : {moyenne} €")

# Affichez l'ensemble des origines différentes.
origines = set(produit["origine"] for produit in produits)
print("Les différentes provenances : " + " | ".join(origines))

# Question de réflexion : dans quel dossier devez-vous être quand vous lancez le script pour que le chemin "donnees/catalogue_produits.csv" fonctionne ? Que se passe-t-il si vous lancez le script depuis le dossier exercices ?
#   Dans le dossier racine (fondamentaux python). Le script cherche un fichier donnees (qui n'exsite pas) dans exercices.

#Application 9.3 - Votre module
# Créez outils.py comme ci-dessus et importez-le dans g9_modules.py.

# Ajoutez à outils.py votre fonction nettoyer_texte du guide 7, importez-la et testez-la.
print(outils.nettoyer_texte("   clermont-Ferrand  "))

# Ajoutez print("outils chargé") tout en haut de outils.py, puis lancez g9_modules.py. Que remarquez-vous ? Retirez ensuite cette ligne.
#   Le message "outils chargé" s'affiche.

catalogue = pd.read_csv("donnees/catalogue_produits.csv")
print(catalogue.groupby("categorie")["prix_unitaire"].mean().round(2))

#Activité de fin de guide : analyser le catalogue
# Importez csv, statistics et date (de datetime) en haut du fichier.
#   ligne 40~
# Lisez donnees/catalogue_produits.csv et convertissez les prix en float.

liste_prix = []
nombre_produit_par_categorie = {}
produit_auvergne = set()
for produit in produits:
    produit["prix_unitaire"] = float(produit["prix_unitaire"])  

    liste_prix.append(produit["prix_unitaire"])

    categorie = produit["categorie"]
    nombre_produit_par_categorie[categorie] = nombre_produit_par_categorie.get(categorie, 0) + 1

    if(produit["origine"] == "Auvergne"):
        produit_auvergne.add(produit["produit"])

# Calculez : le nombre de produits, le prix moyen, le prix médian, le produit le plus cher et le moins cher.
nombre_produit = len(produits)
prix_moyen = st.mean(liste_prix)
prix_median = st.median(liste_prix)
produit_plus_cher = max(produits, key=lambda p: p["prix_unitaire"])
produit_moins_cher = min(produits, key=lambda p: p["prix_unitaire"])


# print(nombre_produit)
# print(prix_moyen)
# print(produit_plus_cher)
# print(produit_moins_cher)

# Calculez le nombre de produits par catégorie (avec votre fonction de regroupement ou une boucle).
#print(nombre_produit_par_categorie)

# Listez les produits d'origine Auvergne.
#print(produit_auvergne)

# Construisez une liste de lignes de texte, puis écrivez-la dans rapport_catalogue.txt, avec en première ligne Synthèse du catalogue au JJ/MM/AAAA (date du jour).
lignes_rapport = [  f"Synthèse du catalogue au {date.today().strftime("%d/%m/%y")}",
                    f"Produits : {nombre_produit}",
                    f"Prix moyen : {prix_moyen:.2f} €",
                    f"Prix median : {prix_median:.2f} €",
                    f"Produit le plus cher : {produit_plus_cher["produit"]} à {produit_plus_cher["prix_unitaire"]:.2f} €",
                    f"Produit le moins cher : {produit_moins_cher["produit"]} à {produit_moins_cher["prix_unitaire"]:.2f} €",
                    "Produit par categorie : " + "\n ".join(f"{cat} à {nb} €" for cat,nb in nombre_produit_par_categorie.items()),
                    "Produits d'Auvergne : " + " | ".join(produit_auvergne)
                ]

with open("rapport_catalogue.txt", "w", encoding="utf-8") as f:
    for ligne in lignes_rapport:
        f.write(ligne + "\n")


# Protégez la lecture du fichier avec un try / except FileNotFoundError qui affiche un message clair (guide 8).
try :
    with open("rapport_catalogue.txt", encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier)
except FileNotFoundError:
    print("Le fichier n'a pas été trouvé")

# Questions de réflexion :
# Combien de modules avez-vous importés ? Pour chacun, quelle ligne de code vous a-t-il évité d'écrire ?
#   7 modules.
# import math                           -> d'arrondir les valeurs
# import random                         -> de créer un système d'aléatoire ?
# import csv                            -> de devoir réécrire toutes les données
# import outils                         -> ca_total()
# import pandas as pd                   -> pour afficher l'exemple
# import statistics as st               -> pour toutes les fonctions moyenne, median...
# from datetime import date, datetime   -> pour le formatage des dates

# Votre script fonctionnerait-il sur un catalogue de 5 000 produits ? Qu'est-ce qui le rend réutilisable ?
#   Normalement oui. Il n'utilise pas de nommage précis, mais des fonctions qui s'adapte.

# Faites le bilan des deux jours : listez les notions (guides 0 à 9) que vous avez utilisées dans cette seule activité.
#   On a utilisé au moins une notion vu dans chaque guide. Certains guide dépandent d'autres guides.