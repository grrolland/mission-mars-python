# Comment utiliser les corrigés

Une solution devient utile après une tentative, une comparaison et une explication. Pour chaque activité :

1. exécute d'abord ton propre code ;
2. compare le comportement, pas seulement les caractères ;
3. repère une différence importante ;
4. explique pourquoi elle change le résultat ;
5. referme le corrigé et réécris la partie comprise.

Les solutions proposées ne sont pas toujours les seules. Une variante est correcte si elle respecte le cahier des charges, les cas limites et la lisibilité attendue.

> QUALITE | Ne remplace pas automatiquement un programme fonctionnel par celui du corrigé. Améliore seulement ce que tu peux expliquer.

# Corrigés du Jour 1

## J1-A1 — Bannière

```python
print("================================")
print("          MISSION MARS")
print("          Base Ares 7")
print("Statut : liaison établie")
print("================================")
```

Chaque ligne affichée possède son propre appel. Une autre largeur ou un autre symbole de cadre est valable.

## J1-B1 — Tableau de bord

```python
nom_astronaute = "Lina"
numero_mission = 7
niveau_oxygene = 84
temperature_exterieure = -63.5
radio_active = True

print(f"Astronaute : {nom_astronaute}")
print(f"Mission : {numero_mission}")
print(f"Oxygène : {niveau_oxygene} %")
print(f"Température extérieure : {temperature_exterieure} °C")
print(f"Radio active : {radio_active}")
```

Les noms indiquent l'unité ou le rôle. Les valeurs utilisent `str`, `int`, `float` et `bool`.

## J1-C2 — Carte d'identité

```python
prenom = input("Prénom : ")
age = int(input("Âge : "))
planete_preferee = input("Planète préférée : ")
nombre_missions = int(input("Nombre de missions réalisées : "))

age_dans_cinq_ans = age + 5

print("\n=== CARTE D'ASTRONAUTE ===")
print(f"Nom : {prenom}")
print(f"Âge : {age} ans")
print(f"Planète préférée : {planete_preferee}")
print(f"Missions : {nombre_missions}")
print(f"Âge dans cinq ans : {age_dans_cinq_ans} ans")
```

Les deux données utilisées comme nombres sont converties. La ligne vide sépare saisie, calcul et affichage.

## J1-D1 — Réserves

```python
jours = int(input("Durée du trajet en jours : "))
astronautes = int(input("Nombre d'astronautes : "))

besoin_eau = jours * astronautes * 3
besoin_nourriture = jours * astronautes * 2

print(f"Eau nécessaire : {besoin_eau} unités")
print(f"Nourriture nécessaire : {besoin_nourriture} unités")
```

Le test avec zéro vérifie une limite naturelle : aucune journée ne doit demander de ressources.

## J1-E2 — Température

```python
temperature = int(input("Température du réacteur : "))

if temperature <= 90:
    print("Température normale.")
else:
    print("Alerte : température trop élevée.")
```

Avec 90, la première branche est choisie grâce au symbole `<=`.

## J1-F2 — Autorisation précise

```python
SEUIL_OXYGENE = 50
SEUIL_ENERGIE = 30
CODE_ATTENDU = "MARS"

oxygene = int(input("Oxygène (0 à 100) : "))
energie = int(input("Énergie (0 à 100) : "))
code = input("Code de mission : ")

if oxygene < SEUIL_OXYGENE:
    print("Refus : niveau d'oxygène insuffisant.")
elif energie < SEUIL_ENERGIE:
    print("Refus : niveau d'énergie insuffisant.")
elif code != CODE_ATTENDU:
    print("Refus : code de mission incorrect.")
else:
    print("Autorisation complète : décollage possible.")
```

Cette version annonce une raison à la fois. Si plusieurs problèmes existent, elle annonce le premier dans l'ordre. Une version qui construit une liste de toutes les raisons serait un bonus.

## J1-G1 — Revue minute et diagnostic

