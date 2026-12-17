"""Génère les PDF du parcours Mission Mars depuis les sources Markdown.

Usage : python tools/build_pdfs.py
"""

from __future__ import annotations

import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Preformatted,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"
OUTPUT = ROOT / "pdf"

DOCUMENTS = [
    {
        "source": "00-guide-enseignant.md",
        "output": "00_Guide_enseignant.pdf",
        "title": "Mission Mars",
        "subtitle": "Guide enseignant — parcours Python débutant de 24 heures",
        "audience": "Préparation, accompagnement et différenciation",
        "color": "#6D3AC1",
    },
    {
        "source": "01-jour-1.md",
        "output": "01_Jour_1_Decollage.pdf",
        "title": "Jour 1 — Décollage",
        "subtitle": "Faire parler le programme et prendre des décisions",
        "audience": "Cahier de mission élève — 6 heures",
        "color": "#006D77",
    },
    {
        "source": "02-jour-2.md",
        "output": "02_Jour_2_Pilotage.pdf",
        "title": "Jour 2 — Pilotage",
        "subtitle": "Répéter, sécuriser les saisies et créer des fonctions",
        "audience": "Cahier de mission élève — 6 heures",
        "color": "#B45309",
    },
    {
        "source": "03-jour-3.md",
        "output": "03_Jour_3_Base_martienne.pdf",
        "title": "Jour 3 — Base martienne",
        "subtitle": "Organiser les données et construire le moteur du jeu",
        "audience": "Cahier de mission élève — 6 heures",
        "color": "#9F1239",
    },
    {
        "source": "04-jour-4.md",
        "output": "04_Jour_4_Mission_finale.pdf",
        "title": "Jour 4 — Mission finale",
        "subtitle": "Assembler, tester, améliorer et présenter Mission Mars",
        "audience": "Cahier de mission élève — 6 heures",
        "color": "#1D4ED8",
    },
    {
        "source": "05-indices.md",
        "output": "05_Indices_progressifs.pdf",
        "title": "Centre d'assistance",
        "subtitle": "Indices progressifs pour se débloquer sans perdre le défi",
        "audience": "À ouvrir seulement après une vraie tentative",
        "color": "#A16207",
    },
    {
        "source": "06-corriges.md",
        "output": "06_Corriges_expliques.pdf",
        "title": "Corrigés expliqués",
        "subtitle": "Solutions, explications et code final de Mission Mars",
        "audience": "À distribuer après les activités concernées",
        "color": "#166534",
    },
    {
        "source": "07-auto-evaluation.md",
        "output": "07_Auto_evaluation.pdf",
        "title": "Carnet d'auto-évaluation",
        "subtitle": "Observer ses progrès et préparer la suite",
        "audience": "Élève — bilan individuel sans note",
        "color": "#7E22CE",
    },
]

CALLOUT_COLORS = {
    "OBJECTIF": ("#DFF5F2", "#006D77"),
    "MISSION": ("#E8EEFF", "#1D4ED8"),
    "VICTOIRE": ("#E3F5E8", "#166534"),
    "QUALITE": ("#F0E8FF", "#6D3AC1"),
    "SECURITE": ("#FFF3D6", "#A16207"),
    "STOP": ("#FFE5E5", "#B91C1C"),
    "INDICE": ("#FFF7D6", "#A16207"),
    "PROF": ("#EDE9FE", "#6D3AC1"),
    "TEMPS": ("#E5F3FF", "#0369A1"),
    "BILAN": ("#F3F4F6", "#374151"),
}


def register_fonts() -> tuple[str, str, str, str]:
    """Enregistre Arial et Consolas si elles sont disponibles sous Windows."""
    font_dir = Path("C:/Windows/Fonts")
    files = {
        "MissionSans": font_dir / "arial.ttf",
        "MissionSans-Bold": font_dir / "arialbd.ttf",
        "MissionSans-Italic": font_dir / "ariali.ttf",
        "MissionMono": font_dir / "consola.ttf",
    }
    if all(path.exists() for path in files.values()):
        for name, path in files.items():
            pdfmetrics.registerFont(TTFont(name, str(path)))
        pdfmetrics.registerFontFamily(
            "MissionSans",
            normal="MissionSans",
            bold="MissionSans-Bold",
            italic="MissionSans-Italic",
            boldItalic="MissionSans-Bold",
        )
        return "MissionSans", "MissionSans-Bold", "MissionSans-Italic", "MissionMono"
    return "Helvetica", "Helvetica-Bold", "Helvetica-Oblique", "Courier"


