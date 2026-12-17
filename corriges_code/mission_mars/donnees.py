"""Données fixes du jeu Mission Mars."""

OXYGENE_INITIAL = 18

SALLES = {
    "sas": {
        "nom": "Sas d'entrée",
        "description": "La porte extérieure est verrouillée. Le corridor est au nord.",
        "sorties": {"nord": "corridor"},
        "objet": "badge de commandement",
    },
    "corridor": {
        "nom": "Corridor central",
        "description": "Des voyants rouges clignotent sur les quatre portes.",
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
        "description": "Le robot de maintenance attend une nouvelle énergie.",
        "sorties": {"est": "corridor"},
        "objet": "clé plate",
    },
    "controle": {
        "nom": "Salle de contrôle",
        "description": "L'antenne ne transmet plus vers la Terre.",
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
