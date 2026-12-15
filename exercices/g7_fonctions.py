#Application 7.1 - Vos premières fonctions
# Écrivez appliquer_remise(montant, taux=10) qui renvoie le montant après remise, arrondi à 2 décimales. Testez avec 59.40 (taux par défaut) et avec 59.40 et un taux de 25.
def appliquer_remise(montant, taux=10):
    taux/=100
    montant -= round(montant*taux,2)
    return montant

print(appliquer_remise(59.40))
print(appliquer_remise(59.40,25))

# Écrivez nettoyer_texte(texte) qui renvoie le texte sans espaces autour et avec une majuscule au début (guide 2). Testez avec "  riom " et "MIEL DE MONTAGNE".
def nettoyer_texte(texte):
    return texte.strip().capitalize()

print(nettoyer_texte("   riom"))
print(nettoyer_texte("MIEL DE MONTAGNE"))

# Écrivez evolution(avant, apres) qui renvoie l'évolution en pourcentage entre deux valeurs. Testez avec 377.5 et 412.0.
def evolution(avant, apres):
    return ((apres - avant) / avant)

print(f"{evolution(377.5,412.0):.1%}")

# Question de réflexion : reprenez votre code de l'activité du guide 2 ou du guide 5. Quelles lignes auriez-vous pu remplacer par l'appel d'une de ces fonctions ?
#   l'application 2.4 ? Chaque mX pour changer le strip et la capitalisation.

#Application 7.2 - return ou print

# Écrivez statut_objectif(ca, objectif) qui renvoie "atteint", "presque atteint" (au moins 90 %) ou "non atteint" (guide 5).
def statut_objectif(ca, objectif):
    if(ca >= objectif):
        return( "atteint")
    
    if(ca >= (objectif*.9)):
        return( "presque atteint")
    
    return( "non atteint")

# Appelez-la pour les trois magasins : Clermont (377.50 ; objectif 350), Riom (279.10 ; 300), Issoire (276.50 ; 320), et affichez une phrase pour chacun.
print(f"Clermont : {statut_objectif(377.50,350)}")
print(f"Riom : {statut_objectif(279.10,300)}")
print(f"Issoire : {statut_objectif(276.50,320)}")

# Comptez combien de magasins ont le statut "atteint" en réutilisant le résultat de la fonction.
magasins = {"Clermont":(377.50,350),"Riom":(279.10,300),"Issoire":(276.50,320)}

compteur_atteint = 0
for key in magasins.keys() :
    if(statut_objectif(*magasins[key]) == "atteint"):
#                       * permet de séparer les tuples
        compteur_atteint += 1

print(f"Nombre de CA atteint : {compteur_atteint}")

# Questions de réflexion :
# Remplacez return par print dans statut_objectif. La question 3 fonctionne-t-elle encore ? Expliquez pourquoi avec vos mots.
#   Non, le return permet à la fois d'arrêter l'appel de la fonction, et de retourner une valeur. Avec print, il n'y a aucun des deux.

# Une fonction qui « renvoie » et une fonction qui « affiche » : laquelle est la plus réutilisable ? Pourquoi ?
#   La fonction qui renvoie, puisqu'on a une valeur sur laquelle travailler. Afficher, c'est juste pour la console.

#Application 7.3 - Observer la portée
# Copiez l'exemple ci-dessus, puis ajoutez print(montant_tva) à la fin. Lisez l'erreur et notez-la en commentaire.
TVA = 5.5

def prix_ttc(prix_ht):
    montant_tva = prix_ht * TVA / 100
    return prix_ht + montant_tva

print(prix_ttc(20))
print(TVA)
#print(montant_tva) NameError: name 'montant_tva' is not defined

# Créez une variable total = 0 en dehors d'une fonction, puis une fonction qui fait total = 100 à l'intérieur. Appelez-la puis affichez total. Que vaut-il ?
total = 0
def modifier_total():
    total = 100

modifier_total()
print(f"Valeur total : {total}")

# Question de réflexion : en quoi le fait qu'une fonction ne puisse pas modifier « par accident » les variables du reste du programme est-il une protection ?
#   pour éviter de modifier des valeurs avec plus de portée sans faire exprès

