"""Rend un échantillon de pages pour la relecture visuelle des PDF."""

from pathlib import Path

import fitz
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
PDF_DIR = ROOT / "pdf"
OUT_DIR = ROOT / ".review"


def render_page(pdf_path, page_index, scale=1.5):
    document = fitz.open(pdf_path)
    page = document[page_index]
    pixmap = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
    image = Image.frombytes("RGB", [pixmap.width, pixmap.height], pixmap.samples)
    document.close()
    return image


def main():
    OUT_DIR.mkdir(exist_ok=True)
    pdfs = sorted(PDF_DIR.glob("*.pdf"))
    thumbs = []
    for path in pdfs:
        image = render_page(path, 0, 0.8)
        width = 260
        height = int(image.height * width / image.width)
        image = image.resize((width, height))
        thumbs.append((path.name, image))

    columns = 4
    cell_w = 285
    cell_h = 400
    rows = (len(thumbs) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * cell_w, rows * cell_h), "white")
    draw = ImageDraw.Draw(sheet)
    for index, (name, image) in enumerate(thumbs):
        x = (index % columns) * cell_w + 12
        y = (index // columns) * cell_h + 28
        sheet.paste(image, (x, y))
        draw.text((x, 7 + (index // columns) * cell_h), name, fill="black")
    sheet.save(OUT_DIR / "couvertures.png")

    samples = [
        ("01_Jour_1_Decollage.pdf", 4, "jour1_page5.png"),
        ("04_Jour_4_Mission_finale.pdf", 7, "jour4_page8.png"),
        ("06_Corriges_expliques.pdf", 11, "corriges_page12.png"),
        ("07_Auto_evaluation.pdf", 4, "autoevaluation_page5.png"),
    ]
    for pdf_name, page_index, output_name in samples:
        render_page(PDF_DIR / pdf_name, page_index, 1.6).save(OUT_DIR / output_name)

    print(f"Échantillons rendus dans {OUT_DIR}")


if __name__ == "__main__":
    main()
