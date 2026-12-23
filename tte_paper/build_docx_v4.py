"""Build TTE_Model_Paper_v4.docx from TTE_paper_v4.md as a journal-style manuscript.

Needs pypandoc_binary and python-docx. Equations become native Word equations.
"""
import copy
import re
import subprocess
import tempfile
from pathlib import Path

import pypandoc
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

HERE = Path(__file__).parent
MD, OUT = HERE / "TTE_paper_v4.md", HERE / "TTE_Model_Paper_v4.docx"
FONT, WIDTH = "Times New Roman", 6.27   # text width in inches: A4 with 1-inch margins

# name: (size, bold, italic, alignment, first-line indent, left indent, before, after, line spacing, keep with next)
STYLES = {
    "Normal": (11, 0, 0, None, 0, 0, 0, 0, 1.0, 0),
    "Body Text": (11, 0, 0, AL.JUSTIFY, .25, 0, 0, 0, 1.15, 0),
    "First Paragraph": (11, 0, 0, AL.JUSTIFY, 0, 0, 0, 0, 1.15, 0),
    "Compact": (9.5, 0, 0, None, 0, 0, 1, 1, 1.0, 0),
    "Title": (16, 1, 0, AL.CENTER, 0, 0, 0, 14, 1.0, 1),
    "Author": (12, 0, 0, AL.CENTER, 0, 0, 0, 4, 1.0, 1),
    "Affiliation": (10, 0, 1, AL.CENTER, 0, 0, 0, 3, 1.0, 1),
    "Abstract Title": (11, 1, 0, AL.CENTER, 0, 0, 14, 4, 1.0, 1),
    "Abstract": (10, 0, 0, AL.JUSTIFY, 0, .4, 0, 8, 1.05, 0),
    "Keywords": (10, 0, 0, AL.JUSTIFY, 0, .4, 0, 4, 1.05, 0),
    "Heading 1": (13, 1, 0, AL.LEFT, 0, 0, 16, 6, 1.0, 1),
    "Heading 2": (11, 1, 1, AL.LEFT, 0, 0, 10, 4, 1.0, 1),
    "Theorem": (11, 0, 1, AL.JUSTIFY, 0, 0, 6, 4, 1.15, 0),
    "Theorem Item": (11, 0, 1, AL.JUSTIFY, 0, .25, 0, 3, 1.15, 0),
    "Table Title": (10, 0, 0, AL.CENTER, 0, 0, 12, 4, 1.0, 1),
    "Table Note": (9, 0, 0, AL.JUSTIFY, 0, 0, 3, 12, 1.0, 0),
    "Image Caption": (10, 0, 0, AL.JUSTIFY, 0, 0, 4, 12, 1.0, 0),
    "Captioned Figure": (11, 0, 0, AL.CENTER, 0, 0, 10, 0, 1.0, 1),
    "Bibliography": (10, 0, 0, AL.LEFT, -.3, .3, 0, 4, 1.0, 0),
}


def make_reference(path):
    with open(path, "wb") as fh:
        subprocess.run([pypandoc.get_pandoc_path(), "--print-default-data-file", "reference.docx"], stdout=fh, check=True)
    doc = Document(path)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Inches(1)
    sec.header_distance = sec.footer_distance = Inches(.5)
    sec.gutter = 0
    names = {s.name for s in doc.styles}
    for name, (size, bold, ital, align, first, left, before, after, line, keep) in STYLES.items():
        st = doc.styles[name] if name in names else doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        if name not in ("Normal",):
            st.base_style = doc.styles["Normal"]
        ppr = st.element.find(qn("w:pPr"))
        if ppr is not None:   # drop pandoc's own spacing and indents
            for tag in ("w:spacing", "w:ind", "w:jc"):
                for el in ppr.findall(qn(tag)):
                    ppr.remove(el)
        for el in st.element.get_or_add_rPr().findall(qn("w:szCs")):
            el.getparent().remove(el)
        st.font.size, st.font.bold, st.font.italic = Pt(size), bool(bold), bool(ital)
        pf = st.paragraph_format
        pf.alignment, pf.first_line_indent, pf.left_indent = align, Inches(first), Inches(left)
        if name in ("Abstract", "Keywords"):
            pf.right_indent = Inches(left)
        pf.space_before, pf.space_after, pf.line_spacing = Pt(before), Pt(after), line
        pf.keep_with_next, pf.widow_control = bool(keep), True
    for st in doc.styles:
        if st.type not in (WD_STYLE_TYPE.PARAGRAPH, WD_STYLE_TYPE.CHARACTER):
            continue
        fonts = st.element.get_or_add_rPr().get_or_add_rFonts()
        fonts.attrib.clear()
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            fonts.set(qn(a), FONT)
        st.font.color.rgb = RGBColor(0, 0, 0)
        if st.name.endswith(" Char"):   # linked character styles must not carry pandoc's own sizes
            for tag in ("w:sz", "w:szCs"):
                for el in st.element.rPr.findall(qn(tag)):
                    st.element.rPr.remove(el)
    doc.save(path)


