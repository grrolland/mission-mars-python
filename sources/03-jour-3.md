# Briefing du Jour 3

Ton ordinateur sait répéter et exécuter des fonctions. Il doit maintenant représenter un petit monde : plusieurs objets, plusieurs salles et des directions possibles. Aujourd'hui, tu construis le **moteur d'exploration** de Mission Mars.

> MISSION | Tu as atterri devant la base Ares 7. Les portes répondent, mais la carte et l'inventaire sont hors service. Sans eux, impossible de trouver les outils nécessaires aux réparations.

## Jalons

| Code | Notion | Victoire observable |
|---|---|---|
| J3-A | Liste | Plusieurs objets vivent dans une variable |
| J3-B | `append`, `in`, `len` | L'inventaire évolue sans doublon |
| J3-C | Parcours avec `for` | Chaque objet est affiché proprement |
| J3-D | Dictionnaire | Une salle possède plusieurs informations nommées |
| J3-E | Dictionnaires imbriqués | Une carte relie plusieurs salles |
| J3-F | Fonctions et état | Le joueur se déplace selon la carte |
| J3-G | Tests ciblés | Une direction impossible est gérée |
| J3-FINAL | Explorateur | Trois salles, objets et boucle de commandes |

# Matin — Construire l'inventaire

## Réactivation

Prévois le résultat :

```python
def ajouter_bonus(score):
    return score + 10

score = ajouter_bonus(25)
print(score)
```

Résultat : __________  Rôle de `return` : __________________________

Si tu ne peux pas expliquer la différence entre définition et appel, relis la partie J2-E avant de poursuivre.

## J3-A — Découvrir les listes

Une liste regroupe plusieurs valeurs dans un ordre précis :

```python
inventaire = ["badge", "lampe", "câble"]
print(inventaire)
```

Les crochets `[` et `]` délimitent la liste. Les éléments sont séparés par des virgules.

### Accéder par un indice

```python
print(inventaire[0])
print(inventaire[1])
```

Le premier indice est `0`, pas `1`.

| Indice | 0 | 1 | 2 |
|---|---|---|---|
| Élément | badge | lampe | câble |

`inventaire[-1]` désigne le dernier élément. Essaie, puis explique le résultat :

__________________________________________________________________

### Longueur d'une liste

```python
print(len(inventaire))
```

`len` renvoie le nombre d'éléments. Une liste vide s'écrit `[]` et sa longueur vaut 0.

### Expérience A1 — Limites

Teste `inventaire[3]` avec la liste de trois éléments. Note la dernière ligne de l'erreur :

__________________________________________________________________

Les indices valides vont de 0 à `len(inventaire) - 1`. L'erreur `IndexError` indique qu'un indice sort de cette zone.

### Défi A2 — Équipe spatiale

Crée une liste de quatre prénoms. Affiche :

- l'équipe complète ;
- le premier membre ;
- le dernier membre ;
- le nombre de membres.

Change ensuite le deuxième prénom :

```python
equipe[1] = "Nouveau prénom"
```

Vérifie que la liste a changé sans être recréée.

> VICTOIRE | Une seule variable peut maintenant représenter une collection ordonnée.

## J3-B — Faire évoluer l'inventaire

### Ajouter

```python
inventaire = []
inventaire.append("badge")
inventaire.append("lampe")
print(inventaire)
```

`append` ajoute un élément à la fin et modifie la liste existante.

### Tester la présence

```python
if "badge" in inventaire:
    print("Accès autorisé.")
```

`in` produit un booléen. `not in` teste l'absence.

### Éviter les doublons

```python
objet = "badge"

if objet not in inventaire:
    inventaire.append(objet)
    print("Objet ajouté.")
else:
    print("Objet déjà présent.")
```

### Retirer avec prudence

```python
if "lampe" in inventaire:
    inventaire.remove("lampe")
```

Sans le `if`, `remove` produit une erreur si l'objet est absent.

### Défi B1 — Ramassage sécurisé

