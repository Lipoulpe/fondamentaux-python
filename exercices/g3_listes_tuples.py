#Application 3.1 - Créer vos listes

# Créez la liste produits avec : Pommes, Carottes, Miel de montagne, Jus de pomme.
produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]

# Créez la liste quantites avec les quantités vendues correspondantes : 6, 2, 3, 8.
quantites = [6, 2, 3, 8]

# Affichez les deux listes et leur longueur.
print("Produits :", produits)
print("Quantités :", quantites)
print("Longueur de la liste produits :", len(produits))
print("Longueur de la liste quantités :", len(quantites))

# Question de réflexion : le premier produit correspond à la première quantité, le deuxième à la deuxième... Que se passerait-il si on supprimait un élément d'une seule des deux listes ? (Vous découvrirez une meilleure solution dans le guide 4.)
#    On perd le lien entre les 2 listes. ça fait un décalage.


#Application 3.2 - Lire la semaine
jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]

# Affichez le chiffre d'affaires du mercredi.
print(f"Le {jours[2]} son CA est de {ca_journalier[2]}")

# Affichez les chiffres d'affaires des trois derniers jours.
print(f"{ca_journalier[-3]}")

# Affichez une phrase : Samedi : 59.6 €, en n'utilisant que des index négatifs.
print(f"{jours[-1].capitalize()} : {ca_journalier[-1]} €")

# Question de réflexion : pourquoi jours[2] et ca_journalier[2] concernent-ils le même jour ? Qu'est-ce que cela suppose sur la façon dont les deux listes ont été construites ?
#   Ils sont positionnés au même endroit (dans l'ordre). Elles ont étées construites l'une avec l'autre (dépendance)


#Application 3.3 - Gérer le rayon du jour
rayon = ["Pommes", "Carottes", "Lentilles vertes"]

# Ajoutez « Miel de montagne » à la fin.
rayon.append("Miel de montagne")

# Insérez « Fromage de chèvre » en deuxième position.
rayon.insert(2,"Fromage de chèvre")

# Remplacez « Carottes » par « Carottes bio » (utilisez l'index).
rayon[1] = "Carottes bio"

# Supprimez « Lentilles vertes » par sa valeur.
rayon.remove("Lentilles vertes")

# Supprimez le dernier produit avec pop() et affichez le produit retiré.
print(rayon.pop())

# Questions de réflexion :
# À l'étape 3, comment avez-vous trouvé l'index de « Carottes » ? Testez rayon.index("Carottes").
# Essayez rayon.remove("Kiwi"). Que se passe-t-il ? Comment pourriez-vous l'éviter ?

print(rayon.index("Carottes bio"))
#rayon.remove("Kiwi") #list.remove(x): x not in list
#avec un if Kiwi in rayon


#Application 3.4 - Classer les ventes
montants = [19.2, 4.2, 59.4, 33.6, 23.2, 7.5]

# Affichez une copie triée du plus petit au plus grand sans modifier montants, puis vérifiez que montants n'a pas changé.
montants_triées = sorted(montants)
print(f"Montants : {montants}\n" \
      f"Triées : {montants_triées}")

# Triez montants du plus grand au plus petit et affichez les trois plus grosses ventes (slicing).
montants.sort(reverse=True)
print(montants[:3])