def borders(parent, tag, **edges):
    """Set borders in eighths of a point; edges not named are cleared."""
    old = parent.find(qn(tag))
    if old is not None:
        parent.remove(old)
    box = OxmlElement(tag)
    names = ("top", "left", "bottom", "right") + (("insideH", "insideV") if tag == "w:tblBorders" else ())
    for e in names:
        if tag == "w:tcBorders" and e not in edges:
            continue
        el = OxmlElement(f"w:{e}")
        el.set(qn("w:val"), "single" if e in edges else "nil")
        if e in edges:
            el.set(qn("w:sz"), str(edges[e])); el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000")
        box.append(el)
    if tag == "w:tblBorders":
        after = [parent.find(qn(t)) for t in ("w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook", "w:tblCaption", "w:tblDescription")]
        after = [a for a in after if a is not None]
        after[0].addprevious(box) if after else parent.append(box)
    else:
        after = [parent.find(qn(t)) for t in ("w:shd", "w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText", "w:vAlign", "w:hideMark")]
        after = [a for a in after if a is not None]
        after[0].addprevious(box) if after else parent.append(box)


def style_table(table):
    """Three horizontal rules, no vertical lines and no shading."""
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    borders(table._tbl.tblPr, "w:tblBorders")
    last = len(table.rows) - 1
    for i, row in enumerate(table.rows):
        trpr = row._tr.get_or_add_trPr()
        if trpr.find(qn("w:cantSplit")) is None:
            trpr.insert(0, OxmlElement("w:cantSplit"))
        for cell in row.cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            rules = {"top": 10, "bottom": 6} if i == 0 else {"bottom": 10} if i == last else {}
            if rules:
                borders(cell._tc.get_or_add_tcPr(), "w:tcBorders", **rules)
            for p in cell.paragraphs:
                p.paragraph_format.keep_with_next = i < last
                for r in p.runs:
                    r.font.size = Pt(9.5)
                    r.font.bold = i == 0 or None


def number_equations(doc):
    """Put each display equation in a borderless row with its number at the right margin."""
    for p in list(doc.paragraphs):
        m = re.fullmatch(r"EQNO(\(.+\))", p.text.strip())
        if not m:
            continue
        eq = p._p.getprevious()
        assert eq.find(".//" + qn("m:oMathPara")) is not None, p.text
        t = doc.add_table(1, 3)
        t.autofit = False
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        borders(t._tbl.tblPr, "w:tblBorders")
        for cell, col, w in zip(t.rows[0].cells, t.columns, (.45, WIDTH - .9, .45)):
            cell.width = col.width = Inches(w)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            q = cell.paragraphs[0]
            q.style = doc.styles["Normal"]
            q.paragraph_format.space_before = q.paragraph_format.space_after = Pt(5)
        mid, last = t.rows[0].cells[1].paragraphs[0], t.rows[0].cells[2].paragraphs[0]
        mid._p.append(copy.deepcopy(eq.find(".//" + qn("m:oMathPara"))))
        last.add_run(m.group(1))
        last.alignment = AL.RIGHT
        eq.addprevious(t._tbl)
        eq.getparent().remove(eq)
        p._p.getparent().remove(p._p)


def page_number(doc):
    p = doc.sections[0].footer.paragraphs[0]
    p.alignment = AL.CENTER
    for kind, text in (("begin", None), (None, " PAGE "), ("end", None)):
        r = p.add_run()
        r.font.size = Pt(10)
        el = OxmlElement("w:fldChar" if kind else "w:instrText")
        if kind:
            el.set(qn("w:fldCharType"), kind)
        else:
            el.set(qn("xml:space"), "preserve"); el.text = text
        r._r.append(el)


def main():
    tmp = Path(tempfile.mkdtemp())
    make_reference(tmp / "reference.docx")
    text = re.sub(r"\\qquad\s*(\((?:\d+|[A-C]\.\d+)\))\$\$", r"$$\n\nEQNO\1", MD.read_text(encoding="utf-8"))
    pypandoc.convert_text(text, "docx", format="markdown-auto_identifiers-fancy_lists", outputfile=str(OUT),
                          extra_args=[f"--reference-doc={tmp / 'reference.docx'}", f"--resource-path={HERE}"])
    doc = Document(OUT)
    for t in doc.tables:
        style_table(t)
    number_equations(doc)
    for p in doc.paragraphs:
        prev = p._p.getprevious()
        after_math = prev is not None and (prev.find(".//" + qn("m:oMathPara")) is not None)
        if p.style.name in ("Body Text", "First Paragraph") and p.text[:1].islower() and after_math:
            p.style = doc.styles["First Paragraph"]
        elif p.style.name == "First Paragraph" and prev is not None and not prev.findall(qn("w:pPr") + "/" + qn("w:pStyle")):
            p.style = doc.styles["Body Text"]
    page_number(doc)
    doc.core_properties.author = "Golam Kuadir Khan Prince"
    doc.core_properties.title = "The Task-Technology Equilibrium Model"
    doc.save(OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