FONT, FONT_BOLD, FONT_ITALIC, FONT_MONO = register_fonts()


def make_styles(accent: str):
    base = getSampleStyleSheet()
    return {
        "body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=10.2,
            leading=14.2,
            textColor=colors.HexColor("#1F2937"),
            spaceAfter=6,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=8.4,
            leading=11,
            textColor=colors.HexColor("#4B5563"),
        ),
        "h1": ParagraphStyle(
            "H1",
            parent=base["Heading1"],
            fontName=FONT_BOLD,
            fontSize=20,
            leading=24,
            textColor=colors.HexColor(accent),
            spaceBefore=10,
            spaceAfter=9,
            keepWithNext=True,
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=base["Heading2"],
            fontName=FONT_BOLD,
            fontSize=15,
            leading=19,
            textColor=colors.HexColor("#27364B"),
            spaceBefore=12,
            spaceAfter=7,
            keepWithNext=True,
        ),
        "h3": ParagraphStyle(
            "H3",
            parent=base["Heading3"],
            fontName=FONT_BOLD,
            fontSize=12,
            leading=15,
            textColor=colors.HexColor(accent),
            spaceBefore=9,
            spaceAfter=5,
            keepWithNext=True,
        ),
        "list": ParagraphStyle(
            "List",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=10,
            leading=13.5,
            leftIndent=15,
            firstLineIndent=-10,
            spaceAfter=3,
        ),
        "code": ParagraphStyle(
            "Code",
            parent=base["Code"],
            fontName=FONT_MONO,
            fontSize=7.6,
            leading=10,
            leftIndent=8,
            rightIndent=8,
            borderPadding=8,
            borderColor=colors.HexColor("#CBD5E1"),
            borderWidth=0.6,
            borderRadius=3,
            backColor=colors.HexColor("#F8FAFC"),
            spaceBefore=5,
            spaceAfter=8,
        ),
        "callout": ParagraphStyle(
            "Callout",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=9.5,
            leading=13.2,
            textColor=colors.HexColor("#1F2937"),
        ),
        "cover_title": ParagraphStyle(
            "CoverTitle",
            parent=base["Title"],
            fontName=FONT_BOLD,
            fontSize=29,
            leading=34,
            alignment=TA_LEFT,
            textColor=colors.white,
            spaceAfter=12,
        ),
        "cover_subtitle": ParagraphStyle(
            "CoverSubtitle",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=15,
            leading=20,
            textColor=colors.white,
            spaceAfter=18,
        ),
        "cover_meta": ParagraphStyle(
            "CoverMeta",
            parent=base["BodyText"],
            fontName=FONT_BOLD,
            fontSize=10.5,
            leading=14,
            textColor=colors.HexColor("#EAF2FF"),
        ),
        "table": ParagraphStyle(
            "TableCell",
            parent=base["BodyText"],
            fontName=FONT,
            fontSize=8.2,
            leading=10.5,
            textColor=colors.HexColor("#1F2937"),
        ),
        "table_head": ParagraphStyle(
            "TableHead",
            parent=base["BodyText"],
            fontName=FONT_BOLD,
            fontSize=8.2,
            leading=10.5,
            textColor=colors.white,
            alignment=TA_CENTER,
        ),
    }


def inline_markup(text: str) -> str:
    """Convertit un petit sous-ensemble Markdown en balises ReportLab."""
    value = html.escape(text.strip())
    value = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", value)
    value = re.sub(r"`(.+?)`", rf'<font name="{FONT_MONO}">\1</font>', value)
    value = re.sub(r"\*(.+?)\*", r"<i>\1</i>", value)
    return value


