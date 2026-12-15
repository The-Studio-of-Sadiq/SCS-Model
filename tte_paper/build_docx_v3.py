"""Build TTE_Model_Paper_v3.docx from TTE_paper_v3.md with pandoc (native Word equations) and style it.

Run with the scratch venv that has pypandoc_binary and python-docx:
    <venv>/Scripts/python build_docx.py
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import pypandoc
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches

HERE = Path(__file__).parent
MD = HERE / "TTE_paper_v3.md"
REF = HERE / "reference.docx"
OUT = HERE / "TTE_Model_Paper_v3.docx"
FONT = "Times New Roman"


def make_reference() -> None:
    """Create a pandoc reference.docx with academic styling."""
    pandoc = pypandoc.get_pandoc_path()
    with open(REF, "wb") as fh:
        subprocess.run([pandoc, "--print-default-data-file", "reference.docx"],
                       stdout=fh, check=True)
    doc = Document(REF)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)  # A4
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Inches(1.0))
    sizes = {"Normal": 11, "Body Text": 11, "First Paragraph": 11, "Compact": 10,
             "Title": 16, "Heading 1": 13, "Heading 2": 11.5, "Heading 3": 11,
             "Abstract": 10.5, "Image Caption": 9.5, "Table Caption": 9.5,
             "Bibliography": 10, "Author": 11, "Date": 11}
    for st in doc.styles:
        if st.type != 1:  # paragraph styles only
            continue
        f = st.font
        f.name = FONT
        rpr = st.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rfonts.set(qn(a), FONT)
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
            if rfonts.get(qn(a)) is not None:
                del rfonts.attrib[qn(a)]
        if st.name in sizes:
            f.size = Pt(sizes[st.name])
        if st.name.startswith("Heading") or st.name == "Title":
            f.color.rgb = RGBColor(0, 0, 0)
            f.bold = True
            f.italic = False
            pf = st.paragraph_format
            pf.space_before = Pt(14 if st.name == "Heading 1" else 10)
            pf.space_after = Pt(6)
            pf.keep_with_next = True
        if st.name in ("Body Text", "First Paragraph"):
            pf = st.paragraph_format
            pf.space_after = Pt(6)
            pf.line_spacing = 1.15
            pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if st.name in ("Image Caption", "Table Caption"):
            st.font.italic = False
            st.paragraph_format.space_after = Pt(10)
    doc.styles["Title"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.save(REF)


def set_cell_borders(table) -> None:
    """Academic three-line-ish table: thin borders everywhere, header shaded."""
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "808080")
        borders.append(el)
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    tblPr.append(borders)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for ri, row in enumerate(table.rows):
        for cell in row.cells:
            if ri == 0:
                tcPr = cell._tc.get_or_add_tcPr()
                shd = OxmlElement("w:shd")
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:color"), "auto")
                shd.set(qn("w:fill"), "E7EBF0")
                tcPr.append(shd)
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(1)
                p.paragraph_format.space_before = Pt(1)
                for r in p.runs:
                    r.font.size = Pt(8.5)
                    if ri == 0:
                        r.font.bold = True


def main() -> None:
    make_reference()
    pypandoc.convert_file(
        str(MD), "docx", outputfile=str(OUT),
        extra_args=[f"--reference-doc={REF}", f"--resource-path={HERE}"],
    )
    doc = Document(OUT)
    for t in doc.tables:
        set_cell_borders(t)
    # Centre figures; keep table-title paragraphs with their tables
    for p in doc.paragraphs:
        if p.style.name in ("Captioned Figure", "Figure") or p._p.xpath(".//pic:pic"):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
        txt = p.text.strip()
        if txt.startswith("Table ") and p.runs and p.runs[0].bold:
            p.paragraph_format.keep_with_next = True
    # Author block centred (first paragraphs after title, before Abstract)
    for p in doc.paragraphs[:8]:
        if p.style.name == "Title":
            continue
        if p.text.strip() == "Abstract":
            break
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.core_properties.author = "Golam Kuadir Khan Prince"
    doc.core_properties.title = "The Task-Technology Equilibrium (TTE) Model"
    doc.save(OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