Une amélioration de lisibilité acceptable consiste à remplacer `n`, `e` et `OK` par `niveau_oxygene`, `niveau_energie` et un message qui explique la décision. Le comportement reste identique, mais un camarade peut répondre plus vite aux questions sur les variables et les branches.

### Correction des trois fragments

Fragment 1 : `non` n'est pas défini. Il faut `nom`.

```python
nom = "Nora"
print(f"Bienvenue {nom}")
```

Fragment 2 : il manque `:` après la condition.

```python
energie = 40
if energie >= 30:
    print("Énergie suffisante")
```

Fragment 3 : la syntaxe fonctionne, mais le message est inversé.

```python
oxygene = 20
if oxygene < 50:
    print("Décollage refusé")
else:
    print("Décollage autorisé")
```

Le troisième cas montre pourquoi exécuter sans erreur ne suffit pas : un test doit vérifier le sens.

## J1-FINAL — Contrôle de décollage

```python
SEUIL_OXYGENE = 50
SEUIL_ENERGIE = 30
CODE_ATTENDU = "MARS"

print("================================")
print("      CONTRÔLE DE DÉCOLLAGE")
print("================================")

nom = input("Nom de l'astronaute : ")
oxygene = int(input("Oxygène (0 à 100) : "))
energie = int(input("Énergie (0 à 100) : "))
code = input("Code de mission : ")

print("\n--- Résumé ---")
print(f"Astronaute : {nom}")
print(f"Oxygène : {oxygene} %")
print(f"Énergie : {energie} %")

if oxygene < SEUIL_OXYGENE:
    print("Décollage refusé : oxygène insuffisant.")
elif energie < SEUIL_ENERGIE:
    print("Décollage refusé : énergie insuffisante.")
elif code != CODE_ATTENDU:
    print("Décollage refusé : code incorrect.")
else:
    print(f"Décollage autorisé pour {nom}.")
    print("3")
    print("2")
    print("1")
    print("Décollage ! Direction Mars.")
```

Les seuils sont définis une seule fois. Les cas les plus précis sont testés avant le succès final.

[[PAGEBREAK]]

# Corrigés du Jour 2

## J2-A2 — Transmission répétée

```python
message = input("Message à transmettre : ")
nombre_repetitions = int(input("Nombre de répétitions : "))
compteur = 1

while compteur <= nombre_repetitions:
    print(f"{compteur} - {message}")
    compteur += 1
```

Avec zéro répétition, la condition est fausse dès le début. Le bloc n'est jamais exécuté.

## J2-B1 — Pression validée

```python
reponse = input("Pression de 0 à 10 : ")

while not reponse.isdigit() or int(reponse) > 10:
    print("Réponse incorrecte.")
    reponse = input("Pression de 0 à 10 : ")

pression = int(reponse)
print(f"Pression enregistrée : {pression}")
```

`-1` n'est pas accepté par `isdigit`, ce qui convient ici. La conversion est réalisée seulement si la forme est numérique.

## J2-B2 — Code jusqu'à réussite

```python
CODE_ATTENDU = "ARES"
essais = 1
code = input("Code du sas : ")

while code != CODE_ATTENDU:
    print("Code incorrect.")
    essais += 1
    code = input("Code du sas : ")

print(f"Sas ouvert en {essais} essai(s).")
```

Le premier essai est compté en initialisant à 1. Une autre organisation peut commencer à 0 et augmenter immédiatement après chaque saisie.

## J2-C1 et J2-C2 — Boucles `for`

```python
for numero in range(1, 7):
    print(f"Test du module {numero} : OK")
print("Tous les modules répondent.")
```

```python
for oxygene in range(100, -1, -10):
    print(f"Oxygène : {oxygene} %")
print("Alerte : réserve épuisée.")
```

La borne `-1` n'est pas produite ; elle permet d'inclure 0 avec un pas négatif.

## J2-D1 — Fréquence radio

