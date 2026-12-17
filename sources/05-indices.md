# Mode d'emploi du centre d'assistance

Ce document aide à se débloquer **sans donner immédiatement la solution**. Pour chaque problème, les indices vont du plus léger au plus précis.

1. Relis la consigne et la dernière ligne du message d'erreur.
2. Montre le fichier et la ligne concernée.
3. Explique ce que tu attendais.
4. Fais une hypothèse et un seul essai.
5. Si le blocage dure encore, lis l'indice 1 uniquement.
6. Retourne coder avant d'ouvrir l'indice suivant.

> INDICE | Cache la suite de la page avec une feuille. Le bon indice est le plus petit qui te permet de repartir.

## Diagnostic universel

### Le programme ne démarre pas

**Indice 1.** Lis la dernière ligne en rouge. Cherche le type d'erreur.

**Indice 2.** Vérifie la ligne indiquée et celle juste avant : guillemets, parenthèses, `:` et indentation.

**Indice 3.** Commente temporairement les dernières lignes ajoutées. Si le programme repart, réactive-les une par une.

### Le programme attend sans rien faire

**Indice 1.** Regarde si la console contient une question.

**Indice 2.** Clique dans la console, écris une réponse et appuie sur Entrée.

**Indice 3.** Si aucune question n'existe, cherche une boucle dont la condition ne change jamais.

### Le résultat est faux sans message d'erreur

**Indice 1.** Choisis un cas très simple dont tu peux calculer le résultat à la main.

**Indice 2.** Affiche temporairement les variables juste avant la décision.

**Indice 3.** Vérifie l'ordre des opérations, les seuils (`<` ou `<=`) et les branches `if`/`elif`.

### Une fonction semble ignorée

**Indice 1.** Une définition avec `def` crée la fonction ; elle ne l'exécute pas.

**Indice 2.** Cherche un appel avec le nom suivi de parenthèses.

**Indice 3.** Si elle renvoie une valeur, récupère-la : `resultat = ma_fonction(...)`.

[[PAGEBREAK]]

# Indices du Jour 1

## J1-A1 — Bannière de mission

**Indice 1.** Une ligne affichée correspond à un appel de `print`.

**Indice 2.** Le cadre est aussi un texte entre guillemets.

**Indice 3.** Commence par les cinq appels vides de contenu, puis écris les textes un par un. Vérifie que chaque parenthèse et chaque guillemet se ferme.

## J1-B1 — Tableau de bord

**Indice 1.** Crée d'abord toutes les variables en haut du fichier.

**Indice 2.** Le texte utilise des guillemets ; les entiers et décimaux n'en utilisent pas. Un état peut être un booléen `True` ou `False`.

**Indice 3.** Pour une ligne légendée, utilise une f-string : `print(f"Nom de la donnée : {nom_variable}")`.

## J1-C2 — Carte d'identité

**Indice 1.** Il faut quatre appels à `input`, donc quatre variables.

**Indice 2.** Convertis en `int` l'âge et le nombre de missions avant de calculer.

**Indice 3.** Calcule `age_futur` dans une variable séparée, puis affiche chaque information avec une f-string.

## J1-D1 — Réserve de voyage

**Indice 1.** Écris les deux formules en français avant Python.

**Indice 2.** Eau = jours × astronautes × 3. Nourriture = jours × astronautes × 2.

**Indice 3.** Convertis les deux saisies avec `int`, calcule deux variables, puis affiche-les. Si le test 5 jours et 3 astronautes ne donne pas 45 et 30, affiche les deux saisies pour vérifier leur type.

## J1-E2 — Température du réacteur

**Indice 1.** La question est : « température inférieure ou égale à 90 ? ».

**Indice 2.** Utilise `if ... <= 90:` puis `else:`.

**Indice 3.** Les deux `print` sont indentés, chacun dans son bloc. Teste exactement 90 pour vérifier le symbole `<=`.

## J1-F2 — Autorisation complète

**Indice 1.** Écris d'abord le cas où tout est correct avec trois comparaisons reliées par `and`.

**Indice 2.** Pour des refus précis, teste d'abord `oxygene < SEUIL_OXYGENE`, puis l'énergie, puis le code ; le dernier `else` correspond au succès.

**Indice 3.** Le code est du texte. La comparaison est `code != "MARS"` pour détecter l'erreur. Attention à `=` contre `==` ou `!=`.

## J1-G1 — Revue minute et erreurs de l'atelier

