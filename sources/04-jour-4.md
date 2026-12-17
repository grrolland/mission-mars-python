# Briefing final

Aujourd'hui, tu transformes ton explorateur en un vrai mini-projet. Tu vas séparer les responsabilités en plusieurs fichiers, ajouter les réparations, tester les comportements importants et présenter une version stable de **Mission Mars**.

> MISSION | Trois systèmes de la base Ares 7 sont en panne : la pompe à oxygène, le robot de maintenance et l'antenne. Trouve les bons objets, répare les systèmes avant d'épuiser l'oxygène et rétablis le contact avec la Terre.

## Définition de la victoire

À la fin, une personne qui ne connaît pas ton code doit pouvoir :

- lancer `main.py` ;
- comprendre les commandes grâce à `aide` ;
- explorer au moins quatre salles ;
- prendre des objets sans les dupliquer ;
- découvrir qu'une réparation exige un outil ;
- réussir trois réparations ;
- voir un écran de victoire et un score ;
- quitter proprement ou perdre par manque d'oxygène.

Ton projet doit aussi rester compréhensible : données, règles et lancement ne sont pas mélangés au hasard.

## Jalons du jour

| Code | Travail | Victoire observable |
|---|---|---|
| J4-A | Audit et point de reprise | Le moteur J3 fonctionne encore |
| J4-B | Modules | Trois fichiers coopèrent |
| J4-C | Données finales | Carte, objets et réparations sont cohérents |
| J4-D | Règle de réparation | Un bon outil réussit, un mauvais échoue |
| J4-E | Boucle finale | La mission se gagne de bout en bout |
| J4-F | Plan de tests | Les cas à risque sont vérifiés |
| J4-G | Revue croisée | Un camarade produit deux retours utiles |
| J4-FINAL | Démonstration | Version stable, expliquée et sauvegardée |

# Matin — Assembler un projet

## J4-A — Audit du point de départ

Ouvre `explorateur.py` et exécute ce scénario :

1. `aide` ;
2. une direction impossible ;
3. un déplacement valide ;
4. `prendre` deux fois dans la même salle ;
5. `inventaire` ;
6. retour ;
7. `quitter`.

Coche :

- [ ] La boucle démarre.
- [ ] Une commande incorrecte ne ferme pas le jeu.
- [ ] L'oxygène diminue seulement sur un déplacement valide.
- [ ] L'objet n'est pas dupliqué.
- [ ] La sortie est propre.

Si quatre cases ou moins sont validées après 15 minutes, utilise le **point de reprise J3** fourni par l'enseignant. Ce n'est pas abandonner : tu reprends depuis une base vérifiée pour travailler les objectifs du Jour 4. Personnalise ensuite les noms ou descriptions et explique deux fonctions.

> SECURITE | Avant toute réorganisation, duplique le dossier sous le nom `mission_mars_j3_sauvegarde`. Une refactorisation doit pouvoir être annulée.

## J4-B — Comprendre les modules

Un fichier Python peut être un **module**. Au lieu d'un très long fichier, le projet final utilise :

```text
mission_mars/
├── main.py
├── jeu.py
└── donnees.py
```

Responsabilités :

- `donnees.py` : constantes, salles et réparations ;
- `jeu.py` : fonctions qui appliquent les règles ;
- `main.py` : point d'entrée qui lance le jeu.

### Pourquoi séparer ?

- retrouver plus vite une information ;
- modifier la carte sans toucher à la boucle ;
- tester une fonction sans lire toutes les descriptions ;
- éviter un fichier géant ;
- permettre à plusieurs personnes de parler précisément d'une partie.

> QUALITE | Une bonne architecture ne consiste pas à créer le plus de fichiers possible. Trois responsabilités réellement différentes justifient ici trois fichiers.

### Premier import contrôlé

Crée les trois fichiers dans **le même dossier**.

Dans `donnees.py` :

```python
OXYGENE_INITIAL = 18
NOM_BASE = "Ares 7"
```

Dans `jeu.py` :

```python
from donnees import NOM_BASE, OXYGENE_INITIAL


def afficher_configuration():
    print(f"Base : {NOM_BASE}")
    print(f"Oxygène initial : {OXYGENE_INITIAL}")
```

Dans `main.py` :

```python
from jeu import afficher_configuration

afficher_configuration()
```