```python
import random

frequence_secrete = random.randint(1, 20)
essais = 1
proposition = int(input("Fréquence entre 1 et 20 : "))

while proposition != frequence_secrete:
    if proposition < frequence_secrete:
        print("Fréquence trop basse.")
    else:
        print("Fréquence trop haute.")

    essais += 1
    proposition = int(input("Nouvelle fréquence : "))

print(f"Fréquence trouvée en {essais} essai(s) !")
```

Pour déboguer, remplacer temporairement l'appel aléatoire par `frequence_secrete = 12` rend les essais reproductibles.

## J2-E1 — Fonction d'alerte

```python
def afficher_alerte():
    print("==============================")
    print("ALERTE : vérifier les systèmes")
    print("==============================")


# Les appels commencent au bord gauche : ils ne sont pas dans la fonction.
afficher_alerte()
afficher_alerte()
```

Les deux appels sont volontairement hors du bloc indenté. Une indentation accidentelle au niveau principal provoquerait une erreur au lieu d'exécuter la fonction.

## J2-F1 — Autonomie

```python
def calculer_autonomie(oxygene, consommation_par_heure):
    return oxygene // consommation_par_heure


print(calculer_autonomie(100, 10))
print(calculer_autonomie(95, 10))
print(calculer_autonomie(30, 8))
```

La division entière donne un nombre d'heures complètes. Une consommation nulle demanderait une règle supplémentaire avant la division.

## J2-F2 — Niveau de danger

```python
def determiner_alerte(oxygene):
    if oxygene >= 70:
        return "VERT"
    if oxygene >= 40:
        return "ORANGE"
    return "ROUGE"


print(determiner_alerte(70))
print(determiner_alerte(69))
print(determiner_alerte(40))
print(determiner_alerte(39))
```

Les `return` terminent la fonction. Les `elif` seraient également corrects.

## J2-G1 — Fonctions du décollage

```python
def afficher_titre():
    print("=== CONTRÔLE DE DÉCOLLAGE ===")


def ressources_suffisantes(oxygene, energie):
    return oxygene >= 50 and energie >= 30


def afficher_compte_a_rebours(depart):
    for valeur in range(depart, 0, -1):
        print(valeur)
    print("Décollage !")


# Le programme principal commence au bord gauche.
afficher_titre()
oxygene = int(input("Oxygène : "))
energie = int(input("Énergie : "))

if ressources_suffisantes(oxygene, energie):
    afficher_compte_a_rebours(3)
else:
    print("Ressources insuffisantes.")
```

Le calcul est séparé de l'affichage, ce qui permet de tester `ressources_suffisantes(50, 30)` directement. Les appels du programme principal ne sont pas indentés sous une fonction.

## J2-FINAL — Ordinateur de bord

```python
def afficher_menu():
    print("\n=== ORDINATEUR DE BORD ===")
    print("1 - Voir l'oxygène")
    print("2 - Consommer de l'oxygène")
    print("3 - Lancer un diagnostic")
    print("4 - Aide")
    print("q - Quitter")


def demander_quantite():
    reponse = input("Quantité à consommer (1 à 20) : ")
    while (
        not reponse.isdigit()
        or int(reponse) < 1
        or int(reponse) > 20
    ):
        print("Écris un entier de 1 à 20.")
        reponse = input("Quantité à consommer (1 à 20) : ")
    return int(reponse)


def lancer_diagnostic():
    for numero in range(1, 6):
        print(f"Module {numero} : OK")
    print("Diagnostic terminé.")


nom = input("Nom de l'astronaute : ")
oxygene = 100
commande = ""

while commande != "q" and oxygene > 0:
    afficher_menu()
    commande = input("Commande : ").strip().lower()

    if commande == "1":
        print(f"Oxygène : {oxygene} %")
    elif commande == "2":
        quantite = demander_quantite()
        oxygene = max(0, oxygene - quantite)
        print(f"Oxygène restant : {oxygene} %")
    elif commande == "3":
        lancer_diagnostic()
    elif commande == "4":
        afficher_menu()
    elif commande == "q":
        print("Arrêt demandé.")
    else:
        print("Commande inconnue. Choisis 1, 2, 3, 4 ou q.")

if oxygene == 0:
    print("Alerte : réserve d'oxygène épuisée.")
else:
    print(f"À bientôt, {nom}.")
```

