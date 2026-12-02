from __future__ import annotations

from pathlib import Path
import re
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    Preformatted,
    ListFlowable,
    ListItem,
)
from reportlab.lib.enums import TA_CENTER

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUT = DOCS / "TaskFlow-ADR-Plan.pdf"

FILES = [
    DOCS / "but-final.md",
    DOCS / "plan-projet.md",
    DOCS / "administration-cible.md",
    DOCS / "adr" / "README.md",
] + sorted((DOCS / "adr").glob("ADR-*.md"))


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def md_inline(text: str) -> str:
    t = esc(text)
    codes = []

    def _code(m):
        codes.append(f"<font name='Courier'>{m.group(1)}</font>")
        return f"@@CODE{len(codes)-1}@@"

    t = re.sub(r"`([^`]+)`", _code, t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<i>\1</i>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", t)
    for i, code in enumerate(codes):
        t = t.replace(f"@@CODE{i}@@", code)
    return t


def parse_table(lines: list[str], i: int):
    rows = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
        rows.append(row)
        i += 1
    if len(rows) >= 2 and all(re.match(r"^:?-{3,}:?$", c) for c in rows[1]):
        header = rows[0]
        body = rows[2:]
    else:
        header = rows[0]
        body = rows[1:]
    return header, body, i


def build_story():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="DocTitle", parent=styles["Title"], alignment=TA_CENTER, fontSize=22, leading=26, spaceAfter=18, textColor=colors.HexColor("#1f2937")))
    styles.add(ParagraphStyle(name="DocSub", parent=styles["Normal"], alignment=TA_CENTER, fontSize=10, leading=14, textColor=colors.HexColor("#4b5563"), spaceAfter=24))
    styles.add(ParagraphStyle(name="H1", parent=styles["Heading1"], fontSize=16, leading=20, spaceBefore=10, spaceAfter=8, textColor=colors.HexColor("#111827")))
    styles.add(ParagraphStyle(name="H2", parent=styles["Heading2"], fontSize=13, leading=16, spaceBefore=8, spaceAfter=6, textColor=colors.HexColor("#1f2937")))
    styles.add(ParagraphStyle(name="H3", parent=styles["Heading3"], fontSize=11, leading=14, spaceBefore=6, spaceAfter=4, textColor=colors.HexColor("#374151")))
    styles.add(ParagraphStyle(name="Body", parent=styles["Normal"], fontSize=9, leading=12, spaceAfter=4))
    styles.add(ParagraphStyle(name="Cell", parent=styles["Normal"], fontSize=7.5, leading=10))
    styles.add(ParagraphStyle(name="CellHead", parent=styles["Normal"], fontSize=7.5, leading=10, textColor=colors.white, fontName="Helvetica-Bold"))
    styles.add(ParagraphStyle(name="CodeBlock", parent=styles["Code"], fontSize=7.5, leading=9, backColor=colors.HexColor("#f3f4f6"), borderPadding=4, spaceBefore=4, spaceAfter=6))

    story = []
    story.append(Paragraph("TaskFlow — But final, Plan complet et ADR", styles["DocTitle"]))
    story.append(Paragraph("Application cloud-native à base de microservices<br/>Généré automatiquement depuis les fichiers Markdown du dépôt", styles["DocSub"]))
    story.append(Paragraph("<b>Contenu</b>", styles["H2"]))
    for f in FILES:
        story.append(Paragraph(f"• {esc(f.relative_to(ROOT).as_posix())}", styles["Body"]))
    story.append(PageBreak())

    for idx, path in enumerate(FILES):
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        i = 0
        story.append(Paragraph(esc(path.relative_to(ROOT).as_posix()), styles["DocSub"]))
        while i < len(lines):
            line = lines.rstrip("\n") if False else lines[i]
            raw = line.rstrip()
            stripped = raw.strip()
            if not stripped:
                i += 1
                continue
            if stripped.startswith("```"):
                i += 1
                code_lines = []
                while i < len(lines) and not lines[i].strip().startswith("```"):
                    code_lines.append(lines[i])
                    i += 1
                i += 1 if i < len(lines) else 0
                code = "\n".join(code_lines)[:6000]
                story.append(Preformatted(code, styles["CodeBlock"]))
                continue
            if stripped.startswith("|"):
                header, body, i = parse_table(lines, i)
                table_data = [[Paragraph(md_inline(c), styles["CellHead"]) for c in header]]
                for row in body:
                    row = row + [""] * (len(header) - len(row))
                    table_data.append([Paragraph(md_inline(c), styles["Cell"]) for c in row[:len(header)]])
                col_count = max(len(header), 1)
                avail = A4[0] - 3 * cm
                col_width = avail / col_count
                table = Table(table_data, colWidths=[col_width] * col_count, repeatRows=1)
                table.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#374151")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f9fafb")]),
                    ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#d1d5db")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("PADDING", (0, 0), (-1, -1), 3),
                ]))
                story.append(table)
                story.append(Spacer(1, 0.2 * cm))
                continue
            if stripped.startswith("# "):
                story.append(Paragraph(md_inline(stripped[2:]), styles["H1"]))
            elif stripped.startswith("## "):
                story.append(Paragraph(md_inline(stripped[3:]), styles["H2"]))
            elif stripped.startswith("### "):
                story.append(Paragraph(md_inline(stripped[4:]), styles["H3"]))
            elif stripped.startswith("- [ ] ") or stripped.startswith("- [x] "):
                mark = "☐" if stripped.startswith("- [ ] ") else "☑"
                story.append(Paragraph(f"{mark} {md_inline(stripped[6:])}", styles["Body"]))
            elif stripped.startswith("- "):
                story.append(Paragraph(f"• {md_inline(stripped[2:])}", styles["Body"]))
            elif re.match(r"^\d+\.\s", stripped):
                m = re.match(r"^(\d+)\.\s(.*)", stripped)
                story.append(Paragraph(f"{m.group(1)}. {md_inline(m.group(2))}", styles["Body"]))
            elif stripped.startswith("> "):
                story.append(Paragraph(f"<i>{md_inline(stripped[2:])}</i>", styles["Body"]))
            else:
                story.append(Paragraph(md_inline(stripped), styles["Body"]))
            i += 1
        if idx < len(FILES) - 1:
            story.append(PageBreak())
    return story


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUT), pagesize=A4,
        leftMargin=1.5 * cm, rightMargin=1.5 * cm,
        topMargin=1.5 * cm, bottomMargin=1.5 * cm,
        title="TaskFlow - But final, Plan et ADR",
        author="TaskFlow Documentation",
    )
    story = build_story()
    doc.build(story)
    print(OUT)


if __name__ == "__main__":
    main()
