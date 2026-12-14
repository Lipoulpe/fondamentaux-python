#Application 4.1 - Créer un dictionnaire de prix

# Créez le dictionnaire prix avec : Pommes 3.20, Carottes 2.10, Lentilles vertes 4.20, Miel de montagne 9.90. Affichez-le, puis affichez son nombre de produits.
prix = {"Pommes":3.20,
        "Carottes":2.10,
        "Lentilles vertes":4.20,
        "Miel de montagne":9.90}

print(prix)
print(f"Nombre de produits : {len(prix)}")

# Question de réflexion : comparez avec deux listes produits et prix séparées (guide 3). Quel avantage voyez-vous au dictionnaire ?
#   Pas de répétitions, pas de dépendance à l'ordre des index.

#Application 4.2 - Consulter les prix

# Affichez le prix du miel.
print(f"{prix["Miel de montagne"]:.2f} €")

# Essayez prix["Kiwi"]. Notez l'erreur en commentaire, puis mettez la ligne en commentaire.
#   prix["Kiwi"] -> KeyError: 'Kiwi'

# Affichez le prix du kiwi avec get() et la valeur par défaut "prix inconnu".
print(f"{prix.get("Kiwi","prix inconnu")}")

# Calculez le montant d'une vente de 4 kg de pommes en lisant le prix dans le dictionnaire.
print(f"{prix["Pommes"] * 4:.2f} €")

# Question de réflexion : dans un script qui traite des milliers de ventes, quand préférer get() avec une valeur par défaut ? Quand préférer que le script s'arrête avec une erreur ?
#   En lecture simple, c'est préférable d'avoir une valeur par défaut. Dans le cas d'une manipulation, il vaut mieux une erreur.

#Application 4.3 - Mettre le stock à jour
stock = {"Pommes": 40, "Carottes": 25, "Miel de montagne": 12}

# Une livraison arrive : ajoutez « Jus de pomme » avec 30 bouteilles.
stock["Jus de pomme"] = 30

# 6 kg de pommes sont vendus : diminuez le stock de pommes à partir de sa valeur actuelle.
stock["Pommes"] = stock["Pommes"] - 6

# Le miel est retiré de la vente : supprimez-le avec pop() et affichez la quantité qu'il restait.
retire = stock.pop("Miel de montagne")
print(retire)

# Affichez le stock final.
print(stock)

# Question de réflexion : que se passe-t-il si vous écrivez stock["Jus de pomme"] = 30 deux fois ? Le dictionnaire contient-il deux « Jus de pomme » ?
#   Il ne se passe rien, on remplace la valeur de Jus de pomme par 30.
#   Non, le dictionnaire ne peut contenir qu'une seule clé

#Application 4.4 - Explorer les chiffres d'affaires par catégorie
ca_categories = {"Crèmerie": 338.60, "Épicerie": 307.20, "Boissons": 152.70, "Fruits et légumes": 134.60}

# Affichez la liste des catégories et la liste des montants.
print(list(ca_categories.keys()))
print(list(ca_categories.values()))

# Affichez le total, la catégorie la plus vendue et la moins vendue.
print(f"Total : {sum(ca_categories.values()):.2f} €")
print(f"Plus vendue : {max(ca_categories,key=ca_categories.get)}")
print(f"Moins vendue : {min(ca_categories,key=ca_categories.get)}")

# Calculez la part de la Crèmerie dans le total, affichée avec :.1%.
print(f"Crèmerie : {ca_categories["Crèmerie"] / sum(ca_categories.values()):.1%}")

