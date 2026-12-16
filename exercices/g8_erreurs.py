#Application 8.1 - Provoquer et lire des erreurs
# Dans g8_erreurs.py, écrivez une par une les lignes suivantes. Exécutez, notez en commentaire le type d'erreur et la ligne indiquée, puis mettez la ligne en commentaire avant de passer à la suivante :
#   print(chiffre_affaires) NameError: name 'chiffre_affaires' is not defined                                       -> code
#   int("deux") ValueError: invalid literal for int() with base 10: 'deux'                                          -> donnée
#   "Total : " + 12 TypeError: can only concatenate str (not "int") to str                                          -> code
#   ["Riom", "Issoire"][5] IndexError: list index out of range                                                      -> donnée
#   {"Riom": 279.1}["Clermont"] KeyError: 'Clermont'                                                                -> donnée
#   open("donnees/inexistant.csv") FileNotFoundError: [Errno 2] No such file or directory: 'donnees/inexistant.csv' -> donnée

# Question de réflexion : pour chacune, la cause vient-elle du code ou des données ? Qu'est-ce que cela change dans la façon de la corriger ?
#   Si on va devoir changer le code, ou gérer une exception.

#Application 8.2 - Saisie robuste

# Écrivez une boucle while qui demande un prix avec input() et :
# accepte 5.80 et 5,80 (pensez à replace()) ;
# en cas de ValueError, affiche Ce n'est pas un prix valide, recommencez et redemande ;
# sort de la boucle (break) dès qu'un prix valide est saisi, puis l'affiche avec 2 décimales.
def fonction_8p2():
    reponse = ""
    while True :
        try:
            reponse = float(input("Indiquez un prix ? ").replace(",","."))
            break
        except ValueError as erreur:
            print("Ce n'est pas un prix valide.")

    print(f"{reponse:.2f} €")

#fonction_8p2()

# Question de réflexion : comparez avec l'application 6.7 du guide 6 qui utilisait isdigit(). Quelle solution accepte le plus de saisies correctes ? Laquelle est la plus simple à lire ?
#   Cette fonction accepte le plus de saisie. Moins facile à lire cependant.

#8. Activité de fin de guide : convertir sans planter


# Écrivez valider_prix(texte) sur le modèle de valider_quantite : prix vide refusé, virgule remplacée par un point, prix inférieur ou égal à 0 refusé.
# Écrivez nettoyer_ligne(ligne) qui renvoie un dictionnaire propre avec id, quantite (int), prix (float) et montant, en utilisant les deux fonctions de validation.
# Parcourez lignes : ajoutez chaque ligne propre dans ventes_valides ; en cas d'erreur, ajoutez dans rejets un tuple (id, raison).
# Affichez le nombre de lignes valides, le CA total des lignes valides, puis la liste des rejets avec leur raison.
# Améliorez le message pour "deux" : au lieu du message technique de Python, affichez quantité non numérique (indice : un try / except dans valider_quantite, qui relance une ValueError avec votre propre message).
def valider_quantite(texte):
    """Convertit une quantité en entier positif, ou lève une ValueError avec la raison."""
    if texte.strip() == "":
        raise ValueError("quantité manquante")
    
    try:
        quantite = int(texte)
    except ValueError as erreur:
        raise ValueError("quantité non numérique")

    if quantite <= 0:
        raise ValueError("quantité négative ou nulle")
    
    return quantite

def valider_prix(texte):
    """Convertir un prix en float positif, ou lève une ValueError avec la raison

    Args:
        texte (str): Le prix sous forme de chaîne de caractères
    
    Raises:
        ValueError : Si le texte est valide mais pas conforme à certains critère
    Returns:
        float : Si correcte, converti le str en float
    """    
    if texte.strip() == "":
        raise ValueError("prix manquant")
    
    try :
        prix = float(texte.replace(",","."))
    except ValueError:
        raise ValueError("prix non numérique")

    if prix <= 0:
        raise ValueError("prix négatif ou nulle")
    
    return prix


def nettoyer_ligne(ligne):
    """Renvoie un dictionnaire propre avec id, quantite (int), prix (float) et montant, en utilisant les deux fonctions de validation.

    Args:
        ligne (dict): la ligne a nettoyer
    """
    quantite = valider_quantite(ligne["quantite"])
    prix = valider_prix(ligne["prix"])

    return {
            "id": ligne["id"],
            "quantite": quantite,
            "prix": prix,
            "montant": round(quantite * prix, 2)
            }

def parcours_lignes(lignes):
    """Parcours de la liste lignes

    Args:
        lignes (list): Liste de dictionnaire
    
    Returns:
        (List<dict> , List(id,erreur))
    """    
    ventes_valides = []
    rejets = []
    for ligne in lignes:
        try :
            ligne_propre = nettoyer_ligne(ligne)
            ventes_valides.append(ligne_propre)
        except ValueError as erreur:
            rejets.append((ligne["id"],erreur))
    
    return (ventes_valides,rejets)

def afficher_ligne_valide(valides,nb_ventes):
    """Afficher le nombre de lignes valides, le CA total des lignes valides

    Args:
        valides (list): Liste des valeurs valides, afin de les afficher
        nb_ventes (int): Nombre de ventes total
    """
    total = 0
    for valide in valides:
        total += valide["montant"]

    print(f"Lignes valides : {len(valides)} sur {nb_ventes} €")
    print(f"CA des lignes valides : {total:.2f}")


def afficher_rejets(rejets):
    """Afficher la liste des rejets avec leur raison.

    Args:
        rejets (list): Liste des rejets (id,erreur)
    """
    print("Rejets :")
    for rejet in rejets:
        print(f"- {rejet[0]} : {rejet[1]}")

  
def main():
    lignes = [
    {"id": "V010", "quantite": "5", "prix": "0.90"},
    {"id": "V012", "quantite": "", "prix": "3.50"},
    {"id": "V027", "quantite": "deux", "prix": "1.50"},
    {"id": "V036", "quantite": "6", "prix": "5,80"},
    {"id": "V040", "quantite": "3", "prix": ""},
    {"id": "V053", "quantite": "-5", "prix": "2.10"},
    {"id": "V058", "quantite": "5", "prix": "5.80"},
    ]

    valides,rejets = parcours_lignes(lignes)
    afficher_ligne_valide(valides, len(lignes))
    afficher_rejets(rejets)

main()

# Questions de réflexion :
# La ligne V036 ("5,80") a été corrigée et non rejetée. Quelle est la différence entre corriger une donnée et la rejeter ? Qui devrait décider de la règle ?
#   La correction permet d'avoir une donnée utilisable, la rejeter ne le permet pas. Le data analyst, en fonction des données et de l'aisance à traiter la correction en masse

# Pourquoi est-il important de compter et d'afficher les rejets plutôt que de les ignorer silencieusement ?
#   ça peut permettre de trouver un point à corriger dans les data, et savoir le nombre de rejet permet de connaître le nombre d'informations perdues

# Racontez en trois phrases la dernière erreur qui vous a bloqué·e aujourd'hui, et comment vous l'avez résolue. Ajoutez-la dans l'onglet « Questions et blocages » du suivi.
#   La bonne utilisation des exceptions. Savoir où et quand on utilise le "try except" tout en restant pertinant.