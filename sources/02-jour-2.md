# Briefing du Jour 2

Hier, ton ordinateur de bord a appris à mémoriser, calculer et décider. Aujourd'hui, tu vas le rendre **endurant** et **réutilisable** : il saura répéter une action, refuser une saisie incorrecte sans s'arrêter et exécuter des fonctions bien séparées.

> MISSION | Le vaisseau approche de Mars. Le sas radio reçoit parfois de mauvaises commandes. Tu dois empêcher l'ordinateur de planter et organiser son code avant l'atterrissage.

## Objectifs et jalons

| Code | Notion | Victoire observable |
|---|---|---|
| J2-A | Boucle `while` | Un compteur évolue puis s'arrête |
| J2-B | Validation | Une mauvaise saisie est redemandée |
| J2-C | Boucle `for` et `range` | Un compte à rebours tient en deux lignes |
| J2-D | Module `random` | Un code secret change à chaque partie |
| J2-E | Fonction | Une action porte un nom et se réutilise |
| J2-F | Paramètre et `return` | Une fonction transforme une donnée |
| J2-G | Décomposition | Plusieurs petites fonctions coopèrent |
| J2-FINAL | Ordinateur de bord | Un menu reste actif jusqu'à `quitter` |

## Redémarrage rapide — 15 minutes

Ouvre `controle_decollage.py` et exécute les cas limites du Jour 1. Si le fichier ne fonctionne plus, utilise le protocole NASA : numéro, attendu, symbole, action unique.

Sans exécuter, prévois :

```python
energie = 25
if energie >= 30:
    print("A")
else:
    print("B")
```

Message prévu : ____________  Pourquoi : ___________________________

# Matin — Répéter sans recopier

## J2-A — La boucle `while`

Une boucle `while` répète son bloc **tant que** sa condition est vraie.

```python
compteur = 1

while compteur <= 3:
    print(f"Étape {compteur}")
    compteur = compteur + 1

print("Boucle terminée")
```

Avant d'exécuter, trace les valeurs :

| Passage | Valeur au début | `compteur <= 3` | Valeur après `+ 1` |
|---|---|---|---|
| 1 | 1 | | |
| 2 | | | |
| 3 | | | |
| Fin | | | — |

Trois éléments rendent cette boucle contrôlable :

1. une valeur initiale : `compteur = 1` ;
2. une condition : `compteur <= 3` ;
3. une mise à jour : `compteur = compteur + 1`.

On peut raccourcir la mise à jour :

```python
compteur += 1
```

Les deux écritures ont le même effet.

> STOP | Une boucle dont la condition reste toujours vraie ne s'arrête pas. Dans PyCharm, utilise le carré rouge **Stop**. Cherche ensuite quelle variable devait changer. Ne ferme pas brutalement tout l'ordinateur.

### Expérience A1 — Une boucle infinie contrôlée

Lis sans lancer :

```python
oxygene = 5
while oxygene > 0:
    print(oxygene)
```

Pourquoi ne s'arrêterait-elle pas ? __________________________________

Ajoute une ligne qui diminue `oxygene` à chaque passage. Exécute et vérifie que la dernière valeur affichée est `1`, puis que la boucle se termine.

### Défi A2 — Transmission répétée

Demande un message et un nombre de répétitions, puis affiche le message exactement ce nombre de fois avec un numéro commençant à 1.

Exemple de comportement, sans imposer la mise en page :

```text
1 - Signal stable
2 - Signal stable
3 - Signal stable
```

Tests : 1 répétition, 4 répétitions et 0 répétition. Pour 0, aucun message numéroté ne doit apparaître.

> VICTOIRE | Tu as remplacé une quantité variable de lignes répétées par une seule boucle.

## J2-B — Redemander une saisie incorrecte

Au Jour 1, une réponse imprévue pouvait arrêter le programme. Commençons par vérifier qu'un texte contient uniquement des chiffres grâce à `.isdigit()` :

```python
reponse = input("Niveau d'oxygène : ")
print(reponse.isdigit())
```

Teste `80`, `huit` et `8.5`. Pour notre intervalle entier de 0 à 100, `.isdigit()` convient.

### Une saisie numérique robuste

```python
reponse = input("Niveau d'oxygène (0 à 100) : ")

while not reponse.isdigit():
    print("Réponse incorrecte : écris un nombre entier.")
    reponse = input("Niveau d'oxygène (0 à 100) : ")

oxygene = int(reponse)
print(f"Valeur enregistrée : {oxygene}")
```

`not` inverse le booléen. La boucle continue tant que la réponse **n'est pas** composée de chiffres.

Mais `999` contient des chiffres tout en sortant de l'intervalle. Il faut vérifier les deux règles. Une méthode progressive :

