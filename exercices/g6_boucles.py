#Application 6.1 - Premières boucles

# Avec produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"], affichez chaque produit en majuscules.
produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]

for produit in produits:
    print(produit.upper())

# Parcourez la chaîne "VOLCANS" avec une boucle et affichez chaque lettre sur une ligne.
for lettre in "VOLCANS":
    print(f"{lettre}")

# Avec prix = [3.20, 2.10, 9.90, 3.50], affichez le prix TTC de chaque produit (TVA 5,5 %) avec 2 décimales.
prix = [3.20, 2.10, 9.90, 3.50, 6.60]
tva = .55

for p in prix:
    print(f"Prix TTC : {p * (1+tva):.2f} €")


# Question de réflexion : ajoutez un cinquième prix à la liste. Combien de lignes de code avez-vous dû modifier ? Comparez avec la méthode « une ligne par produit ».
#   0 à part celle du prix. Beaucoup plus efficace que de le faire 1 par 1.

#Application 6.2 - Numéroter et projeter

# Affichez la table de multiplication du prix d'un pot de miel (9.90 €) pour 1 à 10 pots : 3 pots : 29.70 €.
for i in range(1,11):
    print(f"Prix pour {i} pots : {9.90 * i:.2f} €")

# Avec la liste top_produits, affichez le classement en commençant à 1.
top_produits = ["Fromage de chèvre", "Miel de montagne", "Jus de pomme"]
for rang,produit in enumerate(top_produits, start=1):
    print(f"{rang}. {produit}")

#Application 6.3 - Accumuler
# Avec quantites = [6, 2, 8, 3, 8, 1] et prix = [3.20, 2.10, 1.50, 4.20, 3.50, 9.90] (la vente n° i a la quantité quantites[i] et le prix prix[i]) :
quantites = [6, 2, 8, 3, 8, 1]
prix = [3.20, 2.10, 1.50, 4.20, 3.50, 9.90]

# Calculez la quantité totale avec une boucle, sans sum(). Vérifiez avec sum().
total = 0
for quantite in quantites:
    total+= quantite

print(f"Boucle = {total}, sum() = {sum(quantites)}")

# Calculez le chiffre d'affaires total : pour chaque position i de range(len(quantites)), ajoutez quantites[i] * prix[i].
ca = 0
for i in range(len(quantites)):
    ca += quantites[i] * prix[i]

print(f"Chiffre d'affaire = {ca:.2f} €")

# Trouvez la plus petite quantité sans min().
ppt = quantites[0]
for quantite in quantites:
    if(quantite < ppt):
        ppt = quantite

print(f"Min = {ppt}")

# Question de réflexion : dans la question 2, que se passerait-il si la liste prix avait un élément de moins que quantites ? Testez et notez l'erreur.
#   Prix : Rien vu qu'on parcours quantite
#   Quantite : IndexError: list index out of range

#Application 6.4 - Compter et filtrer
# Avec quantites = ["6", "", "8", "deux", "3", "-5", "4"] (des quantités brutes, en texte, comme dans un fichier) :
quantites = ["6", "", "8", "deux", "3", "-5", "4"]


# Comptez les quantités vides (après strip()).
compteur_vide = 0
for quantite in quantites :
    if(not quantite.strip()):
        compteur_vide += 1

print(compteur_vide)

# Construisez la liste quantites_valides qui ne contient que les quantités numériques et positives, converties en int. Indice : texte.isdigit() renvoie True si le texte ne contient que des chiffres ("-5".isdigit() vaut False).
liste_valide = []
compteur_invalide = 0
for quantite in quantites:
    if(quantite.strip().isdigit()):
        liste_valide.append(int(float(quantite)))
    else:
        compteur_invalide += 1

# Affichez le nombre de valeurs rejetées et le taux de rejet en pourcentage.
print(f"Nombre de rejet : {compteur_invalide}, Taux de rejet : {compteur_invalide/len(quantites):.1%}")

# Questions de réflexion :
# Le taux de rejet est élevé. Que feriez-vous en entreprise avant de supprimer ces lignes de l'analyse ?
#   Vérifier les valeurs des rejets, comprendre s'ils sont récupérables.

# isdigit() refuse "-5" mais aussi "3.0". Est-ce un problème ? Notez votre avis : le guide 8 propose une solution plus souple.
#   C'est problématique oui et non. C'est un output qu'il faut connaître pour le traiter différemment.

