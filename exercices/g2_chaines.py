#Application 2.1 - Indexer

produit = "Fromage de chèvre"
# 1)
print(produit[0])
# 2)
print(produit[-1])
# 3) attendu d
print(produit[8])

# Question de réflexion
# L'espace est un caractère; Index numéro 8 ou -9

#Application 2.2 - Extraire des informations d'un identifiant
cle = "CLE-2026-02-04-V021"
# 1)
print(cle[:3])

# 2)
print(cle[4:14])

# 3)
print(cle[-4:])

# 4)
print(cle[9:11])

# Question de réflexion
#   1) Si on veut x éléments, on ajoute simplement x à la valeur incluse.
#   2) 4 c'est pas beaucoup. De découper au mauvais endroit ?

#Application 2.3 - Contrôler un libellé
libelle = "Jus de pomme bio 1L"

# 1)
print(len(libelle))

# 2)
print("bio" in libelle)
print("Bio" in libelle)

# 3)
print(libelle.endswith("1L"))
print(libelle.startswith("Jus"))

#Application 2.4 - Uniformiser des noms de magasins
m1 = "ISSOIRE"
m2 = "issoire"
m3 = "Issoire   "

# 1)
print(m1==m2) #False

# 2)
print(m2.capitalize()==m3.strip()==m1.capitalize())

# 3)
print(f"avant : [{m1}] après : [{m1.capitalize()}]\n" \
      f"avant : [{m2}] après : [{m2.capitalize()}]\n" \
      f"avant : [{m3}] après : [{m3.strip()}]")

# Question réflexion
#   1) Le strip avant, pour enlever les espaces à l'index [0]
print(" issoire".capitalize().strip()) #issoire
print(" issoire".strip().capitalize()) #Issoire
#       résultat différent. Les méthodes s'executent dans l'ordre, dans l'un on capitalize un espace, puis on supprime tous les espaces.

#   2) on n'est pas dans un titre ? Une convention ?

#Application 2.5 - Corriger un prix au format français

# 1)
prix_brut = "9,90"
#float(prix_brut) #ValueError: could not convert string to float: '9,90'

# 2)
prix_brut = float(prix_brut.replace(",",".")) * 3
print(f"{prix_brut:.2f}")

# Question de réflexion
# Quasi tous en France ? C'est un format windows region

#Application 2.6 - Découper une date

# 1)
date_vente = "2026-02-04"
annee = date_vente.split("-")[0]
mois = date_vente.split("-")[1]
jour = date_vente.split("-")[2]

# 2)
print(f"{jour}/{mois}/{annee}")

# Question réflexion
# Le split est plus robuste.
# Le slicing prend des éléments à des distances précises. Le split utilse une généralisation comme séparateur.
# S'il y a une erreur dans le slicing, ça peut passer inaperçu. Dans le split, on aura un simple décalage des éléments, mais on verra une grosse erreur

# ---
# --- Activité de fin de guide ---
# ---

ligne = "V047;  riom ;  JUS DE POMME ;8;3,50"

# 1)
liste_ligne = ligne.split(";")

# 2)3)
id_vente = liste_ligne[0]
magasin = liste_ligne[1].strip().capitalize()
produit = liste_ligne[2].strip().capitalize()
quantite = int(float(liste_ligne[3]))
prix_unitaire = float(liste_ligne[4].replace(",","."))

# 4)
montant = quantite * prix_unitaire

# 5)
valide = id_vente.startswith("V")
print(f"Vente {id_vente} | {magasin} | {produit} | {quantite} x {prix_unitaire:.2f} € = {montant:.2f} €\n" \
      f"Identifiant valide : {valide}")

# Questions de réflexion
#   1) 12 transformations. Les découpages sont invisibles. Le formatage peut-être aussi ?
#   2) Des boucles, des listes (de quoi enregistrer les di).