```python
reponse = input("Niveau (0 à 100) : ")

while not reponse.isdigit() or int(reponse) > 100:
    print("Écris un entier compris entre 0 et 100.")
    reponse = input("Niveau (0 à 100) : ")

niveau = int(reponse)
```

Pourquoi `or` est-il utilisé ? La boucle doit continuer si la forme est incorrecte **ou** si la valeur est trop grande.

> SECURITE | Dans une condition avec `or`, Python s'arrête dès qu'une partie suffit à conclure. Si `reponse.isdigit()` est faux, `int(reponse)` n'est pas évalué ici. L'ordre protège donc la conversion.

### Défi B1 — Sas de pression

Demande une pression entière entre 0 et 10 inclus. Tant que la saisie ne respecte pas la règle, affiche un message et redemande. À la fin, affiche « Pression enregistrée » avec la valeur.

Tests obligatoires dans cet ordre au cours d'une même exécution : `fort`, `-1`, `11`, puis `7`.

Note le nombre de refus : ____________

### Défi B2 — Code jusqu'à réussite

Le bon code est `ARES`. Demande le code tant qu'il est faux. Compte le nombre d'essais et félicite l'utilisateur à la fin.

Décision à prendre : le premier essai doit-il être numéroté 0 ou 1 ? Choisis, puis vérifie que ton affichage correspond à ta décision.

> QUALITE | Avant une boucle, écris en français : « Je répète tant que… ». Si cette phrase n'est pas claire, la condition Python ne le sera probablement pas non plus.

## J2-C — La boucle `for` et `range`

Quand on connaît le nombre de répétitions, `for` est souvent plus lisible :

```python
for numero in range(1, 4):
    print(numero)
```

`range(1, 4)` produit `1`, `2`, `3`. La borne de fin `4` n'est pas incluse.

Observe :

```python
for valeur in range(5):
    print(valeur)
```

Prévision : _______________________________________________________

`range(5)` commence à 0 et s'arrête avant 5.

### Compte à rebours

`range` accepte un pas négatif :

```python
for seconde in range(5, 0, -1):
    print(seconde)
print("Décollage !")
```

Les trois nombres signifient : départ, limite non incluse, pas.

### Défi C1 — Diagnostic des modules

Affiche successivement :

```text
Test du module 1 : OK
Test du module 2 : OK
...
Test du module 6 : OK
Tous les modules répondent.
```

Utilise une boucle et un seul `print` dans son bloc.

### Défi C2 — Paliers d'oxygène

Affiche les valeurs `100`, `90`, `80`, … jusqu'à `0` inclus avec `range`. Le programme doit terminer par une alerte distincte.

> VICTOIRE | Ton compte à rebours peut changer de longueur en modifiant une seule valeur.

[[PAGEBREAK]]

# Après-midi — Donner des noms aux actions

## J2-D — Utiliser un module : `random`

Python est livré avec des modules. Un module regroupe des outils autour d'un sujet. `random` fournit du hasard :

```python
import random

code_secret = random.randint(1, 10)
print(code_secret)
```

`randint(1, 10)` choisit un entier entre 1 et 10, bornes incluses. Relance plusieurs fois.

L'import se place généralement en haut du fichier. Le nom `random.randint` indique la fonction `randint` du module `random`.

### Défi D1 — Fréquence radio

Le programme choisit une fréquence secrète entre 1 et 20. L'utilisateur propose des nombres jusqu'à trouver. Après chaque proposition, le programme répond « trop basse » ou « trop haute ». Compte les essais.

Commence avec une valeur fixe comme `code_secret = 12`. Quand la logique fonctionne, remplace seulement cette ligne par le hasard. Ainsi, le débogage reste prévisible.

Plan en français :

1. choisir le secret ;
2. demander une proposition ;
3. répéter tant que la proposition diffère ;
4. indiquer la direction ;
5. redemander dans la boucle ;
6. féliciter après la boucle.

Tests avec secret fixé à 12 : `5`, `18`, `12`, puis `12` directement.

> QUALITE | Pendant le débogage, contrôler le hasard rend les essais reproductibles. Réintroduis l'aléatoire seulement quand le cœur fonctionne.

## J2-E — Créer une fonction

Une fonction regroupe des instructions sous un nom. Elle est définie avec `def` :

```python
def afficher_bienvenue():
    print("Bienvenue sur le vaisseau Orion.")
    print("Systèmes prêts.")
```

Ce code **définit** la fonction, mais ne l'exécute pas encore. Pour l'appeler :

```python
apparaitre = "Cette ligne n'est pas obligatoire"
afficher_bienvenue()
```

Tu peux supprimer la variable `apparaitre` : elle sert seulement à montrer que l'appel est une instruction séparée.

### Définition et appel

Place un `print("Avant")` avant la définition, puis un `print("Après")` juste avant l'appel. Prévois l'ordre des messages.

Une fonction est utile lorsque :

