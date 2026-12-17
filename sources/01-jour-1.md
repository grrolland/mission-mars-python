# Plan de vol

Aujourd'hui, tu vas écrire tes premiers programmes et construire le **contrôle de décollage** de Mission Mars. Tu pars de zéro : chaque nouvelle notion est expliquée avant d'être utilisée.

À la fin de la journée, ton programme :

- demandera le nom de l'astronaute ;
- mémorisera des nombres comme l'oxygène et l'énergie ;
- calculera une réserve ;
- prendra une décision ;
- expliquera pourquoi le décollage est autorisé ou refusé.

> MISSION | La base Ares 7 ne répond plus. Avant de partir vers Mars, tu dois programmer un ordinateur de bord assez fiable pour empêcher un décollage dangereux.

## Tes règles d'autonomie

1. Lis une étape entière avant de toucher au clavier.
2. Prévois le résultat dans ta tête ou sur le PDF.
3. Tape le code : cela aide à mémoriser les symboles.
4. Exécute après quelques lignes, pas après une page entière.
5. Si une erreur apparaît, lis d'abord sa dernière ligne.
6. Après cinq minutes de blocage et une vraie tentative, ouvre **un seul niveau** dans le PDF des indices.
7. Demande de l'aide ainsi : « Je voulais…, j'obtiens…, j'ai essayé… ».

## Tes huit jalons

| Code | Jalon | Résultat visible |
|---|---|---|
| J1-A | Premier signal | Python affiche ton message |
| J1-B | Tableau de bord | Des variables décrivent la mission |
| J1-C | Dialogue | Le programme répond à l'utilisateur |
| J1-D | Calculateur | Python calcule une réserve |
| J1-E | Décision | Une condition choisit un message |
| J1-F | Plusieurs cas | Trois situations reçoivent trois réponses |
| J1-G | Code lisible | Un camarade comprend sans exécuter |
| J1-FINAL | Décollage | Trois scénarios de contrôle fonctionnent |

# Matin — Faire parler l'ordinateur

## J1-A — Créer le projet et envoyer un signal

### Créer le projet dans PyCharm

1. Ouvre PyCharm.
2. Choisis **New Project**.
3. Donne au dossier le nom `mission_mars`.
4. Vérifie qu'un interpréteur Python 3 est sélectionné.
5. Crée le projet.
6. Dans le panneau de gauche, crée un fichier Python nommé `jour1.py`.

Le nom se termine par `.py` : cette extension indique qu'il contient du Python.

Dans `jour1.py`, écris :

```python
print("Signal reçu depuis la Terre.")
```

Clique sur le triangle vert à côté du code, puis choisis **Run 'jour1'**. Le texte doit apparaître dans la console du bas.

> VICTOIRE | Ton code est devenu une action observable. Modifie le message, relance, puis vérifie que la sortie change. Tu contrôles déjà le programme.

### Comprendre la ligne

- `print` est une fonction fournie par Python ; elle affiche une valeur.
- Les parenthèses délimitent ce qu'on donne à la fonction.
- Les guillemets délimitent un texte, appelé **chaîne de caractères**.

Essaie ces trois lignes séparément :

```python
print("MISSION MARS")
print(2027)
print(8 + 4)
```

Avant d'exécuter, note tes prévisions :

- Ligne 1 : ______________________________________________
- Ligne 2 : ______________________________________________
- Ligne 3 : ______________________________________________

Le nombre `2027` n'a pas de guillemets. Python le traite comme un nombre. `8 + 4` est une expression : Python calcule avant d'afficher.

### Défi A1 — Bannière de mission

Fais afficher exactement cinq lignes : un cadre, le titre « MISSION MARS », le nom « Base Ares 7 », un statut et un autre cadre. Choisis ton propre symbole de cadre.

Critères :

- cinq appels à `print` ;
- un résultat lisible ;
- aucun message d'erreur.

> QUALITE | Exécuter après une petite modification permet de savoir quelle modification a créé un problème. C'est plus rapide que d'écrire cinquante lignes puis de chercher partout.

## Lire une erreur sans paniquer

Remplace temporairement la première ligne par :

```python
print("Signal reçu depuis la Terre.)
```

