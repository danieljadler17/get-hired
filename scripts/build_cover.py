#!/usr/bin/env python3
"""Render jobs/<job_id>.cover.yaml into a one-page .docx + .pdf matching the resume style.
Look comes from preferences.yaml > template.cover, with the defaults below.
Usage: python3 build_cover.py jobs/<job_id>.cover.yaml
"""
import os, subprocess, sys, yaml
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import data_root, resolve, look, pdf_pages, soffice

DEFAULTS = dict(font="Calibri", body_pt=11, margin_in=0.75, line_spacing=1.05, name_pt=16, contact_pt=9.5)
L = dict(DEFAULTS)


def clean(s):
    return " ".join(str(s).split())


def para(doc, text="", bold=False, size=None, after=0, align=None):
    p = doc.add_paragraph()
    f = p.paragraph_format
    f.space_after, f.space_before, f.line_spacing = Pt(after), Pt(0), L["line_spacing"]
    if align is not None:
        p.alignment = align
    if text:
        r = p.add_run(text)
        r.bold, r.font.size, r.font.name = bold, Pt(size or L["body_pt"]), L["font"]
        r.font.color.rgb = RGBColor(0, 0, 0)
    return p


def build(path):
    root = data_root(path)
    L.update(look(root, "cover", DEFAULTS))
    d = yaml.safe_load(open(path))
    doc = Document()
    for s in doc.sections:
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(L["margin_in"])
    st = doc.styles["Normal"]
    st.font.name, st.font.size = L["font"], Pt(L["body_pt"])

    para(doc, d["header"]["name"], bold=True, size=L["name_pt"], align=WD_ALIGN_PARAGRAPH.CENTER)
    para(doc, d["header"]["contact"], size=L["contact_pt"], after=18, align=WD_ALIGN_PARAGRAPH.CENTER)
    para(doc, d["date"], after=10)
    for i, line in enumerate(d["recipient"]):
        para(doc, line, after=10 if i == len(d["recipient"]) - 1 else 0)
    para(doc, d["subject"], bold=True, after=10)
    para(doc, d["salutation"], after=8)
    for p in d["paragraphs"]:
        para(doc, clean(p["text"]), after=8)
    para(doc, d["signoff"], after=18)
    para(doc, d["signature"])

    job_id = os.path.basename(path).replace(".cover.yaml", "")
    out = os.path.join(root, "applications", job_id)
    os.makedirs(out, exist_ok=True)
    docx_path = os.path.join(out, d["output_name"] + ".docx")
    doc.core_properties.author, doc.core_properties.title = d["signature"], d["output_name"]
    doc.save(docx_path)
    subprocess.run([soffice(), "--headless", "--convert-to", "pdf", "--outdir", out, docx_path],
                   check=True, capture_output=True)
    pdf = docx_path[:-5] + ".pdf"
    words = sum(len(clean(p["text"]).split()) for p in d["paragraphs"])
    print(pdf, "pages:", pdf_pages(pdf), "words:", words)


if __name__ == "__main__":
    p = sys.argv[1]
    build(resolve(p, data_root()) if not os.path.exists(p) else os.path.abspath(p))
