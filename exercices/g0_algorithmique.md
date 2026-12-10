--- 01 ---

0) Pour un thé il faut :
    - un contenant supportant des grosses températures pour contenir de l'eau (conseil : casserole, boulloire)
    - de l'eau potable (conseil : eau froide du robinet, Cristalline)
    - un récipient pour se servir en thé (conseil : verre 50 cL)
    - un moyen de faire chauffer l'eau (conseil : bouilloire, plaque chauffante)
    - un sachet de thé (alternative : boule à thé et aromatisation personnel)

1) Verser de l'eau jusqu'à remplir le contenant à 90%.

2) Faire chauffer le contenant jusqu'à ébulition de l'eau.

3) Verser l'eau bouillante dans le récipient à 80%.

4) Ajouter le sachet de thé dans le récipient.

5) Attendre 5 min, que les arômes se mélangent et laisser l'eau baisser en température.

6) Sortir le sachet de récipient.

6) Votre thé est prêt à être consommé !


---

Question de réflexion

1) Rien à redire.

2) L'algorithme ne fonctionne plus.

3) Non, mais l'étape 0 conseil d'avoir du sachet de préparé.

--- 02 ---

1)
|   Entrées | Traitements| Sorties|
|---|---|---|
|   csv     | prix produit + TVA | prix TTC|

2)
|   Entrées | Traitements| Sorties|
|---|---|---|
|   csv     | (prix du produit * nb vente) trier du plus grand au ppt | produits triées du plus grand au ppt|

3)
|   Entrées| Traitements| Sorties|
|---|---|---|
|   csv, objectif CA  | somme des ventes | comparer les ventes avec le CA attendu, indiquer si atteint ou non|

---

Question de réflexion :

Besoin d'avoir accès aux noms des produits, leurs prix et le nombre vendu, et les dates des ventes.
Le manque d'informations.

--- 03 ---

1)
```
DEBUT
    LIRE prix_unitaire
    prix_TTC <- prix_unitaire * (1 + TVA)

    AFFICHER prix_TTC
FIN
```
2)
```
DEBUT
    LIRE liste_montants
    compteur <- 0

    POUR chaque montant DE liste_montants FAIRE
        SI montant >= 20 ALORS
            compteur <- compteur +1
        FIN SI
    FIN POUR

    AFFICHER compteur
FIN
```
3)
```
DEBUT
    LIRE liste_montants
    montant_max <- 0

    POUR chaque montant DE liste_montants
        SI montant > montant_max ALORS
            montant_max <- montant
        FIN SI
    FIN POUR

    AFFICHER montant_max
FIN
```
--- 

Question de réflexion

1) Initialisation à 0.
La valeur max serait à 0 tout du long

2)  1 : Séquence, Variable
    2 : Séquence, Variable, Condition, Répétition
    3 : Séquence, Variable, Condition, Répétition

--- 04 ---
```
DEBUT
    LIRE détails_commandes
    prix_total <- commande_prix
    prix_livraison <- 6,50

    SI commande_lieu == Clermont-Ferrand ALORS
       prix_livraison <- 3

    SINON SI commande_prix >= 60 ALORS
        prix_livraison <- 0
    FIN SI

    AFFICHER commande_prix + livraison
FIN
```
---

Question réflexion

1) 2 losanges. On a 2 conditions à tester. Le prix de la commande et le lieu.