Exécute. Python affiche une erreur. La dernière ligne contient généralement le nom du problème ; une ligne précédente indique le fichier et le numéro. Ici, un guillemet ouvre le texte mais ne le ferme pas.

Corrige immédiatement la ligne. Une erreur de syntaxe signifie que Python ne peut pas comprendre la forme du programme. Elle ne dit rien sur ta valeur ni sur ton intelligence.

### Le protocole « NASA »

- **N**uméro de ligne : où Python s'arrête-t-il ?
- **A**ttendu : quel résultat voulais-tu ?
- **S**ymbole : guillemet, parenthèse, deux-points ou indentation manque-t-il ?
- **A**ction unique : change une chose, puis relance.

## J1-B — Mémoriser avec des variables

Une variable associe un **nom** à une **valeur**.

```python
nom_base = "Ares 7"
oxygene = 80
distance_terre = 225

print(nom_base)
print(oxygene)
print(distance_terre)
```

Le signe `=` signifie ici « prend la valeur ». Il ne pose pas une question d'égalité. Après `oxygene = 80`, le nom `oxygene` permet de retrouver le nombre `80`.

Modifie seulement la valeur de `oxygene`, puis relance. Tous les affichages qui utilisent ce nom suivent la nouvelle valeur.

### Les trois types du jour

| Type | Exemple | Sert à représenter |
|---|---|---|
| `str` | `"Ares 7"` | du texte |
| `int` | `80` | un nombre entier |
| `float` | `3.5` | un nombre décimal |

Tu peux demander le type d'une valeur :

```python
print(type(nom_base))
print(type(oxygene))
```

### Choisir de bons noms

Ces noms sont possibles, mais ils n'aident pas autant :

```python
x = 80
truc = "Ares 7"
a = 225
```

Préfère `niveau_oxygene`, `nom_base` et `distance_terre`. Un bon nom réduit le nombre de commentaires nécessaires.

Règles simples :

- lettres, chiffres et `_` sont autorisés ;
- le nom ne commence pas par un chiffre ;
- pas d'espace ;
- pas d'accent dans les noms de variables pour éviter des problèmes entre outils ;
- Python distingue `oxygene` et `Oxygene`.

### Défi B1 — Tableau de bord

Crée cinq variables pour : le nom de l'astronaute, le numéro de la mission, le niveau d'oxygène, la température extérieure et l'état de la radio. Affiche une ligne claire par information.

Tu peux assembler du texte et des variables avec une **f-string** :

```python
astronaute = "Sam"
print(f"Astronaute : {astronaute}")
```

Le `f` avant le guillemet autorise les expressions entre accolades.

Critères :

- cinq noms compréhensibles ;
- au moins deux types différents ;
- cinq lignes légendées, pas seulement cinq valeurs isolées.

> VICTOIRE | Change le nom et l'oxygène en haut du fichier. Si le tableau de bord se met à jour sans modifier les `print`, tu as compris l'intérêt des variables.

[[PAGEBREAK]]

## J1-C — Dialoguer avec l'astronaute

`input` affiche une question et attend que l'utilisateur écrive une réponse.

```python
nom = input("Quel est ton nom ? ")
print(f"Bienvenue à bord, {nom} !")
```

Exécute : la console attend ton texte. Écris un nom et appuie sur Entrée.

> STOP | Quand le programme semble bloqué après `input`, regarde la console : il attend probablement ta réponse. Clique dans la console, écris, puis appuie sur Entrée.

### Toute saisie commence comme du texte

Teste :

```python
age = input("Quel âge as-tu ? ")
print(type(age))
```

Même si tu écris `14`, `input` renvoie une chaîne de caractères. Pour calculer avec un entier, il faut convertir :

```python
age_texte = input("Quel âge as-tu ? ")
age = int(age_texte)
print(age + 1)
```

On peut aussi écrire plus court :

```python
age = int(input("Quel âge as-tu ? "))
```

La version en deux lignes est souvent plus facile à examiner au début.

### Expérience C1 — Provoquer puis comprendre `ValueError`

Exécute le programme précédent et réponds `quatorze` au lieu de `14`. Note la dernière ligne du message :

__________________________________________________________________

`int` sait convertir le texte `"14"`, mais pas le texte `"quatorze"`. Aujourd'hui, utilise des chiffres lorsque la question demande un nombre. Demain, tu apprendras à redemander proprement.