Exécute **main.py**. Si l'import échoue, vérifie :

- les trois fichiers sont dans le même dossier ;
- les noms n'ont ni espace ni accent ;
- le fichier s'appelle exactement `donnees.py`, pas `donnees.py.txt` ;
- aucun fichier ne s'appelle `random.py` ou `python.py` ;
- PyCharm exécute bien le bon `main.py`.

### Le point d'entrée

Version finale recommandée :

```python
from jeu import jouer


if __name__ == "__main__":
    jouer()
```

Cette condition signifie : lancer `jouer()` lorsque ce fichier est exécuté directement. Si `main.py` était importé, il ne lancerait pas automatiquement une partie.

### Défi B1 — Déplacer sans casser

Procède dans cet ordre :

1. copie `SALLES` dans `donnees.py` ;
2. ajoute dans `jeu.py` l'import de `SALLES` ;
3. copie les fonctions dans `jeu.py` ;
4. place la création du joueur et la boucle dans une fonction `jouer()` ;
5. importe et appelle `jouer` dans `main.py` ;
6. exécute le scénario d'audit.

Ne déplace qu'une partie à la fois. Si une erreur apparaît, la dernière opération donne une piste.

> VICTOIRE | Quand `main.py` lance le même explorateur que la veille, tu as amélioré l'architecture sans modifier le comportement : c'est une refactorisation réussie.

## J4-C — Construire les données finales

La carte proposée comporte cinq salles :

```text
              CONTRÔLE
                  |
ATELIER — CORRIDOR — SERRE
                  |
                 SAS
```

Objets et réparations :

| Salle | Objet disponible | Équipement à réparer | Outil nécessaire |
|---|---|---|---|
| Sas | badge de commandement | — | — |
| Corridor | câble de données | — | — |
| Serre | cellule d'énergie | pompe à oxygène | clé plate |
| Atelier | clé plate | robot de maintenance | cellule d'énergie |
| Contrôle | aucun | antenne de communication | câble de données |

Le joueur peut prendre un objet même si une réparation se trouve dans la même salle. Les objets ne sont pas consommés dans la version de base.

### Décrire une réparation

Dans `donnees.py` :

```python
REPARATIONS = {
    "serre": {
        "nom": "pompe à oxygène",
        "outil": "clé plate",
    },
    # Ajouter atelier et controle
}
```

Ajoute au joueur une liste vide :

```python
"reparations": []
```

Elle contiendra les identifiants des salles réparées.

### Vérifier la cohérence de la carte

Pour chaque sortie, contrôle que :

- la destination existe comme clé de `SALLES` ;
- le trajet retour est possible quand c'est prévu ;
- la direction correspond au dessin ;
- les noms d'objets sont écrits exactement pareil dans `SALLES` et `REPARATIONS`.

Une seule différence d'accent ou d'espace rendrait `outil in inventaire` faux.

### Défi C1 — Audit des données

Sans lancer le jeu complet, ajoute temporairement dans `main.py` :

```python
from donnees import REPARATIONS, SALLES

print(SALLES.keys())
print(REPARATIONS.keys())
print(SALLES["serre"]["objet"])
print(REPARATIONS["serre"]["outil"])
```

Vérifie puis retire ces lignes de diagnostic. Elles servent à contrôler une hypothèse, pas à rester dans l'interface finale.

## J4-D — Programmer la réparation

Écris dans `jeu.py` une fonction `reparer(joueur)` qui renvoie un message. Elle utilise `SALLES` et `REPARATIONS` importés.

### Règles dans l'ordre

1. Si la salle n'est pas dans `REPARATIONS`, renvoyer « Aucun équipement à réparer ici. »
2. Si la salle est déjà dans `joueur["reparations"]`, renvoyer « Déjà réparé. »
3. Lire l'outil nécessaire.
4. Si l'outil n'est pas dans l'inventaire, indiquer lequel manque.
5. Sinon, ajouter la salle aux réparations et annoncer le succès.

Les refus sont testés avant le succès. Chaque cas peut terminer la fonction avec `return`.

### Tests ciblés avant la boucle

Prépare des états temporaires dans `main.py` :

```python
joueur_test = {
    "salle": "serre",
    "inventaire": [],
    "reparations": [],
}
print(reparer(joueur_test))
```

