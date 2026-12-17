# Utiliser ce parcours

Ce dispositif fait construire à des élèves de 3e, débutants complets, un jeu d'aventure textuel nommé **Mission Mars**. La progression occupe quatre journées de 6 heures, chacune divisée en deux demi-journées de 3 heures. Chaque étape produit un résultat visible et jouable avant d'introduire une notion nouvelle.

> OBJECTIF | À la fin des 24 heures, chaque élève sait expliquer et modifier un petit programme Python structuré en fonctions et en modules. Il sait aussi tester son travail, lire un message d'erreur et justifier quelques règles de lisibilité.

Le parcours privilégie l'autonomie guidée : consignes courtes, vérifications fréquentes, indices gradués, droit à l'erreur et points de reprise. Il ne suppose aucune expérience antérieure, même avec Scratch.

## Les huit documents

| Document | Destinataire | Moment d'utilisation |
|---|---|---|
| Guide enseignant | Adulte accompagnateur | Avant et pendant les quatre jours |
| Jour 1 — Décollage | Élève | Jour 1 uniquement |
| Jour 2 — Pilotage | Élève | Jour 2 uniquement |
| Jour 3 — Base martienne | Élève | Jour 3 uniquement |
| Jour 4 — Mission finale | Élève | Jour 4 uniquement |
| Indices progressifs | Élève | Après une tentative réelle et le protocole de déblocage |
| Corrigés expliqués | Enseignant, puis élève | Après l'activité concernée ou en point de reprise |
| Auto-évaluation | Élève | Petits bilans quotidiens puis bilan final |

> SECURITE | Ne pas distribuer les corrigés complets dès le début. La recherche, l'observation et la correction font partie de l'apprentissage. Les indices, eux, peuvent rester accessibles avec une règle claire : un seul niveau à la fois.

## Matériel et préparation

Pour chaque élève : Ubuntu 24.04, Python 3, PyCharm, clavier et souris, lecteur PDF, accès Internet. Aucun compte en ligne ni bibliothèque Python externe n'est nécessaire. L'accès Internet sert surtout à consulter la documentation ou à rechercher le sens d'un message d'erreur ; le parcours reste réalisable hors ligne.

Avant le premier jour, vérifier sur chaque poste :

- que `python3 --version` affiche une version de Python 3 ;
- que PyCharm démarre et peut créer un projet ;
- qu'un fichier `main.py` contenant `print("Test réussi")` s'exécute ;
- que l'élève dispose d'un dossier personnel inscriptible ;
- que les huit PDF sont lisibles, mais que les corrigés ne sont pas ouverts par défaut ;
- que le clavier permet facilement les caractères `()[]{}:'"_=<>`.

Créer si possible un dossier de reprise contenant les versions fonctionnelles de fin de J1, J2 et J3. La version finale se trouve dans `corriges_code/mission_mars/` ; les versions intermédiaires sont décrites dans les corrigés.

# Intentions pédagogiques

## Une boucle de réussite courte

Chaque activité suit la même boucle :

1. **Prévoir** ce que le programme devrait faire.
2. **Écrire** quelques lignes, de préférence en les tapant.
3. **Exécuter** immédiatement.
4. **Observer** le résultat ou le message d'erreur.
5. **Corriger** une seule chose à la fois.
6. **Expliquer** avec ses propres mots.
7. **Valider** une petite victoire avant de poursuivre.

Cette boucle limite la charge cognitive. L'élève n'attend pas plusieurs heures avant de voir son projet fonctionner. Les encadrés « Victoire » jouent le rôle de jalons motivants, sans compétition entre élèves.

## Le projet comme fil rouge

Le scénario est simple : la base martienne Ares 7 est en panne. L'élève programme progressivement l'ordinateur de bord, contrôle le décollage, sécurise les commandes, organise les salles et les objets, puis assemble un jeu complet. Le scénario donne un sens aux notions :

- une variable mémorise l'oxygène restant ;
- une condition autorise ou refuse le décollage ;
- une boucle maintient la mission en cours ;
- une fonction évite de répéter une procédure ;
- une liste représente l'inventaire ;
- un dictionnaire décrit une salle ;
- des modules séparent les données, les règles et le lancement.