### Défi C2 — Carte d'identité d'astronaute

Demande successivement :

- le prénom ;
- l'âge en années ;
- la planète préférée ;
- le nombre de missions déjà réalisées.

Affiche ensuite une carte sur plusieurs lignes. Calcule aussi l'âge que l'astronaute aura dans cinq ans.

Jeu de test : réponds `Lina`, `14`, `Mars`, `2`. Le programme doit notamment annoncer `19` pour l'âge futur.

> VICTOIRE | Montre ta carte à un camarade. Il doit pouvoir identifier les quatre réponses et le calcul sans lire le code.

## J1-D — Calculer les ressources

Python comprend les opérations courantes :

| Écriture | Opération | Exemple |
|---|---|---|
| `+` | addition | `12 + 3` donne `15` |
| `-` | soustraction | `12 - 3` donne `9` |
| `*` | multiplication | `12 * 3` donne `36` |
| `/` | division | `12 / 3` donne `4.0` |
| `//` | division entière | `13 // 3` donne `4` |
| `%` | reste de division | `13 % 3` donne `1` |

Exemple de consommation :

```python
oxygene_depart = 100
consommation = 18
oxygene_restant = oxygene_depart - consommation
print(f"Oxygène restant : {oxygene_restant} %")
```

Une variable peut être mise à jour :

```python
oxygene = 100
oxygene = oxygene - 12
print(oxygene)
```

La seconde affectation utilise l'ancienne valeur pour calculer la nouvelle.

### Défi D1 — Réserve de voyage

Le trajet dure un nombre de jours saisi par l'utilisateur. Chaque jour consomme 3 unités d'eau et 2 unités de nourriture par personne. Demande le nombre de jours et le nombre d'astronautes, puis affiche les deux quantités nécessaires.

Tests obligatoires :

| Jours | Astronautes | Eau attendue | Nourriture attendue |
|---|---|---|---|
| 2 | 1 | 6 | 4 |
| 5 | 3 | 45 | 30 |
| 0 | 4 | 0 | 0 |

Pourquoi tester aussi `0` ? ________________________________________

> QUALITE | Un test ne sert pas seulement à montrer que « ça marche ». Il cherche aussi les limites qui pourraient révéler une erreur.

# Après-midi — Faire prendre une décision

## Réactivation express

Sans exécuter, prévois le résultat :

```python
energie = 30
cout = 8
energie = energie - cout
print(f"Énergie : {energie}")
```

Prévision : ______________________  Résultat : ______________________

Si les deux diffèrent, explique pourquoi avant de poursuivre.

## J1-E — Une condition avec `if`

Un booléen est une valeur qui vaut `True` ou `False`. Une comparaison produit un booléen :

```python
oxygene = 70
print(oxygene >= 50)
```

Principales comparaisons :

| Écriture | Question posée |
|---|---|
| `a == b` | a est-il égal à b ? |
| `a != b` | a est-il différent de b ? |
| `a < b` | a est-il plus petit ? |
| `a <= b` | a est-il plus petit ou égal ? |
| `a > b` | a est-il plus grand ? |
| `a >= b` | a est-il plus grand ou égal ? |

Attention : `=` affecte une valeur ; `==` compare deux valeurs.

Une condition exécute un bloc seulement si sa comparaison est vraie :

```python
oxygene = 70

if oxygene >= 50:
    print("Niveau d'oxygène suffisant.")
```

Deux signes sont essentiels :

- le `:` termine la ligne du `if` ;
- les quatre espaces devant `print` forment l'**indentation**.

L'indentation indique que le `print` appartient au `if`.

### Expérience E1 — Faire varier un seuil

Exécute ce programme avec `oxygene` égal successivement à `70`, `50` et `49`. Remplis :

| Valeur | Message affiché ? | Pourquoi ? |
|---|---|---|
| 70 | | |
| 50 | | |
| 49 | | |

La valeur `50` est un **cas limite**. Le symbole `>=` l'accepte.

### Choisir entre deux chemins

```python
if oxygene >= 50:
    print("Décollage autorisé.")
else:
    print("Décollage refusé : oxygène insuffisant.")
```