2)
```mermaid
flowchart TD
    A([Début]) --> B[/Lire commande, lieu de livraison/]
    B --> C{Prix commande >= 60 ?}
    C -- Oui --> E[Livraison 0]
    C -- Non --> G{Lieu de livraison == Clermont-Ferrand ?}
    G -- Oui --> H[Livraison 3€]
    G -- Non --> I[Livraison 6,50€]
    E --> F[total = commande + livraison]
    H --> F
    I --> F
    F --> J[/Afficher total/]
    J --> K([Fin])
```
```
DEBUT
    LIRE détails_commandes [Riom,75] ⬅️
    prix_livraison <- 6,50 ⬅️
    prix_total <- 75 ⬅️

    SI Riom == Clermont-Ferrand ALORS
       prix_livraison <- 3
    FIN SI

    SI 75 >= 60 ALORS
        prix_livraison <- 0 ⬅️
    FIN SI
    AFFICHER 75 + 0
FIN

DEBUT
    LIRE détails_commandes [Clermont-Ferrand,40] ⬅️
    prix_livraison <- 6,50 ⬅️
    prix_total <- commande_prix ⬅️

    SI Clermont-Ferrand == Clermont-Ferrand ALORS
       prix_livraison <- 3 ⬅️
    FIN SI

    SI 40 >= 60 ALORS
        prix_livraison <- 0
    FIN SI

    AFFICHER 40 + 3 ⬅️
FIN

DEBUT
    LIRE détails_commandes [Issoire,40]
    prix_livraison <- 6,50 ⬅️
    prix_total <- 40 ⬅️

    SI Issoire == Clermont-Ferrand ALORS
       prix_livraison <- 3
    FIN SI

    SI 40 >= 60 ALORS
        prix_livraison <- 0
    FIN SI

    AFFICHER 40 + 6,50 ⬅️
FIN
```
3) Problème d'algorithme. On peut forcer le texte en minuscule.

--- 05 ---

1)
|étape |q |compteur | sommet|
|---|---|---|---|
|Initialisation	|-|	0  |0|
|Tour 1|	5|	1|	5|
|Tour 2	|0|	1|	5|
|Tour 3	|12|	2|	17|
|Tour 4|	3|	3|	20|
|Tour 5|	0|	3	|20|
|Tour 6	|7|	4|	27|
|Fin boucle|	-	|4	|27|
|Affichage|	6,75|

2) Valeur affichée : 6,75

3) Calcul de moyenne des quantités présentes.

Afin de trier les valeurs qui peuvent perturber un calcul.

Division par 0 -> Probablement une erreure.

---

Début Validation 16h10

Partie A :
1) Vrai, while true
2) Faux, losange
3) Vrai, lui = lui_même + 1
4) Faux ? Si on gère tout, y'a pas de problème. Mais le code s'execute dans l'odre, donc y'a surement des optimisations possibles

Partie B :
1)
```
DEBUT
    LIRE liste_montants
    LIRE objectif

    ca <- 0
    nb_ventes <- 0
    etat_objectif <- "Objectif atteint" 

    POUR chaque montant DE liste_montants FAIRE
        ca <- ca + montant
        nb_ventes <- nb_ventes +1

    FIN POUR

    SI ca < objectif ALORS
        etat_objectif = "Objectif non atteint, il manque {objectif - ca) €"
    FIN SI

    AFFICHER "Nombre de ventes : {nb_ventes}"
    AFFICHER etat_objectif
FIN
```
2)
```mermaid
flowchart TD
    A([Début]) --> B[/Lire objectif, liste_montant/]
    B --> C[ca=0\nnb_ventes=0]
    C --> D{Reste montant ?}
    D -- Oui --> E[Prendre le suivant]
    E --> F[ca = ca + montant\nnb_ventes =nb_ventes + 1]
    F --> D
    D -- Non --> G{Objectif atteint ?}
    G -- Oui --> H[/Afficher "Objectif atteint"/]
    G -- Non --> I[difference = objectif - ca]
    I --> J[/Objectif non atteint, il manque difference € /]
    H --> K[/Afficher nb_ventes/]
    I --> K
    J --> K
    K --> L([Fin])
```
3)
|étapes	|ca	|nb_ventes	|etat_objectif|
|---|---|---|---|
|Initialisation|	0|	0	|Objectif atteint|
|Tour 1|	45	|1|	Objectif atteint|
|Tour 2	|165|	2	|Objectif atteint|
|Tour 3	|195|	3	|Objectif atteint|
|Tour 4	|275|	4	|Objectif atteint|
|Fin Tour	|275|	4	|Objectif atteint|
|Test objectif|	275|	4	|Objectif non atteint, il manque {300 – 275} €|
|Affichage	|Objectif non atteint, il manque 25 €|		

Partie C :

|Je sais...|0 à 3|
|---|---|
|identifier entrées, traitement et sorties|3|
|écrire un pseudo-code avec une condition|3|
|écrire un pseudo-code avec une boucle|3|
|dessiner un logigramme|3|
|faire a trace d'un algorithme|3|

Fin validation 16h55