## Les quatre dimensions travaillées

| Dimension | Ce que l'élève apprend | Traces observables |
|---|---|---|
| Langage Python | Syntaxe, variables, types, conditions, boucles, fonctions, collections, modules | Programmes exécutables et modifiables |
| Résolution de problème | Décomposer, prévoir, tester, corriger | Hypothèses, essais ciblés, scénarios de test |
| Qualité | Noms précis, indentation, fonctions courtes, absence de duplication | Code lisible par un camarade |
| Autonomie | Lire une consigne, utiliser un indice, demander une aide précise | Journal de bord et auto-évaluation |

> QUALITE | La qualité n'est pas une décoration ajoutée à la fin. Elle réduit les erreurs et permet à une autre personne — y compris son « soi du lendemain » — de comprendre le programme.

# Progression des 24 heures

## Vue d'ensemble

| Demi-journée | Notions principales | Production satisfaisante |
|---|---|---|
| J1 matin | Exécuter, `print`, variables, types, `input`, calculs | Carte d'identité d'astronaute interactive |
| J1 après-midi | Booléens, `if`, `elif`, `else`, `and`, débogage | Contrôle de décollage qui accepte ou refuse |
| J2 matin | `while`, validation, compteur, `for`, `range` | Sas qui redemande une commande correcte |
| J2 après-midi | `random`, fonctions, paramètres, `return` | Mini-défi du code radio et fonctions réutilisables |
| J3 matin | Listes, parcours, appartenance, inventaire | Sac d'objets consultable et modifiable |
| J3 après-midi | Dictionnaires, données imbriquées, moteur de déplacement | Exploration de trois salles |
| J4 matin | Modules, architecture, assemblage, intégration | Mission Mars jouable de bout en bout |
| J4 après-midi | Tests, débogage, revue, amélioration, présentation | Version stable, démonstration et bilan personnel |

## Emploi du temps conseillé — Jour 1

### Matin, 3 heures

| Temps | Activité | Rôle de l'enseignant |
|---|---|---|
| 00:00–00:20 | Scénario, règles d'autonomie, création du projet | Vérifier les dossiers et rassurer |
| 00:20–00:50 | Premier affichage et modifications | Faire verbaliser entrée, programme, sortie |
| 00:50–01:25 | Variables, noms et calculs | Repérer les confusions texte/nombre |
| 01:25–01:40 | Pause | Faire sauvegarder avant la pause |
| 01:40–02:20 | `input`, conversion avec `int` | Aider à lire `ValueError` sans donner la réponse |
| 02:20–03:00 | Carte d'astronaute | Valider individuellement la victoire J1-M |

### Après-midi, 3 heures

| Temps | Activité | Rôle de l'enseignant |
|---|---|---|
| 00:00–00:20 | Réactivation sans écran puis mini-prédiction | Faire expliquer une variable |
| 00:20–01:00 | Conditions simples | Contrôler l'indentation |
| 01:00–01:35 | Plusieurs cas, comparaisons, `and` | Faire construire une table de cas |
| 01:35–01:50 | Pause | Préparer le défi final |
| 01:50–02:20 | Débogage et lisibilité | Imposer une erreur à la fois |
| 02:20–03:00 | Contrôle de décollage | Vérifier trois scénarios, pas seulement le cas heureux |

## Emploi du temps conseillé — Jour 2

### Matin, 3 heures

| Temps | Activité | Rôle de l'enseignant |
|---|---|---|
| 00:00–00:20 | Réactivation J1 et lecture d'un programme | Évaluer sans note les prérequis |
| 00:20–01:00 | Boucle `while` et compteur | Montrer comment arrêter une boucle infinie |
| 01:00–01:30 | Saisie validée | Demander pourquoi la condition évolue |
| 01:30–01:45 | Pause | Contrôler les sauvegardes |
| 01:45–02:20 | Boucle `for` et `range` | Faire prévoir le nombre de répétitions |
| 02:20–03:00 | Compte à rebours et diagnostic | Valider J2-M par des tests incorrects et corrects |

### Après-midi, 3 heures