Un seul des deux blocs s'exécute.

### Défi E2 — Température du réacteur

Demande une température entière. Si elle est inférieure ou égale à `90`, affiche un message rassurant. Sinon, affiche une alerte claire.

Tests : `60`, `90`, `91`. Ne passe pas à la suite tant que les trois résultats sont cohérents.

> VICTOIRE | Ton programme ne fait plus toujours la même chose : il adapte son comportement à une donnée.

## J1-F — Gérer plusieurs situations

`elif` signifie « sinon, si… » :

```python
oxygene = 35

if oxygene >= 70:
    print("Réserve confortable.")
elif oxygene >= 40:
    print("Réserve correcte.")
else:
    print("Réserve critique.")
```

Python teste de haut en bas et s'arrête au premier cas vrai. L'ordre est donc important.

### Expérience F1 — L'ordre des conditions

Inverse les deux premières comparaisons : teste d'abord `oxygene >= 40`, puis `oxygene >= 70`. Avec `80`, quel message apparaît ?

__________________________________________________________________

Remets ensuite le bon ordre. Une condition plus exigeante doit être testée avant une condition qui l'englobe.

### Combiner des conditions

Le décollage exige assez d'oxygène **et** assez d'énergie :

```python
if oxygene >= 50 and energie >= 30:
    print("Ressources suffisantes.")
else:
    print("Ressources insuffisantes.")
```

Avec `and`, les deux comparaisons doivent être vraies. Avec `or`, au moins une doit être vraie. `not` inverse un booléen.

Complète la table avant de coder :

| Oxygène suffisant | Énergie suffisante | Résultat de `and` |
|---|---|---|
| Vrai | Vrai | |
| Vrai | Faux | |
| Faux | Vrai | |
| Faux | Faux | |

### Défi F2 — Autorisation complète

Le décollage est autorisé si :

- l'oxygène est au moins égal à 50 ;
- l'énergie est au moins égale à 30 ;
- le code saisi est exactement `MARS`.

Commence par construire une table d'au moins quatre scénarios. Puis écris la condition. Le message de refus doit être utile : dans une seconde version, indique si le problème vient de l'oxygène, de l'énergie ou du code.

> INDICE | Pour des messages précis, tu peux tester d'abord les problèmes un par un avec `if`, `elif`, `elif`, puis mettre l'autorisation dans `else`.

[[PAGEBREAK]]

## J1-G — Déboguer et rendre le code lisible

### Trois familles d'erreurs

- **Syntaxe** : Python ne comprend pas la forme (`SyntaxError`, `IndentationError`).
- **Exécution** : une instruction impossible survient (`ValueError`, `NameError`).
- **Logique** : le programme s'exécute, mais donne une mauvaise réponse.

La troisième famille ne produit pas toujours de message. Les tests sont alors indispensables.

### Atelier de diagnostic

Copie chaque fragment dans un fichier temporaire. Prévois la famille, exécute, puis corrige.

Fragment 1 :

```python
nom = "Nora"
print(f"Bienvenue {non}")
```

Fragment 2 :

```python
energie = 40
if energie >= 30
    print("Énergie suffisante")
```

Fragment 3 :

```python
oxygene = 20
if oxygene < 50:
    print("Décollage autorisé")
else:
    print("Décollage refusé")
```

Pour chaque correction, écris une phrase : « Le problème venait de… ».

### Une forme lisible

Compare :

```python
n = int(input("N ? "))
e = int(input("E ? "))
if n >= 50 and e >= 30:
    print("OK")
```

et :

```python
niveau_oxygene = int(input("Niveau d'oxygène (0 à 100) : "))
niveau_energie = int(input("Niveau d'énergie (0 à 100) : "))

if niveau_oxygene >= 50 and niveau_energie >= 30:
    print("Décollage autorisé : ressources suffisantes.")
```

Le second prend quelques caractères de plus, mais réduit les questions du lecteur.

### Les commentaires utiles

Un commentaire commence par `#` :

```python
# Le seuil de 50 laisse une réserve pour l'atterrissage.
SEUIL_OXYGENE = 50
```

Le commentaire explique **pourquoi** ce seuil existe. Évite :

```python
oxygene = 50  # Met 50 dans oxygene
```