- l'action porte un nom clair ;
- l'action est réutilisée ;
- elle permet de lire le programme principal comme un plan ;
- elle isole une partie à tester.

### Défi E1 — Séquence d'alerte

Crée une fonction `afficher_alerte()` qui affiche un cadre et deux messages. Appelle-la deux fois. Modifie ensuite un message dans la définition : les deux alertes doivent changer.

> VICTOIRE | Tu as créé ta première instruction personnalisée.

## J2-F — Paramètres et valeur renvoyée

Un paramètre permet à la fonction de recevoir une donnée :

```python
def saluer(nom):
    print(f"Bienvenue, {nom}.")

saluer("Lina")
saluer("Noé")
```

`nom` est le paramètre. `"Lina"` puis `"Noé"` sont les arguments donnés lors des appels.

Une fonction peut calculer et **renvoyer** une valeur :

```python
def calculer_consommation(jours, astronautes):
    consommation = jours * astronautes * 3
    return consommation

besoin_eau = calculer_consommation(5, 2)
print(f"Eau nécessaire : {besoin_eau}")
```

`return` rend le résultat disponible à l'endroit de l'appel. Il termine aussi l'exécution de la fonction.

### `print` n'est pas `return`

Compare :

```python
def doubler_affichage(nombre):
    print(nombre * 2)

resultat = doubler_affichage(4)
print(resultat)
```

Le premier affichage montre `8`, mais la fonction ne renvoie rien : `resultat` vaut `None`.

La version calculatrice :

```python
def doubler(nombre):
    return nombre * 2

resultat = doubler(4)
print(resultat)
```

Utilise `return` quand une autre partie du programme doit réutiliser le résultat.

### Défi F1 — Autonomie en oxygène

Écris une fonction `calculer_autonomie(oxygene, consommation_par_heure)` qui renvoie le nombre d'heures entières disponibles avec `//`.

Tests :

| Appel | Résultat attendu |
|---|---|
| `calculer_autonomie(100, 10)` | 10 |
| `calculer_autonomie(95, 10)` | 9 |
| `calculer_autonomie(30, 8)` | 3 |

Pour le moment, ne teste pas une consommation égale à zéro.

### Défi F2 — Niveau de danger

Crée `determiner_alerte(oxygene)` qui renvoie :

- `"VERT"` à partir de 70 ;
- `"ORANGE"` de 40 à 69 ;
- `"ROUGE"` en dessous de 40.

La fonction ne doit pas demander de saisie. Elle reçoit une valeur et renvoie un texte. Teste les limites `70`, `69`, `40`, `39`.

> QUALITE | Une fonction qui reçoit ses données en paramètres est plus facile à tester qu'une fonction qui demande toujours un `input` caché.

## J2-G — Décomposer au lieu de tout mélanger

Un programme robuste sépare trois responsabilités :

1. **obtenir** une donnée ;
2. **calculer ou décider** ;
3. **afficher** le résultat.

Exemple d'organisation :

```python
def calculer_reserve(initiale, consommation):
    return initiale - consommation


def afficher_reserve(reserve):
    print(f"Réserve restante : {reserve}")


reserve = calculer_reserve(100, 25)
afficher_reserve(reserve)
```

Deux lignes vides séparent habituellement les fonctions. Ce n'est pas obligatoire pour Python, mais cela améliore la lecture.

### Une fonction courte répond à une question

Mauvais signe : une fonction demande le nom, calcule trois ressources, affiche un menu, choisit un secret et fait une boucle de jeu. Il devient difficile de savoir où corriger.

Questions pour découper :

- Quel verbe décrit cette action ?
- Quelles données reçoit-elle ?
- Renvoie-t-elle une valeur ?
- Peut-on la tester sans jouer tout le programme ?

### Défi G1 — Réorganiser le contrôle de décollage

Reprends une **copie** de ton fichier du Jour 1. Crée au moins :

- `afficher_titre()` ;
- `ressources_suffisantes(oxygene, energie)` qui renvoie un booléen ;
- `afficher_compte_a_rebours(depart)`.

Le comportement final doit rester identique. Teste chaque fonction juste après sa définition, puis supprime les appels temporaires quand tout fonctionne.

> SECURITE | Fais une copie avant une réorganisation. Une refactorisation améliore la structure sans changer le comportement ; garder l'ancienne version permet de comparer.

[[PAGEBREAK]]

# J2-FINAL — L'ordinateur de bord

Crée `ordinateur_bord.py`. Il s'agit d'un mini-programme complet et d'un entraînement pour la boucle principale du jeu final.

## Comportement attendu

Après avoir demandé le nom, le programme affiche un menu :

```text
=== ORDINATEUR DE BORD ===
1 - Voir l'oxygène
2 - Consommer de l'oxygène
3 - Lancer un diagnostic
4 - Aide
q - Quitter
```