`max(0, ...)` empêche une valeur négative. La validation protège `int` avant conversion.

[[PAGEBREAK]]

# Corrigés du Jour 3

## J3-A2 — Équipe

```python
equipe = ["Lina", "Noé", "Sam", "Inès"]
print(equipe)
print(equipe[0])
print(equipe[-1])
print(len(equipe))

equipe[1] = "Alex"
print(equipe)
```

L'indice `1` désigne le deuxième élément.

## J3-B1 et J3-B2 — Ajout sécurisé

Sans capacité :

```python
inventaire = []
objet = input("Objet trouvé : ")

if objet not in inventaire:
    inventaire.append(objet)
    print("Objet ajouté.")
else:
    print("Objet déjà présent.")

print(f"Nombre d'objets : {len(inventaire)}")
```

Avec capacité :

```python
if objet in inventaire:
    print("Objet déjà présent.")
elif len(inventaire) >= 3:
    print("Inventaire plein.")
else:
    inventaire.append(objet)
    print("Objet ajouté.")
```

L'ordre permet d'annoncer le doublon même lorsque le sac est plein.

## J3-C1 — Vérification des modules

```python
modules = ["propulsion", "radio", "navigation", "survie"]

for module in modules:
    print(f"Test de {module} : OK")

print(f"Nombre de modules : {len(modules)}")
```

La boucle travaille directement sur les éléments ; aucun indice n'est nécessaire.

## J3-C2 — Fonction d'ajout

```python
def ajouter_objet(inventaire, objet):
    if objet not in inventaire and len(inventaire) < 3:
        inventaire.append(objet)
        return True
    return False


sac = []
print(ajouter_objet(sac, "badge"))
print(ajouter_objet(sac, "badge"))
print(sac)
```

La liste est modifiée directement. La valeur booléenne permet au programme appelant de choisir son message.

## Gestionnaire d'inventaire du matin

```python
def afficher_inventaire(inventaire):
    if len(inventaire) == 0:
        print("Inventaire vide.")
    else:
        print("Inventaire :")
        for objet in inventaire:
            print(f"- {objet}")


def ajouter_objet(inventaire, objet):
    if objet in inventaire:
        return "Objet déjà présent."
    if len(inventaire) >= 4:
        return "Inventaire plein."
    inventaire.append(objet)
    return "Objet ajouté."


def retirer_objet(inventaire, objet):
    if objet not in inventaire:
        return "Objet absent."
    inventaire.remove(objet)
    return "Objet retiré."


inventaire = []
commande = ""

while commande != "q":
    print("\n1 - Voir  2 - Ajouter  3 - Retirer  q - Quitter")
    commande = input("Commande : ").strip().lower()

    if commande == "1":
        afficher_inventaire(inventaire)
    elif commande == "2":
        objet = input("Objet à ajouter : ").strip().lower()
        print(ajouter_objet(inventaire, objet))
    elif commande == "3":
        objet = input("Objet à retirer : ").strip().lower()
        print(retirer_objet(inventaire, objet))
    elif commande == "q":
        print("Inventaire fermé.")
    else:
        print("Commande inconnue.")
```

## J3-D1 — Fiche de salle

```python
serre = {
    "nom": "Serre hydroponique",
    "description": "Des plantes poussent sous une lumière rouge.",
    "oxygene": 42,
    "danger": True,
    "objet": "cellule d'énergie",
}

print(f"Lieu : {serre['nom']}")
print(serre["description"])
print(f"Oxygène : {serre['oxygene']} %")
print(f"Danger actif : {serre['danger']}")
print(f"Objet : {serre['objet']}")

serre["danger"] = False
serre["objet"] = None
```

`None` représente ici l'absence d'objet.

## J3-E1 — Carte de trois salles