**Fragment 1, indice.** Compare lettre par lettre le nom défini et le nom affiché.

**Fragment 2, indice.** Une ligne `if` se termine par un symbole particulier.

**Fragment 3, indice.** Le programme s'exécute ; le problème est la signification du message associée à la comparaison.

## J1-FINAL — Contrôle de décollage

**Indice 1.** Valide d'abord titre, quatre questions et résumé. N'écris aucune condition avant que cette partie fonctionne.

**Indice 2.** Crée `SEUIL_OXYGENE = 50` et `SEUIL_ENERGIE = 30`. Les refus peuvent être une chaîne `if`/`elif`/`elif`/`else`.

**Indice 3.** Ordre possible : oxygène trop bas, énergie trop basse, code différent de MARS, sinon autoriser. Dans le succès, trois `print` peuvent simuler `3`, `2`, `1` avant « Décollage ».

[[PAGEBREAK]]

# Indices du Jour 2

## J2-A2 — Transmission répétée

**Indice 1.** Il faut une variable compteur initialisée avant `while`.

**Indice 2.** Répète tant que `compteur <= nombre_repetitions`.

**Indice 3.** Dans la boucle : affiche le compteur et le message, puis augmente le compteur. Si l'augmentation est hors de la boucle, elle ne l'arrêtera pas.

## J2-B1 — Pression validée

**Indice 1.** Garde d'abord la réponse sous forme de texte.

**Indice 2.** La saisie est incorrecte si elle n'est pas composée de chiffres **ou** si sa valeur convertie dépasse 10.

**Indice 3.** La condition commence par `while not reponse.isdigit() or ...`. Place la conversion de la valeur dans la seconde partie, après le test de forme.

## J2-B2 — Code jusqu'à réussite

**Indice 1.** Demande une première fois avant la boucle.

**Indice 2.** La phrase est : « répéter tant que le code est différent de ARES ».

**Indice 3.** Augmente le nombre d'essais à chaque saisie, y compris la première, ou commence à 1. Redemande le code dans la boucle après le message d'erreur.

## J2-C1 et J2-C2 — `range`

**Indice 1.** La fin de `range` n'est pas incluse.

**Indice 2.** Pour 1 à 6 inclus, la fin vaut 7.

**Indice 3.** Pour descendre de 100 à 0 par 10 : départ 100, limite plus petite que 0, pas -10. La limite peut donc être -1.

## J2-D1 — Fréquence radio

**Indice 1.** Commence avec un secret fixe et une première proposition avant la boucle.

**Indice 2.** Dans la boucle, compare la proposition au secret avec `if proposition < secret`, sinon elle est trop haute.

**Indice 3.** Redemande une proposition à la fin de la boucle. La félicitation vient après la boucle. Quand tout fonctionne, importe `random` et remplace seulement le secret fixe.

## J2-E1 — Séquence d'alerte

**Indice 1.** Les lignes à répéter sont indentées sous `def afficher_alerte():`.

**Indice 2.** Place deux appels non indentés après la définition.

**Indice 3.** Si rien ne s'affiche, cherche `afficher_alerte()` deux fois sous la fonction. Ne place pas les appels à l'intérieur de la fonction, sinon elle s'appellerait elle-même.

## J2-F1 — Calculer l'autonomie

**Indice 1.** La fonction reçoit deux paramètres et renvoie un nombre.

**Indice 2.** Utilise la division entière `//`.

**Indice 3.** La forme tient en deux lignes dans la fonction : ligne `def`, puis `return oxygene // consommation_par_heure` indenté.

## J2-F2 — Niveau de danger

**Indice 1.** Teste d'abord le seuil le plus haut.

**Indice 2.** Après `if oxygene >= 70`, teste `elif oxygene >= 40`. Tout le reste est rouge.

**Indice 3.** Chaque branche peut faire directement `return "VERT"`, `return "ORANGE"` ou `return "ROUGE"`. Les tests se trouvent après la fonction.

## J2-G1 — Réorganisation du décollage

**Indice 1.** Déplace d'abord seulement le titre dans une fonction, puis teste.

**Indice 2.** `ressources_suffisantes` renvoie le résultat d'une comparaison combinée, pas un message.

**Indice 3.** `afficher_compte_a_rebours(depart)` peut utiliser `for valeur in range(depart, 0, -1)` puis afficher « Décollage » après la boucle.

## J2-FINAL — Ordinateur de bord

**Indice 1.** Fais d'abord seulement un menu dans une boucle et la sortie avec `q`.