Puis ajoute `"clé plate"` à l'inventaire et reteste. Appelle une troisième fois pour le cas « déjà réparé ».

Résultats à obtenir : outil manquant, réparation réussie, déjà réparé.

Supprime les appels temporaires quand les trois cas fonctionnent.

### Détecter la victoire

```python
def mission_reussie(joueur):
    return len(joueur["reparations"]) == len(REPARATIONS)
```

Cette comparaison s'adapte si une réparation est ajoutée plus tard. Éviter `== 3` supprime un nombre magique.

> QUALITE | Déduire l'objectif de `len(REPARATIONS)` garde une seule source de vérité. Si la carte change, la règle suit automatiquement.

### Calculer un score

Une formule simple :

```python
def calculer_score(joueur):
    points_reparations = len(joueur["reparations"]) * 100
    points_oxygene = joueur["oxygene"] * 10
    return points_reparations + points_oxygene
```

Les variables intermédiaires rendent la formule explicable. Le score n'est pas une note : il invite à chercher un trajet plus efficace.

## J4-E — Assembler la boucle finale

La boucle continue tant que l'oxygène reste positif et que la mission n'est pas gagnée :

```python
while joueur["oxygene"] > 0 and not mission_reussie(joueur):
    commande = input("Commande > ").strip().lower()
    # traiter la commande
```

Ajoute la commande `reparer` dans le même style que `prendre` et `inventaire`.

Après la boucle, distingue les deux raisons de sortie :

```python
if mission_reussie(joueur):
    # féliciter et afficher le score
else:
    # annoncer l'épuisement de l'oxygène
```

La commande `quitter` peut utiliser `return` dans `jouer()` pour sortir immédiatement après son message.

### Ordre d'intégration

1. Initialiser le joueur avec toutes ses clés.
2. Afficher l'aide et la salle de départ.
3. Tester uniquement `observer` et `quitter`.
4. Ajouter les déplacements.
5. Ajouter `prendre` et l'inventaire.
6. Ajouter `reparer`.
7. Ajouter la détection de victoire.
8. Ajouter le score et améliorer les messages.

Après chaque étape, relance un scénario court.

### Parcours gagnant de référence

Il existe plusieurs trajets. En partant du sas, un exemple est :

1. nord vers le corridor, prendre le câble ;
2. ouest vers l'atelier, prendre la clé ;
3. est puis est vers la serre, réparer la pompe et prendre la cellule ;
4. ouest puis ouest vers l'atelier, réparer le robot ;
5. est puis nord vers le contrôle, réparer l'antenne.

Adapte les directions si ta carte diffère. L'oxygène initial doit permettre ce trajet avec une petite marge.

> VICTOIRE | Lorsque les trois réparations déclenchent un écran final sans commande supplémentaire, le cœur de Mission Mars est terminé. Fais immédiatement une copie `mission_mars_stable`.

[[PAGEBREAK]]

# Après-midi — Tester comme un ingénieur

## J4-F — Un test répond à une question

« J'ai joué et ça marchait » ne couvre pas les cas dangereux. Un plan de tests relie une action, un résultat attendu et une observation réelle.

| ID | Question | Préparation et action | Résultat attendu | Réel |
|---|---|---|---|---|
| T1 | Le départ fonctionne-t-il ? | lancer `main.py` | titre, aide, sas | |
| T2 | Un mur consomme-t-il ? | direction absente | salle et oxygène inchangés | |
| T3 | Un déplacement valide fonctionne-t-il ? | direction disponible | nouvelle salle, -1 oxygène | |
| T4 | Peut-on dupliquer un objet ? | `prendre` deux fois | un seul objet | |
| T5 | Une salle vide est-elle sûre ? | `prendre` au contrôle | message, aucune erreur | |
| T6 | Un outil est-il obligatoire ? | réparer sans outil | refus et nom de l'outil | |
| T7 | Une réparation est-elle unique ? | réparer deux fois | deuxième refusée | |
| T8 | Une commande inconnue résiste-t-elle ? | `danser` | aide courte, jeu continue | |
| T9 | Peut-on quitter ? | `quitter` | message puis fin | |
| T10 | La victoire fonctionne-t-elle ? | trois réparations | victoire et score | |

Exécute au minimum T1 à T10. Pour chaque échec :

