"""Fonctions qui font fonctionner Mission Mars."""

from donnees import OXYGENE_INITIAL, REPARATIONS, SALLES


def initialiser_joueur(nom):
    """Crée et renvoie l'état du joueur au début de la mission."""
    return {
        "nom": nom,
        "salle": "sas",
        "oxygene": OXYGENE_INITIAL,
        "inventaire": [],
        "objets_pris": [],
        "reparations": [],
    }


def afficher_etat(joueur):
    """Affiche les informations utiles sans modifier le jeu."""
    salle = SALLES[joueur["salle"]]
    print("\n" + "=" * 54)
    print(f"Lieu : {salle['nom']} | Oxygène : {joueur['oxygene']}")
    print(salle["description"])
    print("Sorties : " + ", ".join(salle["sorties"]))
    print(f"Réparations : {len(joueur['reparations'])}/{len(REPARATIONS)}")


def se_deplacer(joueur, direction):
    """Déplace le joueur si la direction existe et renvoie un message."""
    sorties = SALLES[joueur["salle"]]["sorties"]
    if direction not in sorties:
        return "Impossible d'aller par là. Observe les sorties disponibles."

    joueur["salle"] = sorties[direction]
    joueur["oxygene"] -= 1
    return f"Tu te diriges vers {SALLES[joueur['salle']]['nom']}."


def prendre_objet(joueur):
    """Ajoute l'objet de la salle à l'inventaire s'il est disponible."""
    identifiant_salle = joueur["salle"]
    objet = SALLES[identifiant_salle]["objet"]

    if objet is None:
        return "Il n'y a rien à prendre ici."
    if identifiant_salle in joueur["objets_pris"]:
        return "Tu as déjà pris l'objet de cette salle."

    joueur["inventaire"].append(objet)
    joueur["objets_pris"].append(identifiant_salle)
    return f"Objet ajouté à l'inventaire : {objet}."


def reparer(joueur):
    """Répare l'équipement de la salle lorsque l'outil est présent."""
    identifiant_salle = joueur["salle"]
    if identifiant_salle not in REPARATIONS:
        return "Aucun équipement à réparer ici."
    if identifiant_salle in joueur["reparations"]:
        return "Cet équipement est déjà réparé."

    reparation = REPARATIONS[identifiant_salle]
    outil = reparation["outil"]
    if outil not in joueur["inventaire"]:
        return f"Il te faut : {outil}."

    joueur["reparations"].append(identifiant_salle)
    return f"Réparation réussie : {reparation['nom']} !"


def afficher_inventaire(joueur):
    """Affiche les objets transportés."""
    if joueur["inventaire"]:
        print("Inventaire : " + ", ".join(joueur["inventaire"]))
    else:
        print("Inventaire vide.")


def afficher_aide():
    """Affiche les commandes comprises par le jeu."""
    print("Commandes : nord, sud, est, ouest, prendre, reparer,")
    print("            inventaire, observer, aide, quitter")


def mission_reussie(joueur):
    """Renvoie True lorsque tous les équipements sont réparés."""
    return len(joueur["reparations"]) == len(REPARATIONS)


def calculer_score(joueur):
    """Calcule un score simple qui récompense les réparations et l'oxygène."""
    return len(joueur["reparations"]) * 100 + joueur["oxygene"] * 10


def jouer():
    """Lance la boucle principale du jeu."""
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
            print("Commande inconnue. Écris 'aide' pour voir la liste.")

    if mission_reussie(joueur):
        print(f"\nBravo {joueur['nom']} ! La base est sauvée.")
        print(f"Score final : {calculer_score(joueur)} points")
    else:
        print("\nRéserve d'oxygène épuisée. Analyse ton trajet et réessaie.")