Il redemande une commande jusqu'à `q`.

- Commande `1` : affiche l'oxygène actuel.
- Commande `2` : demande une quantité entière de 1 à 20, puis la retire sans descendre sous 0.
- Commande `3` : affiche cinq modules numérotés grâce à `for`.
- Commande `4` : réaffiche les commandes.
- Commande inconnue : affiche une aide, sans arrêter le programme.
- Quand l'oxygène atteint 0 : affiche une alerte et termine.

## Architecture minimale

Écris ces fonctions avant la boucle principale :

```python
def afficher_menu():
    # À compléter


def demander_quantite():
    # À compléter : boucle de validation puis return


def lancer_diagnostic():
    # À compléter : boucle for
```

Puis prépare l'état :

```python
oxygene = 100
commande = ""
```

Enfin, utilise une boucle `while` pour coordonner les commandes.

> INDICE | La condition générale peut exprimer : continuer tant que la commande n'est pas `q` et que l'oxygène est supérieur à 0.

## Construction par incréments

### Incrément 1 — Menu qui quitte

Affiche le menu, demande une commande, répète, et arrête avec `q`. Teste avant d'ajouter autre chose.

### Incrément 2 — Consultation et commande inconnue

Ajoute `1`, puis le cas `else`. Teste la suite `1`, `x`, `q`.

### Incrément 3 — Diagnostic

Ajoute `3` avec une fonction et une boucle `for`. Teste `3`, puis `q`.

### Incrément 4 — Consommation validée

Ajoute `2`, la saisie robuste et la mise à jour de l'oxygène. Teste une lettre, 0, 21, puis 10.

### Incrément 5 — Finition

Ajoute le nom de l'astronaute, l'aide et le message final. Relis les noms.

## Plan de tests de validation

| Scénario | Suite de commandes | Observation attendue |
|---|---|---|
| Sortie immédiate | `q` | message de fin, aucune erreur |
| Consultation | `1`, `q` | affiche 100 |
| Erreur utilisateur | `z`, `q` | commande inconnue puis continue |
| Validation | `2`, `abc`, `0`, `21`, `5`, `1`, `q` | refuse trois valeurs, puis affiche 95 |
| Épuisement | plusieurs consommations | ne descend pas sous 0 et termine |

### Éviter une valeur négative

Avant de soustraire, décide :

- soit tu limites la consommation à l'oxygène restant ;
- soit tu refuses une quantité trop grande.

Les deux choix sont acceptables si le message explique clairement la règle. Note ton choix :

__________________________________________________________________

## Revue qualité

- [ ] Chaque fonction a un nom avec un verbe.
- [ ] Une fonction ne mélange pas toutes les responsabilités.
- [ ] Les constantes importantes ont un nom clair.
- [ ] La boucle possède une condition d'arrêt identifiable.
- [ ] Toutes les branches du menu ont été testées.
- [ ] Une commande inconnue ne provoque pas d'erreur.
- [ ] Les messages disent quoi faire ensuite.
- [ ] Une version fonctionnelle a été sauvegardée avant les bonus.

> VICTOIRE | Démonstration attendue : saisis volontairement une mauvaise quantité, corrige-la, lance le diagnostic puis quitte. Ton ordinateur résiste maintenant aux erreurs ordinaires de l'utilisateur.

# Bonus — Après validation seulement

Choisis **un** bonus :

- ajouter une commande qui calcule l'autonomie avec ta fonction ;
- créer un code radio aléatoire à retrouver ;
- compter le nombre total de commandes ;
- proposer une difficulté qui fixe l'oxygène initial à 100, 70 ou 50 ;
- convertir `Q` en `q` grâce à `.lower()`.

Sauvegarde d'abord le cœur sous `ordinateur_bord_stable.py`. Ainsi, une expérience ne détruit pas ta réussite.

# Bilan de bord

Complète sans copier :

1. Une boucle `while` convient quand __________________________________
2. Une boucle `for` convient quand ___________________________________
3. La borne de fin de `range(1, 4)` est-elle affichée ? _______________
4. Une boucle infinie vient souvent de ________________________________
5. `def` sert à _____________________________________________________
6. Un paramètre est _________________________________________________
7. `return` sert à __________________________________________________
8. Pourquoi une petite fonction est-elle plus facile à tester ? _________

Dans le carnet d'auto-évaluation, ajoute une preuve pour une boucle et une fonction.

## Transmission pour demain

Ton programme sait maintenant maintenir une mission en cours. Mais l'astronaute doit transporter plusieurs objets et explorer plusieurs salles. Demain, les **listes** construiront l'inventaire et les **dictionnaires** décriront la base martienne.

> MISSION | Sauvegarde `ordinateur_bord.py` et une version stable. Le moteur de Mission Mars est prêt à recevoir un monde.