1. arrête le scénario ;
2. formule l'écart en une phrase ;
3. trouve la fonction responsable probable ;
4. ajoute un `print` temporaire si nécessaire ;
5. change une seule chose ;
6. rejoue le test qui échouait ;
7. rejoue aussi un test voisin pour éviter une régression.

### Utiliser `assert` pour une fonction simple

`assert` vérifie qu'une expression est vraie :

```python
joueur_test = {
    "reparations": ["serre"],
    "oxygene": 10,
}
assert calculer_score(joueur_test) == 200
```

Une réparation vaut 100 et dix unités d'oxygène valent 100 : total 200. Si la comparaison est fausse, Python signale `AssertionError`.

Ajoute temporairement trois assertions pour une fonction de calcul ou de victoire. Place-les hors de la partie jouée, puis retire-les ou commente-les après validation.

> QUALITE | Un test est plus utile lorsqu'il peut échouer clairement. Comparer une valeur précise est plus fiable que regarder rapidement un grand écran de texte.

## Diagnostiquer sans modifier au hasard

Pour un bug de déplacement, affiche temporairement :

```python
print("DEBUG salle =", joueur["salle"])
print("DEBUG sorties =", SALLES[joueur["salle"]]["sorties"])
print("DEBUG commande =", commande)
```

Le préfixe `DEBUG` permet de retrouver et supprimer ces lignes. N'ajoute pas dix affichages d'un coup : commence par la donnée qui distingue tes hypothèses.

### Erreurs d'intégration fréquentes

| Symptôme | Vérification |
|---|---|
| `NameError: SALLES` | `from donnees import SALLES` dans `jeu.py` |
| `KeyError: reparations` | clé créée dans `initialiser_joueur` |
| outil toujours absent | orthographe identique dans les deux dictionnaires |
| victoire jamais déclenchée | identifiants ajoutés et nombre comparé |
| victoire immédiate | `REPARATIONS` vide ou mauvais dictionnaire importé |
| ancienne version exécutée | chemin du fichier affiché par PyCharm |
| import circulaire | `donnees` n'importe rien ; `jeu` importe `donnees` ; `main` importe `jeu` |

## J4-G — Revue croisée bienveillante

Travaille avec un camarade pendant 12 minutes.

### L'auteur

- donne le dossier et un scénario de départ ;
- ne défend pas immédiatement son code ;
- note les observations ;
- reste responsable de la décision finale.

### Le relecteur

1. lance `main.py` ;
2. teste une commande inconnue et un déplacement ;
3. choisit une fonction et explique ce qu'elle reçoit, modifie ou renvoie ;
4. cherche un nom clair et un nom améliorable ;
5. formule deux retours.

Écris :

- **Déjà clair :** _________________________________________________
- **Amélioration prioritaire :** _____________________________________
- **Test qui justifie ce retour :** __________________________________

On critique un comportement ou une ligne, jamais la personne. « La fonction `jouer` est longue et la partie inventaire pourrait être isolée » est utile. « Tu codes mal » ne l'est pas.

### Choisir une seule correction

Priorité :

1. programme qui plante ;
2. règle incorrecte ;
3. commande incompréhensible ;
4. duplication ou nom confus ;
5. décoration.

Applique la correction, rejoue le test concerné et sauvegarde.

# Amélioration personnelle — 35 minutes maximum

Choisis **une** extension après validation du cœur. Écris d'abord son mini-cahier des charges et son test.

## Extension A — Niveau de difficulté

Au départ, demander `facile`, `normal` ou `difficile`, puis choisir l'oxygène initial. Une saisie inconnue redemande.

## Extension B — Commande `examiner`

Ajouter un texte `details` aux salles et une fonction qui l'affiche. La commande ne doit pas modifier l'état.

## Extension C — Quatrième réparation

Ajouter une salle, un objet et une réparation uniquement dans les données si les fonctions sont assez générales. Vérifier que `mission_reussie` s'adapte sans changer `== 3`.

## Extension D — Meilleur score dans un fichier

Bonus avancé : lire et écrire un nombre dans `meilleur_score.txt`. Prévoir le cas où le fichier n'existe pas. Demander un indice ou le corrigé bonus avant d'utiliser `try` et `except`.

## Extension E — Événement aléatoire contrôlé

Sur certains déplacements, un incident retire une unité supplémentaire. Pendant les tests, désactiver le hasard ou fixer une valeur pour rendre le résultat reproductible.