Demande le nom d'un objet. Ajoute-le seulement s'il n'est pas déjà présent. Affiche ensuite le nombre d'objets.

Teste : `clé`, `câble`, puis `clé` une seconde fois. Le nombre doit rester égal à 2.

### Défi B2 — Capacité limitée

L'inventaire peut contenir au maximum trois objets. Avant d'ajouter, vérifie à la fois :

- que l'objet n'est pas déjà présent ;
- que `len(inventaire) < 3`.

Prévois trois messages différents : ajouté, doublon, sac plein.

> QUALITE | Un message précis aide l'utilisateur et aide aussi le programmeur à savoir quelle branche a été exécutée.

## J3-C — Parcourir une liste

Pour afficher chaque élément, pas besoin de connaître les indices :

```python
inventaire = ["badge", "lampe", "câble"]

for objet in inventaire:
    print(f"- {objet}")
```

À chaque passage, `objet` prend la valeur de l'élément suivant.

### Affichage d'une liste vide

```python
def afficher_inventaire(inventaire):
    if len(inventaire) == 0:
        print("Inventaire vide.")
    else:
        print("Inventaire :")
        for objet in inventaire:
            print(f"- {objet}")
```

On peut écrire plus directement `if not inventaire:`. Au début, la version avec `len` est plus explicite ; les deux sont correctes.

### Défi C1 — Vérification des modules

Crée une liste de modules : propulsion, radio, navigation, survie. Parcours-la et affiche « Test de … : OK ». Après la boucle, affiche le nombre total de modules.

### Défi C2 — Fonction d'ajout

Écris :

```python
def ajouter_objet(inventaire, objet):
    # Renvoie True si l'objet est ajouté, False sinon.
```

La fonction ne demande pas d'`input` et n'affiche rien. Elle modifie la liste seulement si l'objet est absent et s'il reste de la place. Le programme principal utilise la valeur renvoyée pour choisir son message.

Tests :

```python
sac = []
print(ajouter_objet(sac, "badge"))
print(ajouter_objet(sac, "badge"))
print(sac)
```

Attendus : `True`, puis `False`, puis une liste contenant un seul badge.

> QUALITE | Séparer la règle « peut-on ajouter ? » de l'affichage rend la fonction utilisable avec d'autres messages ou une autre interface.

## J3-MATIN — Gestionnaire d'inventaire

Crée `inventaire.py` avec un menu qui reste actif :

```text
1 - Voir l'inventaire
2 - Ajouter un objet
3 - Retirer un objet
q - Quitter
```

Contraintes :

- l'inventaire commence vide ;
- sa capacité est de quatre objets ;
- un doublon est refusé ;
- retirer un objet absent affiche un message, sans erreur ;
- au moins deux fonctions sont utilisées ;
- la commande inconnue ne ferme pas le programme.

Scénario de validation : afficher vide, ajouter badge et lampe, tenter badge, retirer câble, retirer lampe, afficher, quitter.

> VICTOIRE | Ton inventaire gère maintenant l'ajout, l'absence, les doublons et l'affichage. Sauvegarde-le : ses idées seront reprises dans le jeu final.

[[PAGEBREAK]]

# Après-midi — Représenter la base

## J3-D — Le dictionnaire clé-valeur

Une liste répond bien à « quels objets ? ». Une salle a des informations de rôles différents : nom, description, sorties, objet. Un dictionnaire associe chaque **clé** à une **valeur**.

```python
salle = {
    "nom": "Sas d'entrée",
    "description": "Une porte mène vers le nord.",
    "objet": "badge",
}
```

Accès à une valeur :

```python
print(salle["nom"])
print(salle["objet"])
```

Modification et ajout :

```python
salle["objet"] = "lampe"
salle["danger"] = False
```

Les accolades délimitent le dictionnaire. Chaque entrée s'écrit `clé: valeur`.

### Liste ou dictionnaire ?