#Application 6.5 - Alerte de stock pour tous les produits
# Avec stock = {"Pommes": 34, "Carottes": 3, "Miel de montagne": 12, "Jus de pomme": 0, "Yaourt nature": 4} :
stock = {"Pommes": 34, "Carottes": 3, "Miel de montagne": 12, "Jus de pomme": 0, "Yaourt nature": 4}

# Affichez chaque produit avec sa quantité.
for produit,quantite in stock.items():
    print(f"{produit} : {quantite}")


# Pour chaque produit, affichez RUPTURE si la quantité vaut 0, À COMMANDER si elle est inférieure à 5, rien sinon.

for produit,quantite in stock.items():
    message = ""
    if(quantite <= 0):
        message = "Rupture"
    elif(quantite < 5):
        message = "À COMMANDER"

    print(f"{produit} : {quantite} {"Status : " + message if message else ""}")

# Construisez la liste a_commander des produits en rupture ou sous le seuil, et affichez-la avec join().
a_commander = []
for produit,quantite in stock.items():
    if(quantite < 5):
        a_commander.append(produit)

print("À Commander : " + " , ".join(a_commander))

#Application 6.6 - Regrouper
ventes = [
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 6, "prix": 3.20},
    {"produit": "Miel de montagne", "categorie": "Épicerie", "quantite": 3, "prix": 9.90},
    {"produit": "Carottes", "categorie": "Fruits et légumes", "quantite": 2, "prix": 2.10},
    {"produit": "Lentilles vertes", "categorie": "Épicerie", "quantite": 8, "prix": 4.20},
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 4, "prix": 3.20},
]

# Calculez le nombre de ventes par catégorie.

nb_vente_categorie = {}
for vente in ventes:
    categorie = vente["categorie"]
    if(categorie not in nb_vente_categorie):
        nb_vente_categorie[categorie] = 0
    
    nb_vente_categorie[categorie] += vente["quantite"]

print(nb_vente_categorie)


# Calculez la quantité vendue par produit.
nb_vente_produit = {}
for vente in ventes:
    produit = vente["produit"]
    nb_vente_produit[produit]=nb_vente_produit.get(produit,0) + vente["quantite"] 

print(nb_vente_produit)

# Calculez le chiffre d'affaires par catégorie, arrondi à 2 décimales à l'affichage.
ca_par_categorie = {}
for vente in ventes:
    categorie = vente["categorie"]
    ca_par_categorie[categorie] = ca_par_categorie.get(categorie,0) + (vente["quantite"] * vente["prix"])

for categorie,ca in ca_par_categorie.items():
    print(f"{categorie} : {ca:.2f} €")

# Affichez la catégorie qui rapporte le plus (recette du guide 4).
print(f"La catégorie qui rapporte le plus est : {max(ca_par_categorie, key=ca_par_categorie.get)}")

# Questions de réflexion :
# Écrivez en une phrase la différence entre ce que vous avez fait en 1, 2 et 3. Qu'est-ce qui change d'un regroupement à l'autre ? Qu'est-ce qui reste identique ?
#   On change le groupe de la recherche (categorie ou produit). On parcours toujours notre dictionnaire ventes
#  
# Si vous connaissez Excel ou SQL : à quoi correspond ce motif ?
#   Tableau dynamique ?

#Application 6.7 - Objectif d'épargne
# Le magasin de Riom met de côté 35 € par semaine pour acheter une nouvelle vitrine réfrigérée à 480 €.

# Avec une boucle while, calculez le nombre de semaines nécessaires et affichez le montant épargné semaine après semaine.
vitrine = 480

nb_semaine = 0
while vitrine > 0 :
    vitrine -= 35
    nb_semaine +=1

print(nb_semaine)


# Écrivez une boucle qui demande une quantité avec input() jusqu'à ce que l'utilisateur ou l'utilisatrice tape un nombre entier positif (indice : isdigit()).
reponse = ""
while not reponse.isdigit() :
    reponse = input("Choisir un nombre entier positif ")
    
# Question de réflexion : pourquoi un for ne convient-il pas bien à la question 1 ?
#   On ne sait pas combien de boulce il va falloir faire pour atteindre 480. 