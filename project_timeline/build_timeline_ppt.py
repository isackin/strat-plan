"""Premium executive timeline report — NMP + CONNSIGHT."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml
from copy import deepcopy
from pathlib import Path

OUT = Path(__file__).resolve().parent / "Timeline_Report_NMP_CONNSIGHT.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height

# Executive palette — ink, paper, single brass accent
INK = RGBColor(0x0B, 0x12, 0x20)
INK_2 = RGBColor(0x1C, 0x25, 0x33)
MUTED = RGBColor(0x5A, 0x64, 0x72)
SOFT = RGBColor(0x8B, 0x93, 0x9E)
RULE = RGBColor(0xD7, 0xDB, 0xE0)
PAPER = RGBColor(0xFF, 0xFF, 0xFF)
WASH = RGBColor(0xF3, 0xF4, 0xF6)
BRASS = RGBColor(0xA6, 0x84, 0x4E)
BRASS_DIM = RGBColor(0xC4, 0xAE, 0x86)
GREEN = RGBColor(0x2F, 0x6B, 0x4F)
RED = RGBColor(0x8F, 0x3D, 0x3D)


def set_font(run, size=12, bold=False, color=INK, name="Calibri", italic=False):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = name
    # also set east asian / latin via rPr for consistency
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("a:rFonts"))
    if rFonts is None:
        rFonts = parse_xml(
            f'<a:rFonts xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            f'typeface="{name}" ascii="{name}" hAnsi="{name}" eastAsia="{name}"/>'
        )
        rPr.insert(0, rFonts)
    else:
        rFonts.set("typeface", name)
        rFonts.set("ascii", name)
        rFonts.set("hAnsi", name)


def rect(slide, l, t, w, h, fill, border=None):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if border is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = border
        sh.line.width = Pt(1)
    return sh


def line_h(slide, l, t, w, color=RULE, thickness=1.0):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, Pt(thickness))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    sh.line.fill.background()
    return sh


def line_v(slide, l, t, h, color=RULE, thickness=1.0):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, Pt(thickness), h)
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    sh.line.fill.background()
    return sh


def txt(slide, l, t, w, h, text, size=12, bold=False, color=INK, align=PP_ALIGN.LEFT, name="Calibri", italic=False):
    box = slide.shapes.add_textbox(l, t, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    set_font(run, size=size, bold=bold, color=color, name=name, italic=italic)
    return box


def multi(slide, l, t, w, h, rows, spacing=4):
    """rows: list of (text, size, bold, color, name)"""
    box = slide.shapes.add_textbox(l, t, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    for i, row in enumerate(rows):
        text, size, bold, color = row[:4]
        name = row[4] if len(row) > 4 else "Calibri"
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(spacing)
        run = p.add_run()
        run.text = text
        set_font(run, size=size, bold=bold, color=color, name=name)
    return box


def blank(bg=PAPER):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    rect(slide, 0, 0, SW, SH, bg)
    return slide


def eval_band(slide, top):
    """Premium 3-column evaluation strip."""
    left = Inches(0.55)
    width = Inches(12.2)
    height = Inches(1.85)
    rect(slide, left, top, width, height, WASH)
    line_h(slide, left, top, width, BRASS, 2.0)

    cols = [
        ("Strengths", GREEN, "What moved delivery forward"),
        ("Weaknesses", RED, "Why the timeline was not met"),
        ("Actions", BRASS, "What was done to recover"),
    ]
    cw = Inches(3.85)
    gap = Inches(0.2)
    for i, (label, accent, hint) in enumerate(cols):
        x = left + Inches(0.25) + i * (cw + gap)
        txt(slide, x, top + Inches(0.15), cw, Inches(0.25), label.upper(), size=10, bold=True, color=accent, name="Calibri")
        txt(slide, x, top + Inches(0.38), cw, Inches(0.2), hint, size=9, bold=False, color=MUTED, italic=True, name="Calibri")
        multi(
            slide,
            x,
            top + Inches(0.65),
            cw,
            Inches(1.1),
            [
                ("—  ___________________________", 11, False, INK_2),
                ("—  ___________________________", 11, False, INK_2),
                ("—  ___________________________", 11, False, INK_2),
            ],
            spacing=3,
        )
        if i < 2:
            line_v(slide, x + cw + gap / 2, top + Inches(0.2), height - Inches(0.35), RULE, 1)


# =============================================================================
# SLIDE 1 — Title (dark, editorial)
# =============================================================================
s = blank(INK)
# brass accent rule
line_h(s, Inches(0.85), Inches(2.55), Inches(1.6), BRASS, 2.5)
txt(s, Inches(0.85), Inches(2.75), Inches(11.5), Inches(0.7), "Project Timeline Report", size=40, bold=False, color=PAPER, name="Georgia")
txt(s, Inches(0.85), Inches(3.55), Inches(11.5), Inches(0.4), "NMP  ·  CONNSIGHT", size=16, bold=False, color=BRASS_DIM, name="Calibri")
txt(s, Inches(0.85), Inches(4.15), Inches(11.5), Inches(0.3), "October 2025  —  November 2026", size=13, bold=False, color=SOFT, name="Calibri")
txt(s, Inches(0.85), Inches(6.7), Inches(11.5), Inches(0.25), "Strategic delivery overview", size=11, bold=False, color=SOFT, name="Calibri")

# =============================================================================
# SLIDE 2 — NMP timeline + evaluation (one page)
# =============================================================================
s = blank(PAPER)
# left ink rail
rect(s, 0, 0, Inches(0.12), SH, INK)

txt(s, Inches(0.5), Inches(0.28), Inches(8), Inches(0.4), "NMP", size=28, bold=False, color=INK, name="Georgia")
txt(s, Inches(0.5), Inches(0.72), Inches(9), Inches(0.25), "20-week Agile delivery roadmap", size=12, bold=False, color=MUTED, name="Calibri")
txt(s, Inches(9.8), Inches(0.4), Inches(2.9), Inches(0.25), "OCT 2025  —  FEB 2026", size=11, bold=True, color=BRASS, align=PP_ALIGN.RIGHT, name="Calibri")
line_h(s, Inches(0.5), Inches(1.05), Inches(12.25), INK, 1.25)

months = [
    ("OCT", "2025", [
        ("01", "Stakeholder Interviews"),
        ("02", "Data Gathering & Analysis"),
        ("03", "Architecture & Design"),
        ("04", "Dev Environment Setup"),
    ]),
    ("NOV", "2025", [
        ("05", "Trainee Registration"),
        ("06", "Payment Gateway"),
        ("07", "Class Scheduling"),
        ("08", "Attendance (QR)"),
    ]),
    ("DEC", "2025", [
        ("09", "Assessment — Theory"),
        ("10", "Assessment — Practical"),
        ("11", "Certification Module"),
        ("12", "Certificate Verification"),
    ]),
    ("JAN", "2026", [
        ("13", "Dormitory Management"),
        ("14", "Library System"),
        ("15", "Recreational Access"),
        ("16", "Feedback System"),
    ]),
    ("FEB", "2026", [
        ("17", "Admin Tools / RBAC"),
        ("18", "Reports Module"),
        ("19", "Integration & UAT"),
        ("20", "Hardening & Go-Live"),
    ]),
]

# progress spine
spine_y = Inches(1.25)
left_x = Inches(0.55)
col_w = Inches(2.35)
gap = Inches(0.15)
total_w = 5 * col_w + 4 * gap
line_h(s, left_x, spine_y + Inches(0.28), total_w, RULE, 1.5)
# brass progress fill suggesting journey
line_h(s, left_x, spine_y + Inches(0.28), total_w, BRASS, 1.5)

for i, (mon, year, weeks) in enumerate(months):
    x = left_x + i * (col_w + gap)
    # month marker
    rect(s, x + col_w / 2 - Inches(0.06), spine_y + Inches(0.22), Inches(0.12), Inches(0.12), INK)
    txt(s, x, spine_y - Inches(0.02), col_w, Inches(0.22), mon, size=14, bold=True, color=INK, align=PP_ALIGN.CENTER, name="Georgia")
    txt(s, x, spine_y + Inches(0.42), col_w, Inches(0.18), year, size=9, bold=False, color=SOFT, align=PP_ALIGN.CENTER, name="Calibri")

    # week list — typography only, no cards
    y = Inches(1.85)
    for wi, (num, title) in enumerate(weeks):
        txt(s, x + Inches(0.05), y, Inches(0.35), Inches(0.2), num, size=10, bold=True, color=BRASS, name="Calibri")
        txt(s, x + Inches(0.4), y, col_w - Inches(0.5), Inches(0.4), title, size=11, bold=False, color=INK_2, name="Calibri")
        if wi < 3:
            line_h(s, x + Inches(0.05), y + Inches(0.55), col_w - Inches(0.15), RULE, 0.75)
        y += Inches(0.7)

    if i < 4:
        line_v(s, x + col_w + gap / 2, Inches(1.85), Inches(2.7), RULE, 0.75)

txt(s, Inches(0.55), Inches(4.75), Inches(12), Inches(0.2), "Agile Scrum  ·  1-week sprints  ·  Friday reviews  ·  continuous integration", size=9, bold=False, color=SOFT, name="Calibri")
line_h(s, Inches(0.5), Inches(5.05), Inches(12.25), RULE, 1)
eval_band(s, Inches(5.2))

# =============================================================================
# SLIDE 3 — CONNSIGHT timeline + evaluation (one page, full detail)
# =============================================================================
s = blank(PAPER)
rect(s, 0, 0, Inches(0.12), SH, INK)

txt(s, Inches(0.5), Inches(0.28), Inches(8), Inches(0.4), "CONNSIGHT", size=28, bold=False, color=INK, name="Georgia")
txt(s, Inches(0.5), Inches(0.72), Inches(9), Inches(0.25), "Network visibility platform  ·  weekly delivery", size=12, bold=False, color=MUTED, name="Calibri")
txt(s, Inches(9.3), Inches(0.35), Inches(3.4), Inches(0.22), "SEP 2026  —  NOV 2026", size=11, bold=True, color=BRASS, align=PP_ALIGN.RIGHT, name="Calibri")
txt(s, Inches(9.3), Inches(0.58), Inches(3.4), Inches(0.2), "CURRENT  ·  NOV W4", size=10, bold=False, color=MUTED, align=PP_ALIGN.RIGHT, name="Calibri")
line_h(s, Inches(0.5), Inches(1.0), Inches(12.25), INK, 1.25)

phases = [
    {
        "label": "SEPTEMBER",
        "sub": "Foundation",
        "weeks": [
            ("W3–W4", "Kickoff & Research", "Meetings · networking docs / YouTube review"),
        ],
    },
    {
        "label": "OCTOBER",
        "sub": "Build",
        "weeks": [
            ("W1", "Planning", "Scope, approach & delivery plan"),
            ("W2", "Core Platform", "RBAC · FortiGate API · create sites · FortiGate/Omada TLS"),
            ("W3", "Threat Intel", "Threats · investigate · resources · device history"),
            ("W4", "Network View", "Topology · bandwidth · sessions"),
        ],
    },
    {
        "label": "NOVEMBER",
        "sub": "Ship",
        "weeks": [
            ("W1", "VPS & Security", "Hosted on VPS · test security features"),
            ("W2", "Controls & Polish", "Device UUID · storage limits (IPFIX/NetFlow) · FortiGate polish"),
            ("W3", "Product & Legal", "Landing · branding · subscription · ToR · privacy · Sangfor docs"),
            ("W4", "Sangfor", "Sangfor implementation  ·  current"),
        ],
    },
]

# three phase columns of unequal visual weight but equal width
col_w = Inches(3.95)
gap = Inches(0.2)
start = Inches(0.5)
body_top = Inches(1.2)
body_h = Inches(3.65)

for i, phase in enumerate(phases):
    x = start + i * (col_w + gap)
    # header block
    rect(s, x, body_top, col_w, Inches(0.55), INK)
    txt(s, x + Inches(0.18), body_top + Inches(0.08), col_w - Inches(0.3), Inches(0.24), phase["label"], size=12, bold=True, color=PAPER, name="Calibri")
    txt(s, x + Inches(0.18), body_top + Inches(0.3), col_w - Inches(0.3), Inches(0.2), phase["sub"], size=10, bold=False, color=BRASS_DIM, name="Calibri")

    y = body_top + Inches(0.7)
    for wi, (wk, title, detail) in enumerate(phase["weeks"]):
        # highlight current week
        is_current = title == "Sangfor"
        if is_current:
            rect(s, x, y - Inches(0.05), col_w, Inches(0.72), WASH)
            line_v(s, x, y - Inches(0.05), Inches(0.72), BRASS, 2.5)

        txt(s, x + Inches(0.18), y, Inches(0.7), Inches(0.18), wk, size=9, bold=True, color=BRASS, name="Calibri")
        txt(s, x + Inches(0.9), y, col_w - Inches(1.1), Inches(0.2), title, size=12, bold=True, color=INK, name="Calibri")
        txt(s, x + Inches(0.18), y + Inches(0.22), col_w - Inches(0.35), Inches(0.4), detail, size=10, bold=False, color=MUTED, name="Calibri")

        y += Inches(0.72)
        if wi < len(phase["weeks"]) - 1 and not is_current:
            line_h(s, x + Inches(0.18), y - Inches(0.08), col_w - Inches(0.36), RULE, 0.75)

line_h(s, Inches(0.5), Inches(5.05), Inches(12.25), RULE, 1)
eval_band(s, Inches(5.2))

prs.save(OUT)
print(f"Saved: {OUT}")
print(f"Slides: {len(prs.slides)}")