| Temps | Activité | Rôle de l'enseignant |
|---|---|---|
| 00:00–00:30 | Hasard contrôlé avec `random` | Expliquer que l'aléatoire vient d'une fonction |
| 00:30–01:15 | Définir et appeler une fonction | Distinguer définition et appel |
| 01:15–01:35 | Paramètres et `return` | Faire tracer les valeurs sur papier |
| 01:35–01:50 | Pause | Proposer le point de reprise si nécessaire |
| 01:50–02:25 | Découper un problème | Refuser les fonctions « qui font tout » |
| 02:25–03:00 | Ordinateur de bord J2 | Faire vérifier chaque fonction séparément |

## Emploi du temps conseillé — Jour 3

### Matin, 3 heures

| Temps | Activité | Rôle de l'enseignant |
|---|---|---|
| 00:00–00:20 | Réactivation fonctions/boucles | Faire corriger un exemple court |
| 00:20–01:00 | Liste, index, longueur | Matérialiser les indices avec des cartes |
| 01:00–01:30 | `append`, `in`, suppression raisonnée | Vérifier les cas « objet absent » |
| 01:30–01:45 | Pause | Sauvegarder une version fonctionnelle |
| 01:45–02:20 | Parcourir l'inventaire | Comparer boucle sur éléments et indices |
| 02:20–03:00 | Gestionnaire d'inventaire | Valider ajout, doublon, affichage vide |

### Après-midi, 3 heures

| Temps | Activité | Rôle de l'enseignant |
|---|---|---|
| 00:00–00:35 | Dictionnaires clé/valeur | Faire relier clé, question et réponse |
| 00:35–01:20 | Dictionnaire de salles imbriqué | Lire du centre vers l'extérieur |
| 01:20–01:35 | Prédiction de déplacements | Faire dessiner la carte |
| 01:35–01:50 | Pause | Distribuer au besoin la carte de secours |
| 01:50–02:20 | Fonctions d'observation/déplacement | Tester une direction impossible |
| 02:20–03:00 | Explorateur de trois salles | Valider la boucle complète et `quitter` |

## Emploi du temps conseillé — Jour 4

### Matin, 3 heures

| Temps | Activité | Rôle de l'enseignant |
|---|---|---|
| 00:00–00:25 | Audit du point de départ et objectif minimum | Orienter vers le bon point de reprise |
| 00:25–01:00 | Modules et imports | Vérifier noms de fichiers et dossiers |
| 01:00–01:35 | Séparer données, fonctions et lancement | Expliquer les dépendances sans jargon excessif |
| 01:35–01:50 | Pause | Faire une copie avant intégration |
| 01:50–02:25 | Ajouter objets et réparations | Faire tester chaque règle |
| 02:25–03:00 | Boucle finale et victoire | Valider un premier parcours gagnant |

### Après-midi, 3 heures

| Temps | Activité | Rôle de l'enseignant |
|---|---|---|
| 00:00–00:35 | Plan de tests et correction | Interdire les modifications au hasard |
| 00:35–01:10 | Revue croisée bienveillante | Faire commenter le code, pas la personne |
| 01:10–01:35 | Amélioration choisie | Maintenir un cœur fonctionnel |
| 01:35–01:50 | Pause | Geler une version stable |
| 01:50–02:20 | Préparation de la démonstration | Exiger une explication technique courte |
| 02:20–02:45 | Démonstrations en petits groupes | Valoriser le chemin autant que le résultat |
| 02:45–03:00 | Auto-évaluation et sauvegarde finale | Recueillir une preuve de progrès |

# Posture d'accompagnement

## Le protocole de déblocage élève

Avant d'appeler l'adulte, l'élève doit pouvoir montrer ces cinq actions :

1. relire le message d'erreur en commençant par la dernière ligne ;
2. repérer le fichier et le numéro de ligne ;
3. comparer la ligne aux exemples proches ;
4. formuler une hypothèse et faire un seul changement ;
5. ouvrir un seul niveau d'indice si le blocage persiste cinq minutes.

