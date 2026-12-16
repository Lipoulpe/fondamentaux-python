def calculer_montant(quantite, prix):
    """Renvoie le montant en arrondi à 2 décimales

    Args:
        quantite (_int_): Nombre d'items
        prix (_float_): Valeur de l'item
    """
    return round(quantite * prix,2)

def ca_total(ventes):
    """Renvoie le chiffre d'affaire total d'une liste (float)

    Args:
        ventes (_list_): Liste de dictionnaires dans lesquels on souhaite calculer tout les montants
    """    
    total = 0
    for vente in ventes:
        total += vente["montant"]
    
    return total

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

def top(dictionnaire, n=3):
    """Renvoie la liste des n couples (clé, valeur) les plus élevés. Triés par valeur décroissante.

    Args:
        dictionnaire (dict): _description_
        n (int, optional): Nombre du top à afficher. Defaults to 3.
    """    
    return sorted(dictionnaire.items(),key=lambda x:x[1], reverse = True)[:n]

def nettoyer_texte(texte):
    return texte.strip().capitalize()