**Indice 2.** Structure possible : initialiser `oxygene` et `commande`, puis `while commande != "q" and oxygene > 0:`. Dans la boucle, afficher le menu, demander, traiter avec `if`/`elif`/`else`.

**Indice 3.** Pour ne pas descendre sous zéro, tu peux calculer `oxygene = max(0, oxygene - quantite)` ou limiter/refuser avant de soustraire. Teste la fonction de quantité séparément avant de l'appeler dans le menu.

[[PAGEBREAK]]

# Indices du Jour 3

## J3-A2 — Équipe spatiale

**Indice 1.** Une liste de textes utilise crochets, guillemets et virgules.

**Indice 2.** Premier élément : indice 0. Dernier élément : indice -1.

**Indice 3.** Pour remplacer le deuxième élément, utilise l'indice 1 à gauche du signe `=`.

## J3-B1 — Ramassage sécurisé

**Indice 1.** La comparaison utile est `objet not in inventaire`.

**Indice 2.** Ajoute avec `inventaire.append(objet)` seulement dans le bloc de succès.

**Indice 3.** Dans `else`, n'ajoute rien et affiche « déjà présent ». La longueur vient de `len(inventaire)` après la décision.

## J3-B2 — Capacité limitée

**Indice 1.** Il y a deux raisons de refuser : doublon ou capacité atteinte.

**Indice 2.** Teste d'abord le doublon, puis `len(inventaire) >= 3`, puis ajoute dans `else`.

**Indice 3.** L'ordre rend chaque message précis : `if objet in ...`, `elif len(...) >= 3`, `else: append`.

## J3-C1 — Vérification des modules

**Indice 1.** Place les quatre noms dans une liste avant la boucle.

**Indice 2.** Utilise `for module in modules:` puis une f-string dans le bloc.

**Indice 3.** Le nombre total vient de `len(modules)` et s'affiche après la boucle, sans indentation.

## J3-C2 — Fonction d'ajout

**Indice 1.** Le succès exige absence de doublon **et** place disponible.

**Indice 2.** En cas de succès : `append`, puis `return True`. Après ce bloc : `return False`.

**Indice 3.** La fonction modifie directement la liste reçue. Ne crée pas une nouvelle liste à l'intérieur et ne demande aucun `input`.

## J3-D1 — Fiche de salle

**Indice 1.** Choisis des clés de texte comme `"nom"`, `"description"`, `"oxygene"`, `"danger"`, `"objet"`.

**Indice 2.** Les valeurs peuvent avoir des types différents dans un même dictionnaire.

**Indice 3.** Pour modifier : `serre["danger"] = False`. Pour afficher dans une f-string : `{serre['nom']}` avec des guillemets simples à l'intérieur.

## J3-E1 — Ajouter la serre

**Indice 1.** Ajoute une troisième entrée au dictionnaire `SALLES` en respectant virgules et accolades.

**Indice 2.** Dans les sorties du corridor, ajoute `"nord": "serre"`. Dans celles de la serre, ajoute `"sud": "corridor"`.

**Indice 3.** Vérifie les niveaux d'accolades en repliant le dictionnaire dans PyCharm. Chaque salle contient un dictionnaire `sorties` distinct.

## J3-F1 — Oxygène de déplacement

**Indice 1.** La diminution doit être dans le même bloc que le changement de salle.

**Indice 2.** Place `joueur["oxygene"] -= 1` juste avant `return True`.

**Indice 3.** Ne change rien dans le chemin `return False`. Teste l'état du joueur avant et après les deux appels.

## J3-G1 — Prendre un objet

**Indice 1.** Commence par `identifiant = joueur["salle"]` puis lis `objet` dans la carte.

**Indice 2.** Fais deux retours de refus : objet `is None`, puis identifiant déjà dans `objets_pris`.

**Indice 3.** En succès, ajoute l'objet à `inventaire` et l'identifiant à `objets_pris`, puis renvoie un message. Les deux listes ont des contenus différents.

## J3-FINAL — Explorateur

**Indice 1.** Valide d'abord déplacement et sortie entre deux salles. L'inventaire vient ensuite.

**Indice 2.** Dans le traitement, une commande directionnelle appelle `se_deplacer`. Le booléen renvoyé choisit le message. Les autres commandes sont des `elif`.

**Indice 3.** Affiche la salle après un déplacement réussi. Pour `prendre`, affiche directement le message renvoyé par la fonction. La boucle continue tant que la commande n'est pas `quitter` et que l'oxygène reste positif.