#Application 4.5 - Manipuler une liste de dictionnaires
ventes = [
    {"id": "V001", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V005", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
]

# Ajoutez une quatrième vente avec append() : V013, Clermont, Miel de montagne, quantité 7, prix 9.90.
ventes.append({"id": "V013", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90})

# Affichez le produit de la dernière vente avec un index négatif.
print(ventes[-1]["produit"])

# Ajoutez une clé "montant" à la première vente, égale à quantité multipliée par prix.
ventes[0]["montant"] = ventes[0]["quantite"] * ventes[0]["prix"]

# Affichez la première vente entière.
print(ventes[0])

# Question de réflexion : pour calculer le montant de toutes les ventes, vous avez dû (ou vous devriez) répéter la même ligne pour chaque vente. Qu'est-ce qui vous manque pour l'automatiser ? Notez votre idée : vous la verrez dans le guide 6.
#   Une boucle.

#Application 4.6 - Compter les valeurs distinctes
clients = ["C12", "C07", "C12", "C33", "C07", "C12", "C41", "C33", "C05"]

# Combien de passages en caisse ? Combien de clients et clientes différents ?
client_unique = set(clients)

print(f"Nombre de passages : {len(clients)}")
print(f"Nombre de client unique : {len(client_unique)}")

# Ajoutez le client "C50" à l'ensemble, puis ajoutez "C12" à nouveau. Combien d'éléments contient l'ensemble ?
client_unique.add("C50")
client_unique.add("C12")

print(f"L'ensemble contient : {len(client_unique)} éléments")

# Retirez "C99" avec discard(), puis avec remove(). Que se passe-t-il dans chaque cas ?
client_unique.discard("C99")
#   client_unique.remove("C99") -> KeyError: 'C99'
#   discard ne renvoie pas d'erreur si valeur absente

# Question de réflexion : « nombre de lignes » et « nombre de valeurs distinctes » : pourquoi ces deux indicateurs sont-ils si souvent confondus dans les rapports ? Donnez un exemple où cette confusion conduirait à une mauvaise décision.
#   Ils sont souvent confondu pour tester la popularité d'un produit ?
#   Si un produit est acheté pleins de fois mais par une seule personne, si le prix augmente, peut-être que cette unique personne n'achèterait plus le produit -> et donc plus aucune vente.

#Application 4.7 - Comparer deux fichiers clients
clients_janvier = {"C05", "C07", "C12", "C33", "C41"}
clients_fevrier = {"C07", "C12", "C50", "C61"}

# Quels clients et clientes sont venus en janvier et en février (clientèle fidèle) ?
print(f"Clients fidèles : {sorted(clients_janvier & clients_fevrier)}")

# Quels clients et clientes sont venus en janvier mais pas en février (clientèle perdue) ?
print(f"Clients perdus : {sorted(clients_janvier - clients_fevrier)}")

# Quels sont les nouveaux clients et nouvelles clientes de février ?
print(f"Nouveaux clients : {sorted(clients_fevrier - clients_janvier)}")

# Combien de clients et clientes différents sur les deux mois ?
print(f"Nombre de client différent : {len(clients_janvier | clients_fevrier)}")

# Calculez le taux de fidélisation : nombre de fidèles divisé par le nombre de clients de janvier, affiché en pourcentage.
fidelisation = len(clients_janvier & clients_fevrier) / len(clients_janvier)
print(f"Fidélisation : {fidelisation:.1%}")

# Question de réflexion : clients_janvier - clients_fevrier et clients_fevrier - clients_janvier donnent-ils le même résultat ? Expliquez avec vos mots.
#   Non. Dans le premier cas, on veut les clients uniques de janvier (on lui supprime ceux de février).
#        Dans le second cas, on veut les clients uniques de février (on lui supprime ceux de janvier).
#        On supprime les doublons, mais on garde les valeurs uniques du mois observé.


#9. Activité de fin de guide : le tableau de bord des stocks
stock_riom = {"Pommes": 30, "Yaourt nature": 48, "Jus de pomme": 24, "Eau gazeuse": 60}
prix = {"Pommes": 3.20, "Yaourt nature": 1.50, "Jus de pomme": 3.50, "Eau gazeuse": 0.90, "Miel de montagne": 9.90}
produits_vendus_riom = ["Yaourt nature", "Jus de pomme", "Pommes", "Eau gazeuse", "Yaourt nature",
                        "Pommes", "Jus de pomme", "Yaourt nature", "Eau gazeuse", "Pommes"]

# Nouveau produit : ajoutez « Miel de montagne » au stock avec 10 pots.
stock_riom["Miel de montagne"] = 10

# Ventes : le magasin a vendu 5 yaourts et 8 jus de pomme. Mettez le stock à jour à partir des valeurs actuelles.
stock_riom["Yaourt nature"] = stock_riom["Yaourt nature"] - 5
stock_riom["Jus de pomme"] = stock_riom["Jus de pomme"] - 8 

# Valeur du stock : calculez la valeur du stock de pommes et celle du stock de miel (quantité multipliée par le prix lu dans prix).
val_pommes = stock_riom["Pommes"] * prix["Pommes"]
val_miel = stock_riom["Miel de montagne"] * prix["Miel de montagne"] 

# Produits distincts : à partir de produits_vendus_riom, affichez le nombre de ventes et le nombre de produits différents vendus.
nb_produits_vendus = len(produits_vendus_riom)
nb_produits_differents = len(set(produits_vendus_riom))

print(f"Nombre de produits vendus : {nb_produits_vendus}")
print(f"Nombre de produits uniques : {nb_produits_differents}")

# Comparaison : affichez les produits du catalogue (prix) qui n'ont jamais été vendus à Riom, puis ceux qui sont en stock et vendus. Indice : set(prix.keys()).
print(f" Jamais vendu à Riom : {set(prix.keys()) - set(produits_vendus_riom)}")
print(f" Stock et vendus : {set(prix.keys() & set(stock_riom.keys()))}")

# Résumé : affichez le stock final, puis le produit le plus stocké avec la recette max(d, key=d.get).
print(f"Stock final : {stock_riom}")
print(f"Produit le plus stocké : {max(stock_riom,key=stock_riom.get)}")

# Questions de réflexion :
# À l'étape 3, vous avez écrit presque la même ligne deux fois. Combien de lignes faudrait-il pour 200 produits ? (Gardez cette frustration en tête : elle sera résolue dans le guide 6.)
#   200 lignes.

# Quelle structure de données avez-vous utilisée pour chaque étape, et pourquoi était-ce la bonne ?
#   Nouveau produit : dictionnaire -> On ajoute un élément avec sa quantité, un couple lié donc dico.
#   Ventes : dictionnaire -> On cherche les valeurs, donc accès via les dico
#   Valeur du stock : dictionnaire -> On cherche les valeurs, donc accès via dico
#   Produits distincts : List et set -> On veut comparer des valeurs présentes et uniques donc besoin de toutes les valeurs et celles uniques
#   Comparaison : set -> On veut comparer la présence d'éléments, donc set
#   Résumé : dictionnaire et set -> On veut afficher un stock et des valeurs uniques.