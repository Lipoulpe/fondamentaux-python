#Guide 1 - Variables, types et opérateurs

#Application 1.1 - Créer vos premières variables

# 1)
produit = "Miel de montagne"
quantite = 3
prix_unitaire = 9.90

# 2)
print(f"{produit}, {quantite}, {prix_unitaire}")

# 3)
stock = 5
stock = stock+12

print(stock)

# Question de reflexion
#   1) Valeur décimal, le 0 est inutile. (Et le format d'affichage perd ce 0)
#   2) Le calcul de droite


#Application 1.2 - Reconnaître les types

# 1)
ville = "Issoire"
nb_clients = 54
panier_moyen = 17.28
objectif_atteint = False
code_postal = "63500"

# 2)
print(f"{type(ville)}, {type(nb_clients)}, {type(panier_moyen)}, {type(objectif_atteint)}, {type(code_postal)}")

# Question réflexion
#   1) Pour avoir les 5 numéros et ne pas skip les 0 si on a un format XX.XXX
#   2) Téléphone -> str -> les numéros n'ont pas tous la même longueur
#      Âge -> int -> même si les bébés on parle en mois, l'âge c'est en année.
#      note -> int/float -> dépend si on note à virgule ou non. Suffit d'ajouter note"/20" pour retrouver un format str

#Application 1.3 - Calculer comme un Data Analyst

# 1)Le montant d'une vente de 4 fromages de chèvre à 5.80 € pièce.
fromage_chevre = 5.80
print(f"montant : {fromage_chevre*4:.2f}€")

# 2) Le prix TTC d'un produit à 12 € HT avec une TVA de 5,5 %.
tva = .55
produit = 12

print(f"Prix TTC : {produit * (1 + tva)}€")

# 3) Le nombre de cartons complets pour 50 bouteilles de jus, sachant qu'un carton contient 6 bouteilles (//), et le nombre de bouteilles restantes (%).
bouteille = 50
limite_bouteille = 6

print(f"Nombre de cartons complets : {bouteille//limite_bouteille}\nNombre de bouteilles restantes : {bouteille%limite_bouteille}")

# 4) Le chiffre d'affaires moyen par magasin, si les trois magasins ont fait 377.50 €, 279.10 € et 276.50 €. Arrondissez à 2 décimales.
ca_total = 377.50 + 279.10 + 276.50
nb_magasins = 3
print(f"CA moyen : {ca_total/nb_magasins:.2f}")

# Questions de réflexion :

#   1) À quoi sert concrètement % dans le calcul des cartons ? Comment l'utiliseriez-vous pour savoir si un nombre est pair ?
#      Savoir combien il reste de bouteille non rangé.         %2 -> 0 pair / 1 impair 
#   2) Votre moyenne : avez-vous mis des parenthèses ? Que donne le calcul sans parenthèses, et pourquoi ?
#      Non                                            On divise la dernière valeur,ça respecte l'ordre des priorités PEMDAS.

#Application 1.4 - Comparer
ca_riom = 279.10
objectif_riom = 300

# 1)
print(f"Le chiffre d'affaires est {"supérieur ou égal" if ca_riom >= objectif_riom else "inférieur"} à l'objectif")

# 2)
print(f"Le chiffre d'affaires est {"différent de" if ca_riom != 0 else "égal à"} 0")

# 3)
print(f"{"Oui ça tient" if (12%2) == 0 else "Non ça ne tient pas"}")


#Application 1.5 - Combiner des conditions
quantite = 8
prix_unitaire = 5.80
categorie = "Crèmerie"

# 1)
if(quantite*prix_unitaire >= 40 and categorie == "Crèmerie"):
    print("Grosse vente")
else:
    print("Petite vente")

# 2)
if(quantite <= 0 or quantite > 100):
    print("Quantité anormale")
else:
    print("Quantité normale")

# 3)
if(categorie != "Boissons"):
    print("Pas une boisson")
else:
    print("C'est une boisson")

# Question réflexion
# On a 2 évaluations contraires. Non une quantité ne peut pas être dans 2 états différents.

#Exercice éclair

# 1)
print(8%2==0)
# 2)
print(45%7)
# 3)
print(3**5)
# 4)
print((12+15+7)>30)
# 5)
print((25/5) >= 6)
# 6)
print((4*5) == 20)
# 7)
print((6+9)<(20-10))
# 8)
print((10 > 5) and (2 < 3))
# 9)
print(((2*3)>5) or ((20 / 4) < 6))
# 10)
print((4**2) != (8*2))

#Application 1.6 - Formater un résultat
magasin = "Issoire"
ca = 276.5
nb_ventes = 16

print(f"Magasin : {magasin}\nChiffre d'affaires : {ca:.2f} €\nMontant moyen par vente : {ca/nb_ventes:.2f} €")

# Question de réflexion
# Ça enlève les ambiguïtés sur les décimales et la monnaies. Et empêche de rajouter des chiffres derrières.

#Application 1.7 - Convertir
# 1)
prix_HT = float(input("Prix HT ?"))
tva = .55
print(f"{prix_unitaire * (1+tva):.2f}")

# 2)

quantite = input("Quelle quantité ?")
print(quantite * 2)
#Le texte est doublé
quantite = float(input("Quelle quantité ?"))
print(quantite * 2)

# Question de réflexion
#   1) quantitequantite. Il peut multiplier les affichages
#   2) une erreur.  convertir en float d'abord
#   3) la majorité du temps, si on demande un input, on vent du texte.

# ---
# --- Activité de fin de guide ---
# ---

# 1)
nom_du_produit = input("Quelle est le nom du produit ?")
quantite = int(float(input("Combien d'articles ?")))
prix = float(input("Quel prix ?"))

# 2)
montant_hors_remise = quantite * prix

# 3)
remise = montant_hors_remise >= 50

# 4)
montant_final = montant_hors_remise - montant_hors_remise * .1 * remise

# 5)
ca = float(input("Quel est le chiffre d'affaires actuel ?"))
ca = ca + montant_final

# 6)
print("====================\n" \
      f"Produit : {nom_du_produit}\n" \
      f"Quantite : {quantite}\n" \
      f"Prix unitaire : {prix:.2f} €\n" \
      f"Montant : {montant_hors_remise:.2f} €\n" \
      f"Remise appliquée : {remise}\n" \
      f"À payer : {montant_final:.2f} €\n" \
      f"CA de la journée : {ca:.2f} €\n" \
      "====================")

# Question de réflexion
#   1)  Entrées : le Nom du produit, la Quantitée, le Prix et le Chiffre D'Affaire
#       Traitement : le Montant, la Remise, le Montant Final et le CA de la journée
#       Sortie : le ticket

#   2) montant_final = montant_hors_remise - montant_hors_remise * .1 * remise -> il y avait plusieurs conditions à regarder

#   3) Le programme va faire le calcul. S'il était bien fait, il ne devrait pas.