La demande d'aide attendue est : « Je voulais obtenir…, j'obtiens…, j'ai testé…, je pense que… ». Cette formulation développe l'autonomie et fournit à l'enseignant un diagnostic rapide.

## Répondre sans voler le problème

Privilégier les questions :

- « Qu'attendais-tu à cette ligne ? »
- « Quelle est la valeur de cette variable juste avant ? »
- « Quel test permettrait de distinguer tes deux hypothèses ? »
- « Où commence et où finit ce bloc indenté ? »
- « Peux-tu réduire le problème à trois lignes ? »

Éviter de prendre le clavier. Si une correction doit être montrée, rendre immédiatement le contrôle à l'élève et lui demander d'expliquer pourquoi elle fonctionne.

## Organiser l'entraide

Le travail en binôme ponctuel est utile si les rôles tournent :

- **pilote** : écrit et exécute ;
- **navigateur** : lit la consigne, prédit, repère les écarts ;
- changement de rôle toutes les 10 à 15 minutes.

Un camarade peut poser une question ou signaler une ligne, mais ne doit pas dicter tout le code. La production et l'auto-évaluation restent individuelles.

# Difficultés prévisibles

| Symptôme | Cause probable | Intervention courte |
|---|---|---|
| `SyntaxError` | Parenthèse, guillemet ou deux-points manquant | Faire comparer les symboles par paires |
| `IndentationError` | Décalage incohérent après `if`, `while`, `for`, `def` | Afficher les espaces et réindenter tout le bloc |
| `NameError` | Nom différent ou variable utilisée trop tôt | Entourer définition et utilisation du nom |
| `ValueError` avec `int` | Texte impossible à convertir | Afficher la saisie et tester avec des chiffres |
| Boucle infinie | Variable de condition jamais modifiée | Faire surligner la condition puis sa mise à jour |
| `KeyError` | Clé absente ou mal orthographiée | Afficher les clés disponibles |
| Import impossible | Mauvais nom, mauvais dossier ou fichier nommé comme un module | Vérifier l'arborescence et la configuration PyCharm |
| Le programme « ne fait rien » | Fonction définie mais jamais appelée | Distinguer la recette de son utilisation |

> STOP | Ne pas présenter les erreurs comme des fautes personnelles. Dire « le programme produit une erreur » plutôt que « tu as fait faux ». Une erreur est une information sur l'écart entre l'intention et le code.

# Différenciation

## Pour un élève en difficulté

- Réduire le nombre de salles à trois et les réparations à une.
- Fournir un point de reprise fonctionnel au début d'une demi-journée.
- Donner une carte papier des variables et de leurs valeurs.
- Autoriser la programmation en binôme pendant 15 minutes, puis faire personnaliser seul.
- Faire verbaliser avant d'écrire.
- Valider le « cœur minimum » avant les bonus.

Le cœur minimum final est : se déplacer entre trois salles, afficher l'état, prendre un objet et quitter proprement. Une version réduite mais comprise vaut mieux qu'un grand code copié sans compréhension.

## Pour un élève rapide

Les bonus sont proposés seulement après sauvegarde d'une version stable :

- ajouter une salle sans modifier les fonctions de déplacement ;
- créer une commande `examiner` ;
- ajouter un objet inutile mais narratif ;
- limiter les déplacements avec une réserve d'oxygène ;
- ajouter une difficulté choisie au début ;
- sauvegarder un meilleur score dans un fichier texte ;
- écrire un scénario de test supplémentaire.

Ne pas introduire les classes comme simple récompense. Elles ne sont pas nécessaires au projet et risquent de masquer les acquis essentiels.

# Qualité et architecture attendues

## Règles explicitées aux élèves

1. Un nom précis vaut mieux qu'une lettre mystérieuse : `oxygene` plutôt que `o`.
2. Une fonction réalise une tâche identifiable : afficher, déplacer, réparer.
3. Une information n'est écrite qu'à un endroit : la carte vit dans `donnees.py`.
4. Le programme principal reste court : il coordonne les fonctions.
5. Les commentaires expliquent une intention ou une raison, pas chaque symbole.
6. Une version fonctionnelle est sauvegardée avant une grosse modification.
7. Un test doit inclure au moins un cas normal, une limite et une erreur d'utilisateur.