```python
SALLES = {
    "sas": {
        "nom": "Sas d'entrée",
        "description": "Le corridor est à l'est.",
        "sorties": {"est": "corridor"},
        "objet": "badge",
    },
    "corridor": {
        "nom": "Corridor central",
        "description": "Le sas est à l'ouest et la serre au nord.",
        "sorties": {"ouest": "sas", "nord": "serre"},
        "objet": None,
    },
    "serre": {
        "nom": "Serre hydroponique",
        "description": "Le corridor est au sud.",
        "sorties": {"sud": "corridor"},
        "objet": "cellule d'énergie",
    },
}
```

Toutes les destinations (`corridor`, `sas`, `serre`) existent comme clés de `SALLES`.

## J3-F1 — Déplacement avec oxygène

```python
def se_deplacer(joueur, salles, direction):
    identifiant = joueur["salle"]
    sorties = salles[identifiant]["sorties"]

    if direction in sorties:
        joueur["salle"] = sorties[direction]
        joueur["oxygene"] -= 1
        return True
    return False
```

La diminution se trouve uniquement dans le chemin de succès.

## J3-G1 — Prendre un objet

```python
def prendre_objet(joueur, salles):
    identifiant = joueur["salle"]
    objet = salles[identifiant]["objet"]

    if objet is None:
        return "Rien à prendre ici."
    if identifiant in joueur["objets_pris"]:
        return "Tu as déjà pris cet objet."

    joueur["inventaire"].append(objet)
    joueur["objets_pris"].append(identifiant)
    return f"Objet ajouté : {objet}."
```

La carte reste inchangée. L'historique empêche une seconde prise.

## J3-FINAL — Explorateur en un fichier

```python
OXYGENE_INITIAL = 10

SALLES = {
    "sas": {
        "nom": "Sas d'entrée",
        "description": "Le corridor est à l'est.",
        "sorties": {"est": "corridor"},
        "objet": "badge",
    },
    "corridor": {
        "nom": "Corridor central",
        "description": "Le sas est à l'ouest et la serre au nord.",
        "sorties": {"ouest": "sas", "nord": "serre"},
        "objet": None,
    },
    "serre": {
        "nom": "Serre hydroponique",
        "description": "Le corridor est au sud.",
        "sorties": {"sud": "corridor"},
        "objet": "cellule d'énergie",
    },
}


def afficher_salle(joueur):
    salle = SALLES[joueur["salle"]]
    print(f"\n=== {salle['nom']} ===")
    print(salle["description"])
    print("Sorties : " + ", ".join(salle["sorties"]))
    print(f"Oxygène : {joueur['oxygene']}")


def se_deplacer(joueur, direction):
    sorties = SALLES[joueur["salle"]]["sorties"]
    if direction not in sorties:
        return False
    joueur["salle"] = sorties[direction]
    joueur["oxygene"] -= 1
    return True


def prendre_objet(joueur):
    identifiant = joueur["salle"]
    objet = SALLES[identifiant]["objet"]
    if objet is None:
        return "Rien à prendre ici."
    if identifiant in joueur["objets_pris"]:
        return "Objet déjà pris."
    joueur["inventaire"].append(objet)
    joueur["objets_pris"].append(identifiant)
    return f"Objet ajouté : {objet}."


def afficher_inventaire(joueur):
    if joueur["inventaire"]:
        print("Inventaire : " + ", ".join(joueur["inventaire"]))
    else:
        print("Inventaire vide.")


def afficher_aide():
    print("Commandes : nord, sud, est, ouest, observer,")
    print("            prendre, inventaire, aide, quitter")


joueur = {
    "salle": "sas",
    "oxygene": OXYGENE_INITIAL,
    "inventaire": [],
    "objets_pris": [],
}
commande = ""

afficher_aide()
afficher_salle(joueur)

while commande != "quitter" and joueur["oxygene"] > 0:
    commande = input("\nCommande > ").strip().lower()

    if commande in ["nord", "sud", "est", "ouest"]:
        if se_deplacer(joueur, commande):
            afficher_salle(joueur)
        else:
            print("Impossible d'aller par là.")
    elif commande == "observer":
        afficher_salle(joueur)
    elif commande == "prendre":
        print(prendre_objet(joueur))
    elif commande == "inventaire":
        afficher_inventaire(joueur)
    elif commande == "aide":
        afficher_aide()
    elif commande == "quitter":
        print("Fin de l'exploration.")
    else:
        print("Commande inconnue. Écris 'aide'.")

if joueur["oxygene"] == 0:
    print("Oxygène épuisé.")
```