#Application 7.4 - Fonctions de regroupement
# ventes = [
#     {"id": "V001", "jour": "lundi", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
#     {"id": "V002", "jour": "lundi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 3, "prix": 9.90},
#     {"id": "V005", "jour": "lundi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
#     {"id": "V009", "jour": "lundi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
#     {"id": "V013", "jour": "mardi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90},
#     {"id": "V016", "jour": "mardi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
#     {"id": "V019", "jour": "mardi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 8, "prix": 5.80},
#     {"id": "V021", "jour": "mercredi", "magasin": "Clermont", "produit": "Pommes", "quantite": 7, "prix": 3.20},
#     {"id": "V026", "jour": "mercredi", "magasin": "Riom", "produit": "Fromage de chèvre", "quantite": 2, "prix": 5.80},
#     {"id": "V030", "jour": "mercredi", "magasin": "Issoire", "produit": "Carottes", "quantite": 4, "prix": 2.10},
# ]
# Écrivez compter_par(ventes, cle) qui renvoie le nombre de ventes par groupe.
def compter_par(ventes, cle):
    """Renvoie un dictionnaire du nombre de vente regroupé selon la colonne cle."""
    nb_vente = {}
    for vente in ventes:
        groupe = vente[cle]
        nb_vente[groupe] = nb_vente.get(groupe,0) + 1
    return nb_vente


# Écrivez valeurs_distinctes(ventes, cle) qui renvoie l'ensemble des valeurs distinctes d'une colonne.
def valeurs_distinctes(ventes, cle):
    """Renvoie un set avec toutes les valeurs distinctes regroupé selon la colonne clé"""
    valeurs = set()
    for vente in ventes:
        valeurs.add(vente[cle])

    return valeurs

# Testez-les sur la liste ventes de l'activité du guide 6 (copiez-la) avec les clés "magasin", "jour" et "produit".
# print(compter_par(ventes,"magasin"))
# print(compter_par(ventes,"jour"))
# print(compter_par(ventes,"produit"))
# print("-"*20)
# print(valeurs_distinctes(ventes,"magasin"))
# print(valeurs_distinctes(ventes,"jour"))
# print(valeurs_distinctes(ventes,"produit"))

# Question de réflexion : combien de lignes vous a coûté le calcul « par jour » une fois la fonction écrite ? Comparez avec le guide 6.
#   1 seul ligne, l'appel de la fonction. Dans le guide 6 il fallait soit réécrire la boucle, soit entasser le calcul


#9. Activité de fin de guide : la boîte à outils d'analyse
# Contexte : l'équipe data veut une boîte à outils de fonctions réutilisables pour tous ses futurs scripts.
# Consignes : dans g7_fonctions.py, écrivez les fonctions suivantes, chacune avec une docstring, puis testez-les sur la liste ventes de l'activité du guide 6.

# calculer_montant(quantite, prix) : renvoie le montant arrondi à 2 décimales.

def calculer_montant(quantite, prix):
    """Renvoie le montant en arrondi à 2 décimales

    Args:
        quantite (_int_): Nombre d'items
        prix (_float_): Valeur de l'item
    """
    return round(quantite * prix,2)


# ajouter_montants(ventes) : ajoute la clé "montant" à chaque vente (en utilisant calculer_montant) et renvoie la liste.
def ajouter_montants(ventes_liste):
    """Ajouter une clé "montant" à un dictionnaire

    Args:
        ventes (_list_): Liste de dictionnaire dans lesquels on souhaite lui ajouter un montant
    """    
    for vente in ventes_liste:
        vente["montant"] =  calculer_montant(vente["quantite"],vente["prix"])

    return ventes_liste

#print(ajouter_montants(ventes))

# ca_total(ventes) et ca_par(ventes, cle) : comme dans la section 7.
def ca_total(ventes):
    """Renvoie le chiffre d'affaire total d'une liste (float)

    Args:
        ventes (_list_): Liste de dictionnaires dans lesquels on souhaite calculer tout les montants
    """    
    total = 0
    for vente in ventes:
        total += vente["montant"]
    
    return total

#print(f"Total : {ca_total(ventes):.2f} €")

def ca_par(ventes, cle):
    """Renvoie un dictionnaire des montant cumulés par la colonne cle

    Args:
        ventes (dict): Le dictionnaire que l'on veut parcourir
        cle (str): La valeur de la colonne utilisée pour l'organisation
    """    
    ca_par_cle = {}
    for vente in ventes:
        cle_fonction = vente[cle]
        ca_par_cle[cle_fonction] = ca_par_cle.get(cle_fonction,0) + vente["montant"]
    
    return ca_par_cle

#print(ca_par(ventes,"produit"))

# top(dictionnaire, n=3) : renvoie la liste des n couples (clé, valeur) les plus élevés, triés par valeur décroissante (recette du guide 6).