| Besoin | Structure adaptée | Raison |
|---|---|---|
| Objets transportés dans l'ordre | liste | suite d'éléments semblables |
| Informations nommées d'une salle | dictionnaire | chaque valeur a un rôle |
| Équipe de prénoms | liste | collection homogène |
| État du joueur | dictionnaire | nom, salle, oxygène, inventaire |

### Clé absente

```python
print(salle["temperature"])
```

Cette clé n'existe pas : Python produit `KeyError`. On peut tester :

```python
if "temperature" in salle:
    print(salle["temperature"])
```

Ou utiliser `.get` avec une valeur par défaut :

```python
print(salle.get("temperature", "inconnue"))
```

### Défi D1 — Fiche de salle

Crée un dictionnaire `serre` avec : nom, description, niveau d'oxygène, danger actif et objet disponible. Affiche une phrase utilisant au moins quatre valeurs.

Modifie ensuite le danger et l'objet comme si le joueur avait réparé et ramassé. Vérifie que l'affichage suit.

> VICTOIRE | Tu accèdes maintenant à une information par son nom plutôt que par une position mystérieuse.

## J3-E — Des dictionnaires imbriqués pour la carte

Une carte est un dictionnaire de salles. Chaque salle est elle-même un dictionnaire :

```python
SALLES = {
    "sas": {
        "nom": "Sas d'entrée",
        "description": "Le corridor se trouve au nord.",
        "sorties": {"nord": "corridor"},
    },
    "corridor": {
        "nom": "Corridor central",
        "description": "Une porte mène au sud vers le sas.",
        "sorties": {"sud": "sas"},
    },
}
```

Lis du centre vers l'extérieur :

```python
print(SALLES["sas"]["nom"])
print(SALLES["sas"]["sorties"]["nord"])
```

Décomposition de la deuxième ligne :

1. `SALLES["sas"]` donne le dictionnaire du sas ;
2. `["sorties"]` donne le dictionnaire de ses directions ;
3. `["nord"]` donne l'identifiant de destination : `"corridor"`.

### Dessiner avant de coder

Carte de départ :

```text
      SERRE
        |
SAS — CORRIDOR
```

Décide des directions cohérentes. Si le corridor est à l'est du sas, le sas est à l'ouest du corridor. Une carte papier évite beaucoup d'erreurs.

### Défi E1 — Ajouter la serre

À la carte à deux salles, ajoute `serre`. Le corridor doit mener au nord vers la serre, et la serre au sud vers le corridor. Chaque salle possède un nom, une description, des sorties et un objet, éventuellement `None`.

Vérifie avec des `print` temporaires :

- le nom de la serre ;
- la destination au nord du corridor ;
- la destination au sud de la serre.

Supprime les `print` de diagnostic quand tout est correct.

> QUALITE | Les identifiants internes (`"serre"`) restent courts et stables. Les noms affichés (`"Serre hydroponique"`) peuvent être plus riches. Ne mélange pas les deux rôles.

## J3-F — Représenter l'état du joueur

Le joueur possède plusieurs informations nommées :

```python
joueur = {
    "nom": "Lina",
    "salle": "sas",
    "oxygene": 10,
    "inventaire": [],
}
```

Le dictionnaire `joueur` évolue ; la carte `SALLES` décrit le monde.

### Observer la salle actuelle

```python
def afficher_salle(joueur, salles):
    identifiant = joueur["salle"]
    salle = salles[identifiant]
    print(f"\n=== {salle['nom']} ===")
    print(salle["description"])
    print("Sorties :")
    for direction in salle["sorties"]:
        print(f"- {direction}")
```

Une boucle sur un dictionnaire parcourt ses clés. Ici, ce sont les directions.

### Se déplacer

```python
def se_deplacer(joueur, salles, direction):
    identifiant = joueur["salle"]
    sorties = salles[identifiant]["sorties"]

    if direction in sorties:
        joueur["salle"] = sorties[direction]
        return True
    return False
```

La fonction modifie la salle du joueur et renvoie si le déplacement a réussi. Elle n'affiche rien : le programme principal choisira le message.