# La valeur 23.2 est-elle présente ? À quelle position se trouve-t-elle après le tri ?
print(f"La valeur 23.2 {"présente" if 23.2 in montants[:3] else "n'est pas présente"}")
print(f"La valeur est à la position : {montants.index(23.2)}")

# Question de réflexion : pourquoi print(ventes.sort()) affiche-t-il None ? Quelle erreur un·e débutant·e pourrait-il ou elle faire en écrivant ventes = ventes.sort() ?
#   Il modifie la liste sans renvoyer de valeur
#   Vider la liste. (None)

#Application 3.5 - Analyser les quantités
quantites = [4, 2, 5, 2, 6, 2, 8, 1]

# Affichez le nombre de ventes, la quantité totale, la quantité moyenne (2 décimales), la plus petite et la plus grande quantité.
nb_ventes = len(quantites)
total_quantites = sum(quantites)
moyenne = total_quantites / nb_ventes

print(f"Nombre de ventes : {nb_ventes}")
print(f"Total : {total_quantites:.2f} €")
print(f"Moyenne : {moyenne:.2f} €")
print(f"min : {min(quantites):.2f} €")
print(f"Max : {max(quantites):.2f} €")

# Combien de ventes portent sur exactement 2 articles ?
print(f"Il y a {quantites.count(2)} fois 2 articles")

# Calculez la médiane : triez la liste, puis faites la moyenne des deux valeurs du milieu (la liste a 8 éléments).
quantites.sort()
mediane = (quantites[(nb_ventes//2)-(nb_ventes%2==0)] + quantites[(nb_ventes//2)])/2
print(f"Médiane : {mediane} €")

# Questions de réflexion :
# La moyenne et la médiane sont-elles proches ? Ajoutez une vente exceptionnelle de 60 articles et recalculez les deux. Laquelle a le plus bougé ?
# Pour décrire « une vente typique » au responsable, laquelle des deux utiliseriez-vous, et pourquoi ?

#   0.75 € d'écart, c'est suffisamment proche.
quantites.append(60)
nb_ventes = len(quantites)
total_quantites = sum(quantites)
moyenne = total_quantites / nb_ventes
mediane = (quantites[(nb_ventes//2)-(nb_ventes%2==0)] + quantites[(nb_ventes//2)])/2

print(f"Nouvelle Moyenne = {moyenne} €")
print(f"Nouvelle Médiane : {mediane} €")
#   La moyenne a le plus bougé.
#   La médiane, qui renvoie une valeur plus proche des autres valeurs.


#Application 3.6 - Fusionner deux arrivages

# Créez arrivage_lundi = ["Pommes", "Carottes"] et arrivage_mardi = ["Miel de montagne", "Pommes"].
arrivage_lundi = ["Pommes", "Carottes"]
arrivage_mardi = ["Miel de montagne", "Pommes"]

# Créez arrivages qui contient les deux listes réunies avec +.
arrivages = arrivage_lundi + arrivage_mardi

# Affichez les produits séparés par des virgules avec join().
print(", ".join(arrivages))

# Combien de fois « Pommes » apparaît-il ?
print(f"Pommes apparaît : {arrivages.count("Pommes")} fois")

#Application 3.7 - Manipuler des tuples

# Créez le tuple magasin = ("Issoire", "63500", 2019) (nom, code postal, année d'ouverture). Déballez-le en trois variables et affichez une phrase avec une f-string.
magasin = ("Issoire", "63500", 2019)
nom, code_postal, annee_ouverture = magasin
print(f"Le magasin située à {nom} dans le {code_postal} a ouvert en {annee_ouverture}")

# Essayez de modifier l'année d'ouverture. Copiez le message d'erreur en commentaire.
#magasin[2] = 2020 # 'tuple' object does not support item assignment

# Avec scores_satisfaction = (4, 5, 3, 4, 5, 4, 2), affichez combien de fois la note 4 apparaît, l'index du premier 5, et la note moyenne.
scores_satisfaction = (4, 5, 3, 4, 5, 4, 2)
print(f"Nombre de 4 : {scores_satisfaction.count(4)}")
print(f"Index du premier 5 : {scores_satisfaction.index(5)}")
moyenne = sum(scores_satisfaction) / len(scores_satisfaction)
print(f"{moyenne:.1f}")

# Questions de réflexion :
# Dans quelle situation l'erreur de l'étape 2 est-elle utile plutôt que gênante ?
#   Si on a des valeurs qu'on ne désire pas modifier 

# Le déballage de l'étape 1 fonctionnerait-il avec deux variables seulement ? Testez et notez ce que vous observez.
test_deux_valeurs = ("valeur_une",2)
#nom, code_postal, annee_ouverture = test_deux_valeurs
#   Non ça ne fonctionne pas. ValueError: not enough values to unpack (expected 3, got 2)
#   Il n'y a pas assez de valeur à attribuer.

#9. Activité de fin de guide : les ventes de la semaine
semaine_1 = (62.5, 48.0, 71.2, 55.9, 80.3, 59.6)
semaine_2 = (58.4, 52.1, 69.8, 61.0, 91.7, 64.2)
jours = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi")

# Affichez le chiffre d'affaires total de chaque semaine et l'évolution en pourcentage entre la semaine 1 et la semaine 2 : (total2 - total1) / total1, affiché avec :.1%.
ca_semaine_1 = sum(semaine_1)
ca_semaine_2 = sum(semaine_2)
evolution = (ca_semaine_2 - ca_semaine_1) / ca_semaine_1

print(f"CA semaine 1 : {ca_semaine_1:.2f} €\n" \
      f"CA semaine 2 : {ca_semaine_2:.2f} €\n" \
      f"Evolution : {evolution:.1%}")

# Trouvez le meilleur chiffre d'affaires de la semaine 2 et le jour correspondant (utilisez index() puis le tuple jours).
best_s2 = max(semaine_2)
index_best_S2 = semaine_2.index(best_s2)
print(f"Meilleur jour de la semaine 2 : {jours[index_best_S2]}")

# Convertissez semaine_2 en liste nommée analyse. On vous signale une erreur de saisie : le jeudi valait 66.0 et non 61.0. Corrigez dans analyse (pas dans le tuple).
analyse = list(semaine_2)
analyse[jours.index("jeudi")] = 66.0

# Ajoutez à analyse le chiffre d'affaires du dimanche (ouverture exceptionnelle) : 35.5.
analyse.append(35.5)

# Supprimez de analyse la plus petite valeur (trouvez-la avec min()), puis affichez la moyenne des valeurs restantes.
analyse.remove(min(analyse))
moyenne_analyse = sum(analyse) / len(analyse)
print(f"Moyenne analyse : {moyenne_analyse:.2f} €")

# Affichez les trois meilleurs chiffres d'affaires de analyse, triés du plus grand au plus petit.
print(sorted(analyse,reverse=True)[:3])

# Affichez en une ligne la liste des jours séparés par des tirets, avec join().
print(" - ".join(jours))

# Questions de réflexion :
# Pourquoi a-t-on fait la correction de l'étape 3 dans une copie et non dans le tuple d'origine ? Quel est l'intérêt de garder la donnée brute ?
#   Parce qu'on avait consigne de ne pas le changer. Toujours avoir une valeur de référence

# À l'étape 5, supprimer la plus petite valeur avant de calculer une moyenne : dans quel cas réel est-ce justifié ? Dans quel cas est-ce une manipulation trompeuse ?
#   Si on ajoute une valeure manuellement ?
#   On réduit volontairement la plus petite valeur, ce qui fait augmenter la moyenne.