> STOP | N'ajoute pas plusieurs extensions à moitié. Une amélioration petite, testée et expliquée apporte plus qu'un grand système instable.

[[PAGEBREAK]]

# J4-FINAL — Préparer la démonstration

## Gel de la version stable

Avant la présentation :

- [ ] ferme puis rouvre PyCharm ;
- [ ] lance `main.py` depuis le dossier final ;
- [ ] joue un parcours gagnant ;
- [ ] vérifie `aide`, une erreur, un refus et la victoire ;
- [ ] supprime les `print("DEBUG ...")` ;
- [ ] vérifie qu'aucun secret ou donnée personnelle n'est présent ;
- [ ] crée une copie finale ;
- [ ] ne modifie plus cette copie avant la démonstration.

## Démonstration de quatre minutes

1. **30 secondes — Histoire :** objectif du joueur.
2. **90 secondes — Jeu :** aide, mouvement, objet, réparation.
3. **60 secondes — Code :** montrer une fonction et expliquer entrée, décision, sortie.
4. **30 secondes — Architecture :** rôle de `main.py`, `jeu.py`, `donnees.py`.
5. **30 secondes — Progrès :** une difficulté résolue et un prochain objectif.

Si une erreur arrive, utilise-la : lis son message, explique ton hypothèse et relance la version stable. Savoir réagir fait partie de la démonstration.

## Questions auxquelles te préparer

- Pourquoi l'inventaire est-il une liste ?
- Pourquoi les salles sont-elles dans un dictionnaire ?
- Pourquoi une direction impossible ne retire-elle pas d'oxygène ?
- Où ajouterais-tu une nouvelle salle ?
- Quel test t'a évité un bug ?
- À quoi sert `return` dans une de tes fonctions ?
- Pourquoi le projet contient-il trois fichiers ?

## Critères d'une version terminée

### Fonctionnement

- [ ] lancement sans erreur ;
- [ ] aide et sortie ;
- [ ] déplacements valides et invalides ;
- [ ] inventaire sans doublon ;
- [ ] réparations avec outils ;
- [ ] victoire et défaite possibles ;
- [ ] saisie inconnue gérée.

### Lisibilité

- [ ] noms compréhensibles ;
- [ ] indentation régulière ;
- [ ] fonctions avec un rôle ;
- [ ] constantes regroupées ;
- [ ] commentaires qui expliquent une raison ;
- [ ] pas de gros blocs copiés plusieurs fois.

### Démarche

- [ ] plan de tests rempli ;
- [ ] au moins une correction issue d'un test ;
- [ ] retour d'un camarade traité ;
- [ ] version stable sauvegardée ;
- [ ] une fonction expliquée avec ses propres mots.

> VICTOIRE | Tu as mené un mini-projet de bout en bout : besoin, données, algorithmes, construction progressive, tests, correction, revue et présentation. Le jeu est le résultat visible ; ta méthode est la compétence durable.

# Auto-évaluation finale

Ouvre maintenant le PDF **Auto-évaluation**. Pour chaque domaine, choisis un niveau et écris une preuve précise : nom du fichier, fonction, scénario de test ou explication.

Ne choisis pas automatiquement le niveau le plus haut. Une auto-évaluation utile répond à deux questions :

- Qu'est-ce que je peux refaire ou expliquer sans aide ?
- Quelle petite étape me ferait progresser ensuite ?

## Bilan écrit

1. La partie dont je suis le plus fier : _______________________________
2. Un bug important et la façon dont je l'ai trouvé : ___________________
3. Une règle de qualité que je veux conserver : ________________________
4. Une notion que je peux expliquer : _________________________________
5. Une notion à retravailler : _______________________________________
6. Mon prochain mini-projet pourrait être : ____________________________

# Après Mission Mars

Tu connais désormais les briques de nombreux programmes : valeurs, décisions, répétitions, fonctions, collections et modules. Pour continuer, choisis un projet de taille comparable : quiz, histoire interactive, gestionnaire de tâches ou jeu de nombre. Réutilise la même méthode : cœur minuscule, test, version stable, amélioration.

> MISSION | La liaison avec la Terre est rétablie. Sauvegarde ton dossier final, rends ton auto-évaluation et félicite-toi du chemin parcouru en quatre jours.