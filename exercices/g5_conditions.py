#Application 5.1 - Alerte de stock

# Créez stock = 4 et seuil_alerte = 5.
stock = 4
seuil_alerte = 5

# Si le stock est inférieur au seuil, affichez Alerte : réapprovisionner.
if stock < seuil_alerte :
    print("Alerte : réapprovisionner")

# Dans tous les cas, affichez Stock actuel : 4.
print(f"Stock actuel {stock}")

# Testez avec stock = 12.
stock = 12
if stock < seuil_alerte :
    print("Alerte : réapprovisionner")
print(f"Stock actuel {stock}")

# Question de réflexion : déplacez le dernier print pour qu'il soit indenté sous le if. Que change ce simple décalage quand le stock vaut 12 ?
# le passe par le if, et n'est affiché que si le stock est en dessous du seuil

#Application 5.2 - Pair ou impair
# Demandez un nombre de produits avec input() et affichez s'il est pair ou impair (rappel : % du guide 1).
#print("Pair" if (float(input())%2) == 0 else "Impair" )

#Application 5.3 - Classer les ventes
# L'épicerie classe chaque vente selon son montant : moins de 10 € « petite », de 10 € à moins de 30 € « moyenne », de 30 € à moins de 60 € « grosse », 60 € et plus « exceptionnelle ».

# Écrivez le code qui classe une vente dont le montant est demandé avec input().
montant = 2 #float(input())

# Testez avec les montants limites : 9.99, 10, 29.99, 30, 60. Notez les résultats en commentaire.
if(montant < 10):
    print("petite")
elif (10 <= montant < 30):
    print("moyenne")
elif (30 <= montant < 60) :
    print("grande")
else :
    print("exceptionnelle")


# Questions de réflexion :

# Inversez l'ordre de vos conditions (testez d'abord >= 10, puis >= 30, puis >= 60). Que devient le classement d'une vente de 75 € ? Pourquoi ?
#   Elle prend la valeur du premier test. Le test est executé dans l'ordre.

# Pourquoi est-il indispensable de tester les valeurs limites ? Qu'est-ce que cela vous apprend sur la façon de lire un barème métier ?
#   Savoir si l'on a bien séparer les test. Qu'il faut tester les limites ?

#Application 5.4 - Livraison gratuite (le retour)

# Traduisez en Python l'algorithme de livraison de l'application 0.4 du guide 0 :

# commande d'au moins 60 € : livraison gratuite ;
# sinon, si la ville est Clermont-Ferrand : 3 € ;
# sinon : 6,50 €.
# Demandez le montant et la ville avec input().
# Nettoyez la ville (guide 2) pour que "clermont-ferrand " soit reconnu.
# Affichez le prix de la livraison et le total à payer.
# Testez les trois cas du guide 0 : 75 € à Riom, 40 € à Clermont-Ferrand, 40 € à Issoire.

montant = 40
ville = "Issoire"

ville = ville.strip().lower()

livraison = 6 #plein tarif de base
if(montant >= 60):
    livraison = 0
elif(ville == "clermont-ferrand"):
    livraison = 3

print(f"Prix de le livraison : {livraison:.2f} €\n" \
      f"Total à payer : {montant + livraison:.2f} €")
      

# Question de réflexion : comparez votre code à votre pseudo-code du guide 0. Qu'avez-vous dû ajouter ou préciser pour que Python le comprenne ?
#   le bon nom des méthodes ? Le nettoyage ?

#Application 5.5 - Détecter des champs vides

# Créez prix_saisi = "   " (trois espaces). Testez if prix_saisi:. Le champ est-il considéré comme rempli ?
prix_saisi = "   "
if(prix_saisi):
    print("Rempli") #Oui, Considéré comme rempli

# Corrigez le test pour qu'un champ composé uniquement d'espaces soit considéré comme vide (indice : guide 2).
if(prix_saisi.split()):
    print("Rempli")# c'est vide

# Question de réflexion : pourquoi un champ « rempli d'espaces » est-il un piège classique dans les fichiers de données ?
# Souvent invisible à l'oeil nu, et le code ne le renvoie pas comme une erreur.

#6. Activité de fin de guide : contrôler la qualité d'une vente
vente = {"id": "XV053", "magasin": "Pas Clermont", "produit": "Carottes", "quantite": "2", "prix": "211,0"}

# Consignes : écrivez un programme qui vérifie, dans cet ordre :
liste_erreurs = []
# L'identifiant commence par "V" et fait 4 caractères.
identifiant = vente["id"]

if(identifiant[0] != "V"):
    liste_erreurs.append("Ne commence pas par V")

if(len(identifiant) != 4):
    liste_erreurs.append("N'est pas de longueur 4")

# Le magasin fait partie de ["Clermont", "Riom", "Issoire"] (après nettoyage).
ville_valide = ["Clermont", "Riom", "Issoire"]
ville = vente["magasin"].strip().capitalize()

if(ville not in ville_valide):
    liste_erreurs.append("Ne fais pas partie des villes valides")

# La quantité n'est pas vide ; si elle est remplie, convertissez-la en entier et vérifiez qu'elle est strictement positive.
quantite = int(float(vente["quantite"])) if vente["quantite"] else 0
if(not vente["quantite"]):
    liste_erreurs.append("Quantité vide")
    
if(quantite < 0):
    quantite = 0
    liste_erreurs.append("La quantité n'est pas bonne")


# Le prix n'est pas vide ; s'il est rempli, remplacez la virgule éventuelle, convertissez-le et vérifiez qu'il est compris entre 0.10 et 100.
if(not vente["prix"]):
    liste_erreurs.append("Le prix est vide")
else:
    prix = float(vente["prix"].replace(",","."))
    if("," in vente["prix"]):
        liste_erreurs.append("Le format du prix n'est pas bon")

        if((.1 > prix) or (prix > 100)):
            liste_erreurs.append("Le prix est suspicieux")


# Si tous les contrôles sont bons, affichez Vente V053 valide : montant X €. Sinon, affichez Vente V053 rejetée :  suivi de la première raison du rejet.
if(not liste_erreurs):
    print(f"Vente {identifiant} valide : {montant * quantite:.2f} €")
else:
    print(f"Vente {identifiant} rejeté : {liste_erreurs}")

# Testez votre programme en modifiant le dictionnaire pour passer par chaque cas : vente valide, magasin inconnu, quantité vide, quantité négative, prix au format "2,10", prix vide.

# Questions de réflexion :
# Combien de cas de test avez-vous écrits ? Comment savez-vous que vous avez testé tous les chemins de votre programme ?
#   10 test. Tester les deux sorties de chaque if

# Si la quantité vaut "deux", que se passe-t-il ? Notez le message : vous apprendrez à le gérer dans le guide 8.
#   ValueError: could not convert string to float: 'deux'

# Selon vous, qui doit décider des règles de qualité (seuils de prix, magasins valides) : la ou le Data Analyst seul·e, ou avec les métiers ? Pourquoi ?
#   Avec les métiers. Pour savoir les valeurs utiles et le traitement en cas d'erreur. Pour obtenir une normalisation des données