Ce jalon garde encore toutes les parties dans un fichier. Le Jour 4 conserve le comportement et améliore l'architecture.

[[PAGEBREAK]]

# Corrigé final du Jour 4

La version ci-dessous correspond aux fichiers fournis dans `corriges_code/mission_mars/`. Exécuter `main.py` suffit.

## J4-B1 — Déplacer sans casser

La séparation réussie conserve le comportement du Jour 3 avec trois fichiers : `main.py` importe `jouer` depuis `jeu.py`, et `jeu.py` importe les constantes et dictionnaires depuis `donnees.py`. Après chaque déplacement de code, relancer le scénario d'audit permet de vérifier qu'aucune règle n'a changé.

## J4-C1 — Audit des données

Ces contrôles temporaires doivent s'exécuter sans erreur avant d'être retirés :

```python
from donnees import REPARATIONS, SALLES

assert "serre" in SALLES
assert "serre" in REPARATIONS
assert SALLES["serre"]["objet"] == "cellule d'énergie"
assert REPARATIONS["serre"]["outil"] == "clé plate"
print("Audit des données réussi.")
```

## `donnees.py`

```python
"""Données fixes du jeu Mission Mars."""

OXYGENE_INITIAL = 18

SALLES = {
    "sas": {
        "nom": "Sas d'entrée",
        "description": "La porte extérieure est verrouillée.",
        "sorties": {"nord": "corridor"},
        "objet": "badge de commandement",
    },
    "corridor": {
        "nom": "Corridor central",
        "description": "Des voyants rouges clignotent.",
        "sorties": {
            "sud": "sas",
            "est": "serre",
            "ouest": "atelier",
            "nord": "controle",
        },
        "objet": "câble de données",
    },
    "serre": {
        "nom": "Serre hydroponique",
        "description": "La pompe à oxygène est arrêtée.",
        "sorties": {"ouest": "corridor"},
        "objet": "cellule d'énergie",
    },
    "atelier": {
        "nom": "Atelier de maintenance",
        "description": "Le robot attend une nouvelle énergie.",
        "sorties": {"est": "corridor"},
        "objet": "clé plate",
    },
    "controle": {
        "nom": "Salle de contrôle",
        "description": "L'antenne ne transmet plus.",
        "sorties": {"sud": "corridor"},
        "objet": None,
    },
}

REPARATIONS = {
    "serre": {
        "nom": "pompe à oxygène",
        "outil": "clé plate",
    },
    "atelier": {
        "nom": "robot de maintenance",
        "outil": "cellule d'énergie",
    },
    "controle": {
        "nom": "antenne de communication",
        "outil": "câble de données",
    },
}
```

Les données ne demandent aucune saisie et ne lancent aucune partie. Ajouter une salle se fait principalement ici.

## Début de `jeu.py`

```python
"""Fonctions qui font fonctionner Mission Mars."""

from donnees import OXYGENE_INITIAL, REPARATIONS, SALLES


def initialiser_joueur(nom):
    return {
        "nom": nom,
        "salle": "sas",
        "oxygene": OXYGENE_INITIAL,
        "inventaire": [],
        "objets_pris": [],
        "reparations": [],
    }


def afficher_etat(joueur):
    salle = SALLES[joueur["salle"]]
    print("\n" + "=" * 54)
    print(f"Lieu : {salle['nom']} | Oxygène : {joueur['oxygene']}")
    print(salle["description"])
    print("Sorties : " + ", ".join(salle["sorties"]))
    print(f"Réparations : {len(joueur['reparations'])}/{len(REPARATIONS)}")


def se_deplacer(joueur, direction):
    sorties = SALLES[joueur["salle"]]["sorties"]
    if direction not in sorties:
        return "Impossible d'aller par là. Observe les sorties."

    joueur["salle"] = sorties[direction]
    joueur["oxygene"] -= 1
    return f"Tu te diriges vers {SALLES[joueur['salle']]['nom']}."
```