[[PAGEBREAK]]

# Indices du Jour 4

## J4-B1 — Séparer en modules

**Indice 1.** Commence par déplacer uniquement les constantes et `SALLES` vers `donnees.py`.

**Indice 2.** En haut de `jeu.py`, importe les noms utilisés : `from donnees import OXYGENE_INITIAL, SALLES`.

**Indice 3.** Place tout ce qui jouait directement dans une fonction `jouer()`. Dans `main.py`, importe cette fonction puis appelle-la sous la condition `if __name__ == "__main__":`.

## Import impossible

**Indice 1.** Lis le nom du module dans l'erreur et compare-le au fichier.

**Indice 2.** Les fichiers doivent être dans le même dossier, et tu dois exécuter le `main.py` de ce dossier.

**Indice 3.** Vérifie qu'aucun dossier ou fichier ne porte le même nom qu'un module importé. Clique droit sur le bon `main.py`, puis Run.

## J4-C1 — Audit des données et réparations incohérentes

**Indice 1.** Compare les identifiants de salle entre `SALLES` et `REPARATIONS`.

**Indice 2.** Compare caractère par caractère le nom de l'objet disponible et le nom de l'outil demandé.

**Indice 3.** Affiche temporairement `joueur["inventaire"]` et `reparation["outil"]` juste avant le test `in`.

## J4-D — Fonction `reparer`

**Indice 1.** Traite les cas d'échec avant le succès.

**Indice 2.** `if identifiant not in REPARATIONS` vient avant l'accès à `REPARATIONS[identifiant]`.

**Indice 3.** Après les deux premiers refus, fais `reparation = REPARATIONS[identifiant]`, puis teste `reparation["outil"] not in joueur["inventaire"]`. Le succès ajoute l'identifiant à `joueur["reparations"]`.

## La victoire n'arrive jamais

**Indice 1.** Affiche le contenu et la longueur de `joueur["reparations"]`.

**Indice 2.** Vérifie qu'une réparation réussie ajoute bien une salle et qu'une seconde ne la duplique pas.

**Indice 3.** `mission_reussie` compare la longueur de cette liste à `len(REPARATIONS)`. Appelle cette fonction dans la condition de boucle et après la boucle.

## L'oxygène diminue mal

**Indice 1.** Cherche toutes les lignes qui modifient `joueur["oxygene"]`.

**Indice 2.** Il devrait exister un endroit principal : le succès de `se_deplacer`.

**Indice 3.** Une direction invalide retourne avant toute diminution. Une commande `observer` ou `inventaire` n'appelle pas `se_deplacer`.

## J4-F — Un test échoue

**Indice 1.** Ne rejoue pas tout. Reproduis l'échec avec le moins d'actions possible.

**Indice 2.** Identifie l'état avant l'action : salle, inventaire, oxygène, réparations.

**Indice 3.** Crée un `joueur_test` minimal et appelle directement la fonction responsable. Affiche l'état avant et après, puis ne change qu'une ligne.

## J4-G — Revue croisée

**Indice 1.** Un retour utile nomme une fonction, une commande ou un scénario.

**Indice 2.** Utilise la forme « Quand je…, j'obtiens…, alors que j'attends… ».

**Indice 3.** Pour la lisibilité : « Dans la fonction…, le nom… pourrait devenir… parce que… ». Donne une priorité, pas dix détails.

## J4-FINAL — Préparer la démonstration

**Indice 1.** Écris les cinq moments de ta présentation sur une feuille.

**Indice 2.** Choisis à l'avance une fonction courte à expliquer et un trajet de démonstration.

**Indice 3.** Garde une copie stable. Si l'extension échoue, présente la version stable et explique l'essai comme une prochaine étape.

# Quand demander une aide humaine

Demande l'enseignant si :

- le même message persiste après les trois indices et deux essais ciblés ;
- PyCharm ne trouve aucun interpréteur ;
- les fichiers ont disparu ou semblent dans un autre dossier ;
- le programme fonctionne dans le terminal mais pas dans PyCharm ;
- tu ne comprends pas ce que la consigne cherche à faire apprendre.

Formule :

```text
Je travaille sur : ______________________
Je voulais obtenir : ____________________
J'obtiens : _____________________________
J'ai essayé : ___________________________
Mon hypothèse : _________________________
```

> VICTOIRE | Utiliser un indice avec méthode n'est pas tricher. Copier sans comprendre retire le problème ; un bon indice te rend le problème à nouveau accessible.