### Tracer un déplacement sur papier

Départ : `joueur["salle"]` vaut `"sas"`. Commande : `"est"`, si l'est mène au corridor.

- `sorties` vaut : _________________________________________________
- la condition vaut : ______________________________________________
- nouvelle salle : _________________________________________________
- valeur renvoyée : ________________________________________________

### Défi F1 — Oxygène de déplacement

Modifie `se_deplacer` pour retirer une unité d'oxygène seulement quand le déplacement est valide. Une direction impossible ne doit rien consommer.

Tests :

1. départ au sas, oxygène 10 ;
2. direction valide : nouvelle salle et oxygène 9 ;
3. direction impossible : même salle et oxygène encore 9.

> QUALITE | Une règle doit avoir un endroit évident. Si l'oxygène est retiré dans plusieurs branches du programme principal, un oubli devient probable.

## J3-G — Ramasser un objet sans modifier la carte

Il serait tentant de remplacer directement `SALLES[id]["objet"]` par `None`. Cela modifie la carte globale. Pour ce projet débutant, tu peux garder dans le joueur la liste des salles déjà fouillées :

```python
joueur = {
    "salle": "sas",
    "oxygene": 10,
    "inventaire": [],
    "objets_pris": [],
}
```

Règle de la fonction `prendre_objet` :

1. trouver l'identifiant de la salle ;
2. lire son objet ;
3. si l'objet vaut `None`, refuser ;
4. si l'identifiant est déjà dans `objets_pris`, refuser ;
5. sinon, ajouter l'objet et l'identifiant ;
6. renvoyer un message utile.

### Pourquoi deux listes ?

`inventaire` contient ce que le joueur transporte. `objets_pris` mémorise les salles déjà vidées. Si un objet est consommé plus tard, la salle ne doit pas le recréer.

### Défi G1 — Écrire `prendre_objet`

Écris la fonction avec les règles ci-dessus. Utilise des retours anticipés pour les refus :

```python
if objet is None:
    return "Rien à prendre ici."
```

Puis traite le succès. Teste : salle avec objet, deuxième prise dans la même salle, salle sans objet.

### Mini-tests ciblés

Tu peux préparer directement un état pour tester sans rejouer :

```python
joueur_test = {
    "salle": "sas",
    "oxygene": 10,
    "inventaire": [],
    "objets_pris": [],
}

print(prendre_objet(joueur_test, SALLES))
print(joueur_test)
```

> VICTOIRE | Tu peux tester une règle avec un état minuscule au lieu de refaire toute l'aventure. C'est un réflexe professionnel.

[[PAGEBREAK]]

# J3-FINAL — L'explorateur de la base

Crée `explorateur.py`. Ce fichier assemble la carte, le joueur, les fonctions et une boucle de commandes.

## Cœur minimum

Le jeu comporte au moins :

- trois salles reliées dans les deux sens ;
- une description et des sorties par salle ;
- un objet dans deux salles ;
- un joueur avec salle, oxygène, inventaire et objets pris ;
- les commandes `nord`, `sud`, `est`, `ouest` selon ta carte ;
- `observer`, `prendre`, `inventaire`, `aide`, `quitter` ;
- une commande inconnue qui ne provoque pas d'erreur ;
- une fin si l'oxygène atteint 0.

## Ordre conseillé dans le fichier

```text
1. Constante d'oxygène
2. Dictionnaire SALLES
3. Fonctions
4. Création du joueur
5. Affichage de départ
6. Boucle principale
7. Message final
```

Demain, ces parties seront placées dans plusieurs fichiers. Aujourd'hui, les garder ensemble facilite l'observation.

## Boucle principale — squelette

Ce squelette montre l'architecture, pas la solution complète :

