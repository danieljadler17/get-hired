#!/usr/bin/env python3
"""Render a tailored resume YAML (jobs/<job_id>.resume.yaml) into an ATS-safe .docx and .pdf.

One column, no tables/text boxes/headers/footers, standard headings, right tab for
dates, real bullet list. Look (font, sizes, margins, spacing) comes from
preferences.yaml > template.resume, with the defaults below.
Output: <data>/applications/<job_id>/<output_name>.docx + .pdf (needs LibreOffice + pdfinfo).
Usage: python3 build_resume.py jobs/<job_id>.resume.yaml
"""
import os, subprocess, sys, yaml
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import data_root, resolve, look, pdf_pages, soffice

DEFAULTS = dict(font="Calibri", body_pt=10.5, margin_in=0.6, name_pt=16, headline_pt=11,
                contact_pt=9.5, heading_pt=11, bullet_line_spacing=1.15,
                bullet_space_after_pt=3, role_gap_pt=8)
L = dict(DEFAULTS)


def clean(s):
    return " ".join(str(s).split())


def para(doc, space_after=0, space_before=0, align=None):
    p = doc.add_paragraph()
    f = p.paragraph_format
    f.space_after, f.space_before, f.line_spacing = Pt(space_after), Pt(space_before), 1.0
    if align:
        p.alignment = align
    return p


def run(p, text, bold=False, size=None, italic=False):
    r = p.add_run(text)
    r.bold, r.italic = bold, italic
    r.font.size, r.font.name = Pt(size or L["body_pt"]), L["font"]
    r.font.color.rgb = RGBColor(0, 0, 0)
    return r


def heading(doc, text):
    p = para(doc, space_before=8, space_after=3)
    run(p, text.upper(), bold=True, size=L["heading_pt"])
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    for k, v in {"w:val": "single", "w:sz": "6", "w:space": "1", "w:color": "000000"}.items():
        b.set(qn(k), v)
    bdr.append(b)
    pPr.append(bdr)


def line_with_date(doc, left, date, bold=True, space_before=3):
    p = para(doc, space_before=space_before)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(8.5 - 2 * L["margin_in"]), WD_TAB_ALIGNMENT.RIGHT)
    run(p, left, bold=bold)
    run(p, "\t" + date, bold=bold)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    f = p.paragraph_format
    f.space_after, f.space_before = Pt(L["bullet_space_after_pt"]), Pt(0)
    f.line_spacing = L["bullet_line_spacing"]
    f.left_indent, f.first_line_indent = Inches(0.2), Inches(-0.15)
    run(p, clean(text))


def plain_bullets(doc):
    """Make 'List Bullet' use a standard U+2022 bullet in the body font (not Symbol U+F0B7),
    so ATS text extraction shows a normal bullet."""
    numbering = doc.part.numbering_part.element
    style = doc.styles["List Bullet"]
    numPr = style.element.pPr.find(qn("w:numPr")) if style.element.pPr is not None else None
    if numPr is None:
        return
    num_id = numPr.find(qn("w:numId")).get(qn("w:val"))
    for num in numbering.findall(qn("w:num")):
        if num.get(qn("w:numId")) != num_id:
            continue
        abs_id = num.find(qn("w:abstractNumId")).get(qn("w:val"))
        for an in numbering.findall(qn("w:abstractNum")):
            if an.get(qn("w:abstractNumId")) != abs_id:
                continue
            for lvl in an.findall(qn("w:lvl")):
                if lvl.get(qn("w:ilvl")) != "0":
                    continue
                lvl.find(qn("w:lvlText")).set(qn("w:val"), "\u2022")
                rPr = lvl.find(qn("w:rPr"))
                if rPr is None:
                    rPr = OxmlElement("w:rPr")
                    lvl.append(rPr)
                fonts = rPr.find(qn("w:rFonts"))
                if fonts is None:
                    fonts = OxmlElement("w:rFonts")
                    rPr.append(fonts)
                for k in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
                    fonts.set(qn(k), L["font"])
                for k in ("w:hint",):
                    if fonts.get(qn(k)) is not None:
                        del fonts.attrib[qn(k)]


def build(path):
    root = data_root(path)
    L.update(look(root, "resume", DEFAULTS))
    d = yaml.safe_load(open(path))
    doc = Document()
    for s in doc.sections:
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(L["margin_in"])
    st = doc.styles["Normal"]
    st.font.name, st.font.size = L["font"], Pt(L["body_pt"])
    plain_bullets(doc)

    h = d["header"]
    run(para(doc, align=WD_ALIGN_PARAGRAPH.CENTER), h["name"], bold=True, size=L["name_pt"])
    run(para(doc, align=WD_ALIGN_PARAGRAPH.CENTER), h["headline"], size=L["headline_pt"])
    run(para(doc, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2), h["contact"], size=L["contact_pt"])

    sm = d.get("summary") or {}
    if sm.get("include", True) and sm.get("text"):
        heading(doc, "Summary")
        run(para(doc), clean(sm["text"]))

    heading(doc, "Experience")
    for i, job in enumerate(d["experience"]):
        line_with_date(doc, job["title"], job["dates"], space_before=0 if i == 0 else L["role_gap_pt"])
        run(para(doc), job["org"], italic=True)
        for b in job["bullets"]:
            bullet(doc, b["text"])

    heading(doc, "Education")
    for i, e in enumerate(d["education"]):
        line_with_date(doc, e["degree"], e["dates"], space_before=0 if i == 0 else 3)
        if e.get("detail"):
            run(para(doc), clean(e["detail"]))

    if d.get("skills"):
        heading(doc, "Skills")
        for s in d["skills"]:
            p = para(doc, space_after=1)
            run(p, s["label"] + ": ", bold=True)
            run(p, clean(s["text"]))

    job_id = os.path.basename(path).replace(".resume.yaml", "")
    out_dir = os.path.join(root, "applications", job_id)
    os.makedirs(out_dir, exist_ok=True)
    docx_path = os.path.join(out_dir, d["output_name"] + ".docx")
    doc.core_properties.author = h["name"]
    doc.core_properties.title = d["output_name"]
    doc.save(docx_path)
    subprocess.run([soffice(), "--headless", "--convert-to", "pdf", "--outdir", out_dir, docx_path],
                   check=True, capture_output=True)
    pdf = docx_path[:-5] + ".pdf"
    print(docx_path, pdf, "pages:", pdf_pages(pdf))


if __name__ == "__main__":
    p = sys.argv[1]
    build(resolve(p, data_root()) if not os.path.exists(p) else os.path.abspath(p))