## Architecture finale

```text
mission_mars/
├── main.py       # démarre le jeu
├── jeu.py        # contient les règles et les fonctions
└── donnees.py    # contient la carte et les constantes
```

Le sens des imports reste simple : `main.py` utilise `jeu.py`, et `jeu.py` utilise `donnees.py`. `donnees.py` n'importe aucun des deux autres. Cette direction unique évite les dépendances circulaires et aide à localiser les modifications.

# Validation pédagogique

## Critères de réussite du projet

Le projet est considéré comme terminé lorsque :

- il démarre depuis `main.py` sans erreur ;
- le joueur peut obtenir de l'aide et quitter ;
- une direction impossible ne déplace pas le joueur ;
- l'oxygène diminue seulement lors d'un déplacement valide ;
- un objet ne peut être pris qu'une fois ;
- une réparation exige le bon objet ;
- les trois réparations déclenchent la victoire ;
- une saisie inconnue ne fait pas planter le programme ;
- les noms et l'indentation permettent une lecture raisonnable ;
- l'élève sait expliquer au moins une fonction et un choix d'architecture.

## Revue croisée

La revue se fait en 12 minutes :

1. l'auteur donne le scénario de test sans expliquer le code ;
2. le relecteur joue deux minutes ;
3. il choisit une fonction et la reformule ;
4. il écrit deux retours : « déjà clair » et « prochaine amélioration » ;
5. l'auteur décide d'une seule correction prioritaire.

Interdire les jugements globaux (« ton code est mauvais ») et les réécritures massives. Le retour doit concerner un comportement observable ou une ligne identifiable.

## Auto-évaluation sans note

Les quatre niveaux sont descriptifs :

- **Je découvre** : je réussis avec un exemple ou une aide forte.
- **Je progresse** : je réussis une situation proche avec un indice.
- **Je suis autonome** : je réussis et je peux expliquer.
- **Je peux aider** : j'explique sans faire à la place de l'autre.

Une affirmation doit être accompagnée d'une preuve : fichier, ligne, test réalisé ou explication. Le but est de choisir le prochain apprentissage, pas de produire une moyenne.

# Plan de continuité

## Si un élève prend du retard

À chaque début de demi-journée, choisir l'un des trois chemins :

- continuer sa version si le jalon précédent fonctionne ;
- réparer pendant 15 minutes avec les indices ;
- repartir du point de reprise fourni, puis personnaliser et expliquer deux éléments.

Ne pas laisser un problème de syntaxe du matin bloquer tout l'après-midi. Le point de reprise n'est pas une sanction : c'est un échafaudage temporaire.

## Si PyCharm pose problème

Le projet peut être exécuté dans un terminal depuis son dossier :

```bash
python3 main.py
```

Cette solution de secours permet de distinguer un problème Python d'un problème de configuration de l'IDE. Ne modifier l'interpréteur PyCharm qu'après avoir confirmé que le fichier fonctionne dans le terminal.

## Sauvegarde

À la fin de chaque demi-journée :

- exécuter une dernière fois ;
- créer une copie datée ou utiliser l'historique local de PyCharm ;
- noter le jalon atteint ;
- fermer puis rouvrir le fichier important pour vérifier sa localisation.

> PROF | La réussite finale n'est pas l'identité parfaite entre tous les jeux. La preuve d'apprentissage est la capacité à prévoir, modifier, tester et expliquer un programme qui fonctionne à son niveau.

# Fiche d'observation rapide

Pour chaque élève, relever une fois par jour :

| Indicateur | Non observé | Avec aide | Autonome | Preuve courte |
|---|---|---|---|---|
| Exécute et repère la sortie | □ | □ | □ | |
| Lit la dernière ligne d'une erreur | □ | □ | □ | |
| Prévoit un cas de test | □ | □ | □ | |
| Utilise des noms compréhensibles | □ | □ | □ | |
| Explique une décision de code | □ | □ | □ | |
| Demande une aide précise | □ | □ | □ | |

Cette observation sert à adapter l'accompagnement et à nourrir le bilan, jamais à classer les élèves.