def top(dictionnaire, n=3):
    """Renvoie la liste des n couples (clé, valeur) les plus élevés. Triés par valeur décroissante.

    Args:
        dictionnaire (dict): _description_
        n (int, optional): Nombre du top à afficher. Defaults to 3.
    """    
    return sorted(dictionnaire.items(),key=lambda x:x[1], reverse = True)[:n]

#print(top(ca_par(ventes,"produit")))

# statut_objectif(ca, objectif) : comme dans l'application 7.2.

def statut_objectif(ca, objectif):
    """Renvoie si l'objectif est atteint, sous forme d'une chaîne de caractères

    Args:
        ca (float): Le montant du chiffre d'affaire
        objectif (float): La valeur de l'objectif à atteindre
    """    
    if(ca >= objectif):
        return( "atteint")
    
    if(ca >= (objectif*.9)):
        return( "presque atteint")
    
    return( "non atteint")
    
# afficher_rapport(ventes, objectifs) : affiche le CA total, le CA par magasin avec le statut de chaque magasin, et le top 3 des produits.
def afficher_rapport(ventes, objectifs):
    """Afficher le Chiffre d'Affaires total, par magasin, si l'objectif est atteint et le top 3 des produits les plus vendus

    Args:
        ventes (list): Une liste de dictionnaire 
        objectifs (dict): Dictionnaire (str : float) contenant les différents objectifs des magasins
    """
    def afficher_separation(texte=""):
        """Affiche un séparateur, avec la possibilité de le libellé. Max lenght = 60

        Args:
            texte (str, optional): le texte à afficher entre ---. Defaults to "".
        """
        taille = len(texte)
        print()
        print("-"*(30-taille//2) + texte + "-"*(30-taille//2))
        print()

    #En tête
    print("=" * 60)
    print("  "*16 + "RAPPORT")
    print("=" * 60)
    afficher_separation("CA total")
    #CA total
    print(f"Le Chiffre d'affaires total est de : {ca_total(ventes):.2f} €")
    afficher_separation("CA par magasin")

    #CA par magasin et statut objectif
    dico_ca_par_magasin = ca_par(ventes,"magasin")
    for magasin,ca in dico_ca_par_magasin.items():
        objectif = statut_objectif(ca,objectifs[magasin])

        print(f" - {magasin} : {ca:.2f} €. Objectif {objectif}")

    afficher_separation("Top 3 des produits")

    #Top 3 des produits
    top_ca_par_produit = top(ca_par(ventes,"produit"),3)
    for index,(produit,ca) in enumerate(top_ca_par_produit,start=1):
        print(f"{index}. {produit} avec {ca:.2f} €.")
    


# main() : crée la liste des ventes et le dictionnaire objectifs = {"Clermont": 120, "Riom": 28, "Issoire": 80}, appelle les fonctions dans l'ordre, puis appelez main() en bas du fichier.

def main():
    ventes = [
    {"id": "V001", "jour": "lundi", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V002", "jour": "lundi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 3, "prix": 9.90},
    {"id": "V005", "jour": "lundi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "jour": "lundi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
    {"id": "V013", "jour": "mardi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90},
    {"id": "V016", "jour": "mardi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V019", "jour": "mardi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 8, "prix": 5.80},
    {"id": "V021", "jour": "mercredi", "magasin": "Clermont", "produit": "Pommes", "quantite": 7, "prix": 3.20},
    {"id": "V026", "jour": "mercredi", "magasin": "Riom", "produit": "Fromage de chèvre", "quantite": 2, "prix": 5.80},
    {"id": "V030", "jour": "mercredi", "magasin": "Issoire", "produit": "Carottes", "quantite": 4, "prix": 2.10},
    ]
    objectifs = {"Clermont": 120, "Riom": 28, "Issoire": 80}

    ventes = ajouter_montants(ventes)
    afficher_rapport(ventes, objectifs)

main()

# Questions de réflexion :
# Dessinez (sur papier ou en commentaire) quelle fonction appelle quelle autre fonction. Ce schéma ressemble-t-il à un algorithme du guide 0 ?
#   main()
#       ajouter_montant()
#           calculer_montants()
#       
#       afficher_rapport()
#           ca_total()
#           ca_par()
#           statut_objectif()
#           top()

# Si demain la direction veut le chiffre d'affaires par catégorie, combien de lignes devez-vous ajouter ?
#   le même nombre que pour ca par magasin
# Quelle fonction de votre boîte à outils vous semble la plus utile pour un futur projet ? Pourquoi ?
#   la fonction ca_par(), elle permet d'avoir différents CA en fonction d'un élément recherché.