`initialiser_joueur` garantit que toutes les clés existent. `se_deplacer` garde la règle de consommation à un seul endroit.

## Inventaire dans `jeu.py`

```python
def prendre_objet(joueur):
    identifiant = joueur["salle"]
    objet = SALLES[identifiant]["objet"]

    if objet is None:
        return "Il n'y a rien à prendre ici."
    if identifiant in joueur["objets_pris"]:
        return "Tu as déjà pris l'objet de cette salle."

    joueur["inventaire"].append(objet)
    joueur["objets_pris"].append(identifiant)
    return f"Objet ajouté à l'inventaire : {objet}."


def afficher_inventaire(joueur):
    if joueur["inventaire"]:
        print("Inventaire : " + ", ".join(joueur["inventaire"]))
    else:
        print("Inventaire vide.")
```

La fonction d'action renvoie un message ; l'affichage de collection reste une petite procédure séparée.

## Réparations et victoire dans `jeu.py`

```python
def reparer(joueur):
    identifiant = joueur["salle"]
    if identifiant not in REPARATIONS:
        return "Aucun équipement à réparer ici."
    if identifiant in joueur["reparations"]:
        return "Cet équipement est déjà réparé."

    reparation = REPARATIONS[identifiant]
    outil = reparation["outil"]
    if outil not in joueur["inventaire"]:
        return f"Il te faut : {outil}."

    joueur["reparations"].append(identifiant)
    return f"Réparation réussie : {reparation['nom']} !"


def mission_reussie(joueur):
    return len(joueur["reparations"]) == len(REPARATIONS)


def calculer_score(joueur):
    reparations = len(joueur["reparations"]) * 100
    oxygene = joueur["oxygene"] * 10
    return reparations + oxygene
```

Les retours anticipés rendent les cas de refus lisibles. Le succès vient seulement après toutes les vérifications.

## Aide et boucle dans `jeu.py`

```python
def afficher_aide():
    print("Commandes : nord, sud, est, ouest, prendre, reparer,")
    print("            inventaire, observer, aide, quitter")


def jouer():
    print("MISSION MARS — Sauve la base Ares 7")
    nom = input("Nom de l'astronaute : ").strip()
    if nom == "":
        nom = "Astronaute"

    joueur = initialiser_joueur(nom)
    afficher_aide()
    afficher_etat(joueur)

    while joueur["oxygene"] > 0 and not mission_reussie(joueur):
        commande = input("\nCommande > ").strip().lower()

        if commande in ["nord", "sud", "est", "ouest"]:
            print(se_deplacer(joueur, commande))
            afficher_etat(joueur)
        elif commande == "prendre":
            print(prendre_objet(joueur))
        elif commande == "reparer":
            print(reparer(joueur))
        elif commande == "inventaire":
            afficher_inventaire(joueur)
        elif commande == "observer":
            afficher_etat(joueur)
        elif commande == "aide":
            afficher_aide()
        elif commande == "quitter":
            print("Mission interrompue. À bientôt !")
            return
        else:
            print("Commande inconnue. Écris 'aide'.")

    if mission_reussie(joueur):
        print(f"\nBravo {joueur['nom']} ! La base est sauvée.")
        print(f"Score final : {calculer_score(joueur)} points")
    else:
        print("\nRéserve d'oxygène épuisée. Réessaie.")
```

Une amélioration possible serait de n'afficher l'état après un déplacement que si celui-ci réussit. Ici, l'affichage immédiat rappelle les sorties après un mur ; les deux choix sont défendables si le comportement est clair.

## `main.py`

```python
"""Point d'entrée de Mission Mars."""

from jeu import jouer


if __name__ == "__main__":
    jouer()
```

