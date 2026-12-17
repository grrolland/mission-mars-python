# Revue qualité — Mission Mars

Date de validation : 17 décembre 2026

## Périmètre livré

- 8 PDF A4, 101 pages au total ;
- 4 cahiers élèves correspondant à 4 jours de 6 heures ;
- 1 guide enseignant ;
- 1 recueil d'indices progressifs ;
- 1 recueil de corrigés expliqués ;
- 1 carnet d'auto-évaluation sans note ;
- code final de référence en trois modules ;
- sources modifiables et scripts de génération/validation.

## Cycle effectué

### 1. Production

La progression a été construite autour d'un projet unique, Mission Mars, avec huit demi-journées. Chaque notion donne immédiatement lieu à un résultat visible : affichage, dialogue, décision, boucle, fonction, inventaire, exploration puis jeu final.

### 2. Relecture

La relecture a porté sur :

- l'adaptation à des débutants complets de 3e ;
- la charge de chaque demi-journée et la présence de pauses ;
- la continuité entre les jours et les points de reprise ;
- la couverture de chaque défi par des indices et un corrigé ;
- l'explication des règles de qualité et d'architecture ;
- les cas limites, erreurs utilisateur et scénarios de test ;
- la séparation entre supports élèves, indices et solutions ;
- la lisibilité visuelle d'un échantillon de couvertures, pages de cours, tableaux, code et formulaires.

### 3. Corrections appliquées

- correction d'un conflit entre le titre d'en-tête et les métadonnées du générateur PDF ;
- correction d'une attente trop précise dans le scénario automatique d'inventaire ;
- suppression de deux indentations ambiguës dans des exemples du corrigé ;
- ajout de renvois explicites manquants pour que chaque défi possède un indice et un corrigé ;
- ajout d'un contrôle syntaxique de tous les blocs Python du corrigé ;
- ajout d'un parcours gagnant complet, par appels de fonctions puis par exécution interactive de `main.py`.

### 4. Validation finale

La commande suivante réussit :

```bash
python tools/validate_delivery.py
```

Elle vérifie notamment :

- la présence exacte des huit PDF ;
- le format A4, un volume minimal et l'absence de page de contenu vide ;
- la présence des principaux repères pédagogiques ;
- la compilation des scripts et des trois modules du jeu ;
- la syntaxe de tous les extraits Python du corrigé ;
- un déplacement invalide sans consommation d'oxygène ;
- l'impossibilité de dupliquer un objet ;
- les trois réparations avec les bons outils ;
- une partie interactive complète aboutissant à la victoire avec 10 unités d'oxygène et 400 points.

La couverture automatisée confirme également que tous les défis numérotés J1 à J4 sont présents dans le recueil d'indices et dans le recueil de corrigés.

## Vérification des critères demandés

| Critère | Réponse du livrable |
|---|---|
| 24 heures | 4 jours × 2 demi-journées de 3 heures |
| Débutants complets | démarrage par création du projet et premier `print` |
| Autonomie | protocole de déblocage, jalons, tests et indices gradués |
| Motivation | scénario continu, petites victoires et projet jouable |
| Progressivité | variables → conditions → boucles → fonctions → collections → modules |
| Qualité du code | noms, tests, fonctions courtes, absence de duplication, versions stables |
| Architecture | séparation `main.py`, `jeu.py`, `donnees.py` expliquée et justifiée |
| Environnement | consignes Ubuntu 24.04, Python 3 et PyCharm ; secours par terminal |
| Solutions séparées | indices et corrigés dans deux PDF distincts |
| Auto-évaluation | quatre bilans quotidiens, preuves et bilan final sans note |

## Limite connue

La cohérence pédagogique et le fonctionnement technique sont vérifiés, mais le parcours n'a pas été observé avec une classe réelle dans ce contexte. Après une première utilisation, il sera utile de noter les durées réelles, les blocages récurrents et les activités terminées trop vite afin d'ajuster le rythme sans changer les objectifs.