def callout(kind: str, text: str, styles, width: float):
    bg, fg = CALLOUT_COLORS.get(kind, ("#EEF2F7", "#374151"))
    label = Paragraph(
        f'<font color="{fg}"><b>{html.escape(kind)}</b></font>', styles["callout"]
    )
    body = Paragraph(inline_markup(text), styles["callout"])
    box = Table([[label, body]], colWidths=[2.2 * cm, width - 2.2 * cm])
    box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg)),
                ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor(fg)),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return KeepTogether([Spacer(1, 4), box, Spacer(1, 7)])


def parse_table(lines: list[str], styles, width: float):
    rows = []
    for index, line in enumerate(lines):
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        style = styles["table_head"] if index == 0 else styles["table"]
        rows.append([Paragraph(inline_markup(cell), style) for cell in cells])
    columns = max(len(row) for row in rows)
    for row in rows:
        row.extend([Paragraph("", styles["table"])] * (columns - len(row)))
    table = Table(rows, colWidths=[width / columns] * columns, repeatRows=1, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#334155")),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#94A3B8")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    return table


def markdown_to_story(text: str, styles, content_width: float):
    lines = text.replace("\r\n", "\n").split("\n")
    story = []
    paragraph_buffer: list[str] = []
    index = 0

    def flush_paragraph():
        if paragraph_buffer:
            story.append(Paragraph(inline_markup(" ".join(paragraph_buffer)), styles["body"]))
            paragraph_buffer.clear()

    while index < len(lines):
        raw = lines[index]
        line = raw.rstrip()
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_paragraph()
            code_lines = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith("```"):
                code_lines.append(lines[index].replace("\t", "    "))
                index += 1
            code = "\n".join(code_lines).rstrip()
            story.append(Preformatted(code, styles["code"], maxLineLength=92))
        elif stripped == "[[PAGEBREAK]]":
            flush_paragraph()
            story.append(PageBreak())
        elif stripped.startswith("# "):
            flush_paragraph()
            story.append(Paragraph(inline_markup(stripped[2:]), styles["h1"]))
        elif stripped.startswith("## "):
            flush_paragraph()
            story.append(Paragraph(inline_markup(stripped[3:]), styles["h2"]))
        elif stripped.startswith("### "):
            flush_paragraph()
            story.append(Paragraph(inline_markup(stripped[4:]), styles["h3"]))
        elif stripped.startswith("> ") and " | " in stripped:
            flush_paragraph()
            kind, message = stripped[2:].split(" | ", 1)
            story.append(callout(kind.strip().upper(), message, styles, content_width))
        elif stripped.startswith("| ") and index + 1 < len(lines) and re.match(
            r"^\s*\|?[\s:\-|]+\|?\s*$", lines[index + 1]
        ):
            flush_paragraph()
            table_lines = [line]
            index += 2  # saute la ligne de séparation Markdown
            while index < len(lines) and lines[index].strip().startswith("|"):
                table_lines.append(lines[index])
                index += 1
            story.append(parse_table(table_lines, styles, content_width))
            story.append(Spacer(1, 8))
            continue
        elif re.match(r"^[-*] ", stripped):
            flush_paragraph()
            item = stripped[2:]
            story.append(Paragraph("• " + inline_markup(item), styles["list"]))
        elif re.match(r"^\d+\. ", stripped):
            flush_paragraph()
            number, item = stripped.split(". ", 1)
            story.append(Paragraph(f"{number}. " + inline_markup(item), styles["list"]))
        elif stripped == "---":
            flush_paragraph()
            rule = Table([[""]], colWidths=[content_width], rowHeights=[1])
            rule.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#CBD5E1"))]))
            story.extend([Spacer(1, 5), rule, Spacer(1, 7)])
        elif not stripped:
            flush_paragraph()
        else:
            paragraph_buffer.append(stripped)
        index += 1

    flush_paragraph()
    return story


class MissionDocTemplate(BaseDocTemplate):
    def __init__(self, filename: str, header_title: str, accent: str, **kwargs):
        super().__init__(filename, pagesize=A4, **kwargs)
        self.document_title = header_title
        self.accent = colors.HexColor(accent)
        frame = Frame(
            1.8 * cm,
            1.65 * cm,
            A4[0] - 3.6 * cm,
            A4[1] - 3.15 * cm,
            id="content",
        )
        self.addPageTemplates(PageTemplate(id="main", frames=[frame], onPage=self.decorate_page))

    def decorate_page(self, canvas, doc):
        canvas.saveState()
        width, height = A4
        canvas.setFillColor(self.accent)
        canvas.rect(0, height - 0.28 * cm, width, 0.28 * cm, fill=1, stroke=0)
        if doc.page > 1:
            canvas.setFont(FONT, 8)
            canvas.setFillColor(colors.HexColor("#64748B"))
            canvas.drawString(1.8 * cm, height - 1.1 * cm, self.document_title)
            canvas.drawRightString(width - 1.8 * cm, 0.9 * cm, f"Page {doc.page}")
            canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
            canvas.line(1.8 * cm, 1.2 * cm, width - 1.8 * cm, 1.2 * cm)
        canvas.restoreState()


def cover_story(meta, styles, content_width: float):
    accent = colors.HexColor(meta["color"])
    panel = Table(
        [
            [Paragraph(meta["title"], styles["cover_title"])],
            [Paragraph(meta["subtitle"], styles["cover_subtitle"])],
            [Paragraph(meta["audience"], styles["cover_meta"])],
        ],
        colWidths=[content_width],
        rowHeights=[None, None, None],
    )
    panel.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), accent),
                ("LEFTPADDING", (0, 0), (-1, -1), 22),
                ("RIGHTPADDING", (0, 0), (-1, -1), 22),
                ("TOPPADDING", (0, 0), (-1, 0), 34),
                ("BOTTOMPADDING", (0, -1), (-1, -1), 30),
            ]
        )
    )
    identity = Table(
        [
            ["Nom :", "____________________________________________"],
            ["Groupe :", "__________________", "Date :", "__________________"],
        ],
        colWidths=[1.8 * cm, 8.5 * cm, 1.5 * cm, 4.5 * cm],
    )
    identity.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (-1, -1), FONT),
                ("FONTSIZE", (0, 0), (-1, -1), 9.5),
                ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#475569")),
                ("SPAN", (1, 0), (-1, 0)),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return [
        Spacer(1, 2.2 * cm),
        panel,
        Spacer(1, 1.1 * cm),
        Paragraph(
            "Une aventure progressive : comprendre, essayer, observer, corriger, réussir.",
            ParagraphStyle(
                "CoverTagline",
                parent=styles["body"],
                fontName=FONT_ITALIC,
                fontSize=13,
                leading=18,
                alignment=TA_CENTER,
                textColor=colors.HexColor("#334155"),
            ),
        ),
        Spacer(1, 1.5 * cm),
        identity,
        Spacer(1, 1.5 * cm),
        Paragraph(
            "Python 3 • Ubuntu 24.04 • PyCharm • Niveau 3e • Débutants complets",
            ParagraphStyle(
                "CoverFooter",
                parent=styles["small"],
                alignment=TA_CENTER,
                fontName=FONT_BOLD,
            ),
        ),
        PageBreak(),
    ]


def build_document(meta: dict) -> Path:
    source_path = SOURCES / meta["source"]
    output_path = OUTPUT / meta["output"]
    styles = make_styles(meta["color"])
    content_width = A4[0] - 3.6 * cm
    doc = MissionDocTemplate(
        str(output_path),
        meta["title"],
        meta["color"],
        leftMargin=1.8 * cm,
        rightMargin=1.8 * cm,
        topMargin=1.65 * cm,
        bottomMargin=1.5 * cm,
        title=meta["title"],
        author="Parcours pédagogique Mission Mars",
        subject="Initiation progressive à Python pour élèves de 3e",
    )
    story = cover_story(meta, styles, content_width)
    story.extend(markdown_to_story(source_path.read_text(encoding="utf-8"), styles, content_width))
    doc.build(story)
    return output_path


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    built = [build_document(meta) for meta in DOCUMENTS]
    print(f"{len(built)} PDF générés dans {OUTPUT}")
    for path in built:
        print(f"- {path.name}")


if __name__ == "__main__":
    main()