Ce fichier court indique clairement comment démarrer l'application.

# Validation du projet final

## Contrôles directs de fonctions

À exécuter temporairement dans un fichier placé avec les trois modules :

```python
from jeu import (
    calculer_score,
    initialiser_joueur,
    mission_reussie,
    prendre_objet,
    se_deplacer,
)

joueur = initialiser_joueur("Test")
assert joueur["salle"] == "sas"
assert joueur["oxygene"] == 18

se_deplacer(joueur, "nord")
assert joueur["salle"] == "corridor"
assert joueur["oxygene"] == 17

prendre_objet(joueur)
assert "câble de données" in joueur["inventaire"]
assert mission_reussie(joueur) is False
assert calculer_score(joueur) == 170

print("Contrôles directs réussis.")
```

Ces contrôles n'explorent pas tout, mais ils vérifient rapidement les règles fondamentales.

## Parcours gagnant détaillé

```text
nord
prendre
ouest
prendre
est
est
reparer
prendre
ouest
ouest
reparer
est
nord
reparer
```

Ce parcours prend le câble dans le corridor, la clé dans l'atelier et la cellule dans la serre. Il répare pompe, robot et antenne.

## Explication de l'architecture

- Les **données** changent rarement et ne parlent pas à l'utilisateur.
- Les **fonctions de jeu** lisent et modifient l'état selon des règles.
- La **boucle** reçoit les commandes et coordonne les fonctions.
- Le **point d'entrée** reste minuscule.

Cette séparation permet par exemple d'ajouter une salle dans `donnees.py` sans réécrire `se_deplacer`, car la fonction lit les sorties au lieu de connaître chaque pièce.

# Corrections de qualité fréquentes

## Nombre magique

Avant :

```python
if len(joueur["reparations"]) == 3:
    print("Victoire")
```

Après :

```python
if len(joueur["reparations"]) == len(REPARATIONS):
    print("Victoire")
```

La seconde version s'adapte aux données.

## Duplication

Avant : plusieurs blocs copient l'affichage du lieu. Après : chaque branche appelle `afficher_etat(joueur)`.

## Nom vague

Avant : `d`, `x`, `truc`. Après : `direction`, `oxygene`, `reparation`. Le lecteur comprend sans suivre toutes les affectations.

## Commentaire qui répète

Avant :

```python
oxygene -= 1  # Retire 1 à oxygene
```

Un commentaire utile expliquerait une décision non évidente :

```python
# Un déplacement valide consomme une unité ; observer ne consomme rien.
oxygene -= 1
```

## Fonction trop large

Si `jouer` contient le détail de chaque réparation, déplacer la règle dans `reparer` réduit le niveau de détail de la boucle. Le programme principal raconte alors : recevoir une commande, appeler l'action, afficher le résultat.

# Bonus corrigé — Sauvegarder le meilleur score

Cette extension est optionnelle et introduit les fichiers et les exceptions.

```python
def lire_meilleur_score():
    try:
        with open("meilleur_score.txt", "r", encoding="utf-8") as fichier:
            return int(fichier.read())
    except (FileNotFoundError, ValueError):
        return 0


def enregistrer_meilleur_score(score):
    with open("meilleur_score.txt", "w", encoding="utf-8") as fichier:
        fichier.write(str(score))
```

Après une victoire :

```python
score = calculer_score(joueur)
meilleur = lire_meilleur_score()

if score > meilleur:
    enregistrer_meilleur_score(score)
    print("Nouveau meilleur score !")
```

`try` exécute l'opération normale. `except` traite ici l'absence du fichier ou un contenu qui n'est pas un entier. Ce bonus ne doit pas remplacer les notions essentielles si elles restent fragiles.

> VICTOIRE | Le corrigé final n'est pas un modèle à mémoriser ligne par ligne. Le but est de pouvoir expliquer le trajet d'une commande : saisie dans la boucle, appel d'une fonction, consultation des données, modification de l'état, message renvoyé.