```python
commande = ""

while commande != "quitter" and joueur["oxygene"] > 0:
    commande = input("Commande > ").strip().lower()

    if commande in ["nord", "sud", "est", "ouest"]:
        # Appeler se_deplacer, afficher le résultat puis la nouvelle salle
    elif commande == "observer":
        # Afficher la salle
    elif commande == "prendre":
        # Appeler prendre_objet
    elif commande == "inventaire":
        # Appeler afficher_inventaire
    elif commande == "aide":
        # Afficher les commandes
    elif commande == "quitter":
        print("Fin de l'exploration.")
    else:
        print("Commande inconnue. Écris 'aide'.")
```

### Construction par incréments

1. Deux salles, `observer`, une direction et `quitter`.
2. Déplacement retour et direction impossible.
3. Troisième salle.
4. Oxygène seulement sur déplacement valide.
5. Inventaire et commande `prendre`.
6. Aide et commande inconnue.
7. Présentation et messages.

Exécute après chaque incrément. Sauvegarde une copie après les incréments 2, 4 et 6.

## Plan de tests

| Test | Actions | Résultat attendu |
|---|---|---|
| Observation | `observer` | nom, description et sorties |
| Aller-retour | direction vers salle 2, direction retour | retour au point initial, -2 oxygène |
| Mur | direction absente | même salle, même oxygène |
| Première prise | aller dans salle avec objet, `prendre` | objet dans inventaire |
| Deuxième prise | `prendre` encore | refus, pas de doublon |
| Vide | `prendre` dans salle sans objet | message clair |
| Commande inconnue | `danser` | aide courte, jeu continue |
| Quitter | `quitter` | fin propre |

## Revue d'architecture

Colorie mentalement ou sur une copie :

- données fixes de la carte ;
- état qui change chez le joueur ;
- fonctions qui appliquent les règles ;
- boucle qui coordonne les commandes.

Si une description de salle est répétée dans plusieurs `if`, replace-la dans `SALLES`. Si la fonction de déplacement contient un `input`, demande-toi si la commande ne devrait pas plutôt venir du programme principal.

## Contrôle qualité

- [ ] Les identifiants de salles sont cohérents partout.
- [ ] Chaque sortie pointe vers une salle qui existe.
- [ ] Les chemins utiles ont un retour.
- [ ] La carte n'est pas modifiée par erreur lors d'une prise.
- [ ] Les fonctions ont un rôle identifiable.
- [ ] Une direction impossible a été testée.
- [ ] Une liste vide a été testée.
- [ ] La boucle possède deux possibilités d'arrêt : quitter et oxygène nul.
- [ ] La version fonctionnelle est sauvegardée.

> VICTOIRE | Fais jouer un camarade pendant deux minutes sans expliquer les commandes, sauf `aide`. S'il peut explorer, prendre un objet et revenir, ton moteur de jeu fonctionne.

# Bonus — Après le cœur minimum

Choisis une amélioration isolée :

- une quatrième salle ;
- une commande `examiner` qui décrit l'objet ;
- un objet utile pour ouvrir une sortie ;
- une alerte quand l'oxygène passe sous 5 ;
- un compteur de déplacements ;
- un score basé sur les objets et l'oxygène.

Règle : crée d'abord `explorateur_stable.py`. Si le bonus casse la version, tu peux revenir au jalon validé.

# Bilan de bord

1. Une liste est adaptée pour ______________________________________
2. Le premier indice d'une liste est ________________________________
3. `append` sert à _________________________________________________
4. `in` renvoie _________________________________________________
5. Un dictionnaire associe _________________________________________
6. Que signifie `SALLES["sas"]["sorties"]["nord"]` ? ______________
7. Pourquoi séparer la carte et l'état du joueur ? ____________________
8. Quel test a révélé une erreur aujourd'hui ? ________________________

Ajoute dans ton auto-évaluation une preuve concernant une collection et une preuve concernant le débogage.

## Transmission pour le dernier jour

Ton explorateur possède le cœur du jeu final. Demain, tu vas répartir le code en **modules**, ajouter les trois réparations, vérifier tous les scénarios, améliorer l'expérience et présenter ta création.

> MISSION | Sauvegarde `explorateur.py` et une version stable. La base est cartographiée ; il reste à la sauver.