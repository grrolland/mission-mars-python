"""Contrôles automatiques du livrable Mission Mars.

Usage : python tools/validate_delivery.py
"""

from __future__ import annotations

import py_compile
import re
import subprocess
import sys
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
PDF_DIR = ROOT / "pdf"
CODE_DIR = ROOT / "corriges_code" / "mission_mars"

EXPECTED = {
    "00_Guide_enseignant.pdf": (8, ["24 heures", "différenciation", "Jour 4"]),
    "01_Jour_1_Decollage.pdf": (10, ["print", "input", "if", "Victoire"]),
    "02_Jour_2_Pilotage.pdf": (10, ["while", "for", "fonction", "return"]),
    "03_Jour_3_Base_martienne.pdf": (10, ["liste", "dictionnaire", "inventaire"]),
    "04_Jour_4_Mission_finale.pdf": (10, ["modules", "tester", "auto-évaluation"]),
    "05_Indices_progressifs.pdf": (6, ["J1", "J2", "J3", "J4"]),
    "06_Corriges_expliques.pdf": (14, ["Corrigé", "def ", "Mission Mars"]),
    "07_Auto_evaluation.pdf": (5, ["preuve", "Je sais", "progrès"]),
}


def validate_pdfs():
    errors = []
    actual = {path.name for path in PDF_DIR.glob("*.pdf")}
    expected = set(EXPECTED)
    if actual != expected:
        errors.append(f"Liste des PDF incorrecte. Attendus={sorted(expected)}, obtenus={sorted(actual)}")

    for name, (minimum_pages, terms) in EXPECTED.items():
        path = PDF_DIR / name
        if not path.exists():
            continue
        reader = PdfReader(str(path))
        page_count = len(reader.pages)
        if page_count < minimum_pages:
            errors.append(f"{name}: {page_count} pages, minimum attendu {minimum_pages}")
        texts = []
        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            texts.append(text)
            if page_number > 1 and len(text.strip()) < 45:
                errors.append(f"{name}: page {page_number} presque vide ({len(text.strip())} caractères)")
            width = float(page.mediabox.width)
            height = float(page.mediabox.height)
            if not (590 <= width <= 600 and 838 <= height <= 845):
                errors.append(f"{name}: format de page inattendu {width:.1f} × {height:.1f}")
        full_text = "\n".join(texts)
        if len(full_text) < 5000:
            errors.append(f"{name}: contenu trop court ({len(full_text)} caractères extraits)")
        for term in terms:
            if term.lower() not in full_text.lower():
                errors.append(f"{name}: terme de contrôle absent: {term!r}")

    return errors


def validate_reference_code():
    errors = []
    for name in ["donnees.py", "jeu.py", "main.py"]:
        path = CODE_DIR / name
        try:
            py_compile.compile(str(path), doraise=True)
        except Exception as exc:  # diagnostic de livraison
            errors.append(f"{name}: compilation impossible: {exc}")

    sys.path.insert(0, str(CODE_DIR))
    try:
        import jeu

        joueur = jeu.initialiser_joueur("Alex")
        assert joueur["salle"] == "sas"

        message = jeu.se_deplacer(joueur, "nord")
        assert joueur["salle"] == "corridor" and joueur["oxygene"] == 17, message
        message = jeu.prendre_objet(joueur)
        assert "câble de données" in joueur["inventaire"], message

        oxygene_avant = joueur["oxygene"]
        jeu.se_deplacer(joueur, "haut")
        assert joueur["salle"] == "corridor"
        assert joueur["oxygene"] == oxygene_avant
        jeu.prendre_objet(joueur)
        assert joueur["inventaire"].count("câble de données") == 1

        jeu.se_deplacer(joueur, "ouest")
        jeu.prendre_objet(joueur)  # clé plate
        jeu.se_deplacer(joueur, "est")
        jeu.se_deplacer(joueur, "est")
        assert "Réparation réussie" in jeu.reparer(joueur)  # pompe
        jeu.prendre_objet(joueur)  # cellule d'énergie
        jeu.se_deplacer(joueur, "ouest")
        jeu.se_deplacer(joueur, "ouest")
        assert "Réparation réussie" in jeu.reparer(joueur)  # robot
        jeu.se_deplacer(joueur, "est")
        jeu.se_deplacer(joueur, "nord")
        assert "Réparation réussie" in jeu.reparer(joueur)  # antenne

        assert jeu.mission_reussie(joueur)
        assert len(joueur["reparations"]) == 3
        assert joueur["oxygene"] == 10
        assert jeu.calculer_score(joueur) == 400

        commandes = "\n".join(
            [
                "Alex",
                "nord", "prendre",
                "ouest", "prendre",
                "est", "est", "reparer", "prendre",
                "ouest", "ouest", "reparer",
                "est", "nord", "reparer",
            ]
        ) + "\n"
        execution = subprocess.run(
            [sys.executable, str(CODE_DIR / "main.py")],
            input=commandes,
            text=True,
            capture_output=True,
            cwd=CODE_DIR,
            timeout=10,
            check=False,
        )
        assert execution.returncode == 0, execution.stderr
        assert "La base est sauvée" in execution.stdout
        assert "Score final : 400 points" in execution.stdout
    except Exception as exc:
        errors.append(f"Implémentation de référence: scénario de contrôle en échec: {exc}")
    finally:
        sys.path.pop(0)
    return errors


def validate_correction_snippets():
    """Vérifie que chaque solution Python complète est syntaxiquement valide."""
    errors = []
    source = ROOT / "sources" / "06-corriges.md"
    text = source.read_text(encoding="utf-8")
    blocks = re.findall(r"```python\n(.*?)```", text, flags=re.DOTALL)
    for index, block in enumerate(blocks, start=1):
        try:
            compile(block, f"corriges-bloc-{index}", "exec")
        except SyntaxError as exc:
            errors.append(
                f"Corrigés, bloc Python {index}: {exc.msg} à la ligne {exc.lineno}"
            )
    if len(blocks) < 30:
        errors.append(f"Corrigés: seulement {len(blocks)} blocs Python détectés")
    return errors


def main():
    errors = (
        validate_pdfs()
        + validate_reference_code()
        + validate_correction_snippets()
    )
    if errors:
        print("VALIDATION EN ÉCHEC")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)
    print("VALIDATION RÉUSSIE")
    print(f"- {len(EXPECTED)} PDF présents, lisibles et au format A4")
    print("- contenu minimal et repères pédagogiques contrôlés")
    print("- code final compilé et scénario fonctionnel exécuté")


if __name__ == "__main__":
    main()
