# Mission Mars — initiation à Python en 3e

Parcours autonome de **24 heures** (4 jours de 6 heures) pour des élèves sans expérience de programmation, sur Ubuntu 24.04 avec Python 3 et PyCharm.

## Ordre de distribution recommandé

1. `pdf/01_Jour_1_Decollage.pdf`
2. `pdf/02_Jour_2_Pilotage.pdf`
3. `pdf/03_Jour_3_Base_martienne.pdf`
4. `pdf/04_Jour_4_Mission_finale.pdf`
5. `pdf/07_Auto_evaluation.pdf`

Documents d'accompagnement :

- `pdf/00_Guide_enseignant.pdf` : préparation et conduite du parcours ;
- `pdf/05_Indices_progressifs.pdf` : aide graduée, à consulter après une tentative ;
- `pdf/06_Corriges_expliques.pdf` : solutions à distribuer après les activités.

## Arborescence

- `sources/` : contenus modifiables des huit documents ;
- `pdf/` : PDF générés au format A4 ;
- `corriges_code/mission_mars/` : version finale exécutable du projet ;
- `REVUE_QUALITE.md` : compte rendu du cycle production, relecture, correction et validation ;
- `tools/build_pdfs.py` : générateur PDF ;
- `tools/validate_delivery.py` : contrôles de présence, contenu, format et exécution.

## Régénérer et valider

Depuis ce dossier :

```bash
python tools/build_pdfs.py
python tools/validate_delivery.py
```

La génération utilise ReportLab. Les PDF sont lisibles en couleur et restent compréhensibles en impression noir et blanc.

## Lancer le projet final de référence

```bash
python corriges_code/mission_mars/main.py
```

Le jeu ne demande aucune bibliothèque externe.