Cette phrase répète le code sans apporter d'information.

### Constantes

Un nom en majuscules signale une valeur qui ne doit pas changer pendant l'exécution :

```python
SEUIL_OXYGENE = 50
SEUIL_ENERGIE = 30
```

Python n'interdit pas de les modifier, mais la convention prévient le lecteur.

### Défi G1 — Revue minute

Prends un programme déjà écrit aujourd'hui. Améliore-le sans changer son comportement :

- noms précis ;
- une ligne vide entre la préparation et la décision ;
- questions explicites avec unité ou intervalle ;
- messages qui expliquent le résultat ;
- au plus un commentaire, mais utile.

Fais-le lire trente secondes par un camarade. Demande-lui : « Que représente cette variable ? » et « Quand ce message apparaît-il ? ». S'il répond sans exécuter, la lisibilité a progressé.

# J1-FINAL — Le contrôle de décollage

Crée un nouveau fichier `controle_decollage.py`. Garde `jour1.py` comme sauvegarde de tes essais.

## Cahier des charges

Le programme doit :

1. afficher un titre ;
2. demander le nom de l'astronaute ;
3. demander l'oxygène et l'énergie, sous forme d'entiers de 0 à 100 ;
4. demander le code de mission ;
5. afficher un résumé des données ;
6. refuser avec une raison précise si une ressource est insuffisante ou si le code est faux ;
7. sinon, afficher une autorisation personnalisée et un compte à rebours simulé avec trois `print` ;
8. utiliser des noms lisibles et les constantes de seuil.

Pour aujourd'hui, on suppose que l'utilisateur écrit bien des chiffres. La saisie réellement sécurisée arrive demain.

## Stratégie en quatre étapes

Ne tente pas tout en une fois :

- **Étape 1** : titre, questions, résumé ; exécute.
- **Étape 2** : condition sur l'oxygène ; exécute deux cas.
- **Étape 3** : ajoute énergie et code ; exécute.
- **Étape 4** : améliore les raisons de refus et la présentation.

## Plan de tests obligatoire

| Test | Oxygène | Énergie | Code | Résultat attendu |
|---|---|---|---|---|
| Cas normal | 80 | 60 | MARS | autorisé |
| Cas limite | 50 | 30 | MARS | autorisé |
| Oxygène faible | 49 | 80 | MARS | refus oxygène |
| Énergie faible | 80 | 29 | MARS | refus énergie |
| Mauvais code | 80 | 60 | mars | refus code |

Pourquoi `mars` est-il différent de `MARS` ? __________________________

## Contrôle avant validation

- [ ] Les cinq tests ont été exécutés.
- [ ] Le programme ne contient pas de ligne rouge dans PyCharm.
- [ ] Les nombres saisis sont convertis avec `int`.
- [ ] Les blocs sont indentés de façon régulière.
- [ ] Les seuils sont nommés une seule fois.
- [ ] Les messages permettent de comprendre la décision.
- [ ] Le fichier a été sauvegardé.

> VICTOIRE | Fais une démonstration du cas limite puis d'un refus. Tu viens de construire un programme interactif qui mémorise, calcule et décide : c'est le premier module de Mission Mars.

# Bilan de bord — 10 minutes

Sans regarder les pages précédentes, complète :

1. `print` sert à ________________________________________________
2. `input` renvoie d'abord une valeur de type ______________________
3. Pour convertir `"42"` en entier, j'écris ________________________
4. La différence entre `=` et `==` est ______________________________
5. L'indentation sert à ____________________________________________
6. Un test limite réalisé aujourd'hui : ______________________________
7. Une erreur que je sais maintenant interpréter : ___________________

Dans le carnet d'auto-évaluation, coche ton niveau pour les compétences du Jour 1 et note une preuve.

## Message intercepté pour demain

L'ordinateur accepte des valeurs correctes, mais il reste fragile : une réponse en lettres à la place d'un nombre l'arrête, et le compte à rebours est répétitif. Demain, tu apprendras à **répéter sans recopier**, à **redemander tant qu'une saisie est incorrecte** et à créer tes premières **fonctions**.

> MISSION | Sauvegarde tes deux fichiers et ferme proprement le projet. Le sas de programmation s'ouvrira au Jour 2.