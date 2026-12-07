# ==============================================================================
#  EcoRoute AI — Major Project Report Builder
#  Generates a 40+ page A4 PDF using ReportLab
#  Font: Times New Roman | Sizes: 12, 14, 16, 18 pt only
#  Zero IoT content | Pattern matches reference PDF exactly
# ==============================================================================

import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm, mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer,
    Table, TableStyle, Image, PageBreak, HRFlowable, KeepTogether,
)
from reportlab.pdfgen import canvas as pdfcanvas

# ── Paths ──────────────────────────────────────────────────────────────────────
ASSETS  = 'e:/ecoroute-vadodara/report_assets'
SS      = ASSETS + '/screenshots'
DG      = ASSETS + '/diagrams'
LOGO    = ASSETS + '/parul_university_logo.png'
OUT_PDF = 'e:/ecoroute-vadodara/EcoRoute_Vadodara_Major_Project_Report.pdf'

# ── Colour Palette ─────────────────────────────────────────────────────────────
CRIMSON   = colors.HexColor('#990000')
DARK_GREY = colors.HexColor('#1F2937')
MED_GREY  = colors.HexColor('#555555')
LIGHT_GRY = colors.HexColor('#F3F4F6')
SLATE_BLU = colors.HexColor('#1E3A8A')
TBL_HDR   = colors.HexColor('#EBF2FA')
TBL_BDR   = colors.HexColor('#CBD5E1')
GOLD_BG   = colors.HexColor('#F5C518')
RED_BG    = colors.HexColor('#CC0000')
WHITE     = colors.white
BLACK     = colors.black

# ── Page Geometry ──────────────────────────────────────────────────────────────
PAGE_W, PAGE_H = A4
ML = MR = 2.2 * cm
MT = 2.8 * cm
MB = 2.2 * cm
HEADER_H = 1.1 * cm
FOOTER_H = 0.8 * cm
CONTENT_W = PAGE_W - ML - MR
CONTENT_H = PAGE_H - MT - MB - HEADER_H - FOOTER_H

# ── Paragraph Styles (Times New Roman only) ────────────────────────────────────
def TNR(name, size, bold=False, italic=False, align=TA_LEFT,
        color=BLACK, space_before=4, space_after=4, leading=None):
    font = 'Times-Roman'
    if bold and italic:
        font = 'Times-BoldItalic'
    elif bold:
        font = 'Times-Bold'
    elif italic:
        font = 'Times-Italic'
    return ParagraphStyle(
        name=name, fontName=font, fontSize=size,
        textColor=color, alignment=align,
        leading=leading if leading else size * 1.45,
        spaceBefore=space_before, spaceAfter=space_after,
    )

S = {
    'body':         TNR('body',         12, align=TA_JUSTIFY, space_before=2, space_after=4, leading=19),
    'body_center':  TNR('body_center',  12, align=TA_CENTER,  space_before=2, space_after=4),
    'body_bold':    TNR('body_bold',    12, bold=True,        space_before=2, space_after=4, leading=19),
    'body_italic':  TNR('body_italic',  12, italic=True,      space_before=2, space_after=4, leading=19),
    'caption':      TNR('caption',      11, italic=True, align=TA_CENTER, space_before=2, space_after=10),
    'sec_head':     TNR('sec_head',     14, bold=True, color=SLATE_BLU, space_before=14, space_after=6),
    'subsec_head':  TNR('subsec_head',  12, bold=True, space_before=10, space_after=4),
    'chap_head':    TNR('chap_head',    16, bold=True, color=CRIMSON, align=TA_CENTER, space_before=10, space_after=6),
    'chap_sub':     TNR('chap_sub',     14, bold=True, align=TA_CENTER, color=DARK_GREY, space_before=2, space_after=18),
    'cover_title':  TNR('cover_title',  18, bold=True, color=CRIMSON, align=TA_CENTER, space_before=10, space_after=8),
    'cover_sub':    TNR('cover_sub',    14, bold=True, align=TA_CENTER, color=DARK_GREY, space_before=4, space_after=8),
    'cover_16':     TNR('cover_16',     16, bold=True, align=TA_CENTER, color=DARK_GREY, space_before=4, space_after=6),
    'cover_tag':    TNR('cover_tag',    16, bold=True, align=TA_CENTER, space_before=4, space_after=6),
    'cover_body':   TNR('cover_body',   12, align=TA_CENTER, space_before=3, space_after=3),
    'cover_bold12': TNR('cover_bold12', 12, bold=True, align=TA_CENTER, space_before=2, space_after=2),
    'cover_dept':   TNR('cover_dept',   14, bold=True, align=TA_CENTER, color=CRIMSON, space_before=4, space_after=2),
    'cover_inst':   TNR('cover_inst',   12, bold=True, align=TA_CENTER, space_before=2, space_after=2),
    'prelim_title': TNR('prelim_title', 16, bold=True, align=TA_CENTER, space_before=0, space_after=14),
    'code':         ParagraphStyle('code', fontName='Courier', fontSize=10,
                                   backColor=LIGHT_GRY, leftIndent=12, rightIndent=12,
                                   spaceBefore=4, spaceAfter=4, leading=15, borderPad=4),
    'bullet':       TNR('bullet', 12, align=TA_JUSTIFY, space_before=2, space_after=2, leading=19),
    'toc_entry':    TNR('toc_entry', 12, space_before=3, space_after=3),
}

# ── Header / Footer via custom Canvas ─────────────────────────────────────────
class ReportCanvas(pdfcanvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for i, state in enumerate(self._saved_page_states):
            self.__dict__.update(state)
            self._draw_page(i + 1)
            super().showPage()
        super().save()

    def _draw_page(self, page_num):
        self.saveState()
        # ── Running header (all pages except cover) ──
        if page_num > 1:
            hy = PAGE_H - MT + 2*mm
            self.setFont('Times-Roman', 10)
            self.setFillColor(DARK_GREY)
            self.drawString(ML, hy + 4*mm, 'EcoRoute AI \u2014 Major Project Report')

            badge_top = hy + 8*mm
            badge_h   = 6*mm
            pu_w      = 3.2*cm
            naac_w    = 2.2*cm
            gap       = 1*mm
            pu_x      = PAGE_W - MR - pu_w - naac_w - gap
            naac_x    = PAGE_W - MR - naac_w

            self.setFillColor(RED_BG)
            self.roundRect(pu_x, badge_top - badge_h, pu_w, badge_h, 2, fill=1, stroke=0)
            self.setFillColor(WHITE)
            self.setFont('Times-Bold', 8)
            self.drawCentredString(pu_x + pu_w/2, badge_top - badge_h + 1.5*mm, 'PARUL UNIVERSITY')

            self.setFillColor(GOLD_BG)
            self.roundRect(naac_x, badge_top - badge_h, naac_w, badge_h, 2, fill=1, stroke=0)
            self.setFillColor(BLACK)
            self.setFont('Times-Bold', 8)
            self.drawCentredString(naac_x + naac_w/2, badge_top - badge_h + 1.5*mm, 'NAAC A++')

            rule_y = hy + 0.5*mm
            self.setStrokeColor(CRIMSON)
            self.setLineWidth(1.8)
            self.line(ML, rule_y, PAGE_W - MR, rule_y)

        # ── Running footer ──
        fy = MB - 3*mm
        self.setFont('Times-Roman', 10)
        self.setFillColor(MED_GREY)
        footer_text = f'DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING, PIT VADODARA     {page_num}'
        self.drawCentredString(PAGE_W / 2, fy, footer_text)
        self.restoreState()

# ── Helper Flowables ───────────────────────────────────────────────────────────
def sp(h=6):
    return Spacer(1, h)

def rule(color=CRIMSON, thickness=1):
    return HRFlowable(width='100%', thickness=thickness, color=color,
                      spaceAfter=6, spaceBefore=4)

def chapter_heading(num_roman, title):
    return [
        sp(6),
        Paragraph(f'CHAPTER {num_roman}', S['chap_head']),
        Paragraph(title.upper(), S['chap_sub']),
        rule(CRIMSON, 1.5),
        sp(4),
    ]

def section_heading(num, title):
    return Paragraph(f'{num}  {title}', S['sec_head'])

def subsection_heading(num, title):
    return Paragraph(f'{num}  {title}', S['subsec_head'])

def body(text):
    return Paragraph(text, S['body'])

def body_center(text):
    return Paragraph(text, S['body_center'])

def bullets(items):
    result = []
    for item in items:
        result.append(Paragraph(f'\u2022\u00a0\u00a0{item}', S['bullet']))
    return result

def img(path, width=None, height=None, caption=None):
    """Return a list of flowables for an image (PNG/JPG/SVG), with optional caption."""
    result = []
    if not os.path.exists(path):
        print(f'  [WARN] Image not found: {path}')
        result.append(Paragraph(f'[Image not found: {os.path.basename(path)}]',
                                 S['caption']))
        return result

    ext = os.path.splitext(path)[1].lower()
    w_pts = (width * cm) if width else 14 * cm
    h_pts = (height * cm) if height else None

    if ext == '.svg':
        # Convert SVG -> ReportLab Drawing via svglib
        try:
            from svglib.svglib import svg2rlg
            from reportlab.graphics import renderPDF
            drawing = svg2rlg(path)
            if drawing:
                # Scale to desired width
                scale = w_pts / drawing.width
                drawing.width  = w_pts
                drawing.height = drawing.height * scale
                drawing.transform = (scale, 0, 0, scale, 0, 0)
                drawing.hAlign = 'CENTER'
                result.append(drawing)
            else:
                result.append(Paragraph(f'[SVG load failed: {os.path.basename(path)}]',
                                         S['caption']))
        except Exception as e:
            print(f'  [WARN] SVG render error for {path}: {e}')
            result.append(Paragraph(f'[SVG render error: {os.path.basename(path)}]',
                                     S['caption']))
    else:
        # Raster image (PNG / JPEG) — cap to fit on a single page
        MAX_W = 14.0 * cm
        MAX_H = 10.5 * cm  # safe max height so image + caption fits on one page
        try:
            from PIL import Image as PILImage
            pil = PILImage.open(path)
            nat_w, nat_h = pil.size
            pil.close()
        except Exception:
            nat_w, nat_h = 1, 1

        if width and height:
            final_w, final_h = min(w_pts, MAX_W), min(h_pts, MAX_H)
        elif width:
            final_w = min(w_pts, MAX_W)
            final_h = min(nat_h * (final_w / nat_w), MAX_H)
            # If height still exceeds max, scale down further
            if nat_h * (final_w / nat_w) > MAX_H:
                final_h = MAX_H
                final_w = nat_w * (MAX_H / nat_h)
        elif height:
            final_h = min(h_pts, MAX_H)
            final_w = min(nat_w * (final_h / nat_h), MAX_W)
        else:
            # default: fit width, clamp height
            final_w = MAX_W
            final_h = nat_h * (MAX_W / nat_w)
            if final_h > MAX_H:
                final_h = MAX_H
                final_w = nat_w * (MAX_H / nat_h)

        im = Image(path, width=final_w, height=final_h)
        im.hAlign = 'CENTER'
        result.append(im)

    if caption:
        result.append(Paragraph(caption, S['caption']))
    return result

def make_table(data, col_widths=None, header=True):
    style = [
        ('FONTNAME',     (0,0), (-1,-1), 'Times-Roman'),
        ('FONTSIZE',     (0,0), (-1,-1), 12),
        ('GRID',         (0,0), (-1,-1), 0.5, TBL_BDR),
        ('TOPPADDING',   (0,0), (-1,-1), 5),
        ('BOTTOMPADDING',(0,0), (-1,-1), 5),
        ('LEFTPADDING',  (0,0), (-1,-1), 7),
        ('RIGHTPADDING', (0,0), (-1,-1), 7),
        ('VALIGN',       (0,0), (-1,-1), 'MIDDLE'),
    ]
    if header:
        style += [
            ('BACKGROUND', (0,0), (-1,0), TBL_HDR),
            ('FONTNAME',   (0,0), (-1,0), 'Times-Bold'),
        ]
    wrapped = []
    for ri, row in enumerate(data):
        new_row = []
        for ci, cell in enumerate(row):
            fn = 'Times-Bold' if header and ri == 0 else 'Times-Roman'
            new_row.append(Paragraph(str(cell), ParagraphStyle(
                f'tc_{ri}_{ci}', fontName=fn, fontSize=12,
                leading=16, spaceBefore=0, spaceAfter=0
            )))
        wrapped.append(new_row)
    t = Table(wrapped, colWidths=col_widths, repeatRows=1 if header else 0)
    t.setStyle(TableStyle(style))
    return t


# ==============================================================================
#  DOCUMENT ASSEMBLY
# ==============================================================================
def build_report():
    print('Building EcoRoute AI Major Project Report (40+ pages)...')

    frame = Frame(
        ML, MB + FOOTER_H,
        CONTENT_W, CONTENT_H + HEADER_H - 2*mm,
        leftPadding=0, rightPadding=0,
        topPadding=HEADER_H + 6, bottomPadding=0,
        id='main_frame'
    )
    doc = BaseDocTemplate(
        OUT_PDF, pagesize=A4,
        leftMargin=ML, rightMargin=MR,
        topMargin=MT, bottomMargin=MB,
        title='EcoRoute AI — Major Project Report',
        author='Abhijeet Kumar, Ayush Kumar, Om Kumar, Aman Ji',
    )
    template = PageTemplate(id='main', frames=[frame], onPage=lambda c, d: None)
    doc.addPageTemplates([template])

    story = []

    # ═══════════════════════════════════════════════════════════════════════════
    #  PAGE 1 — COVER / TITLE PAGE
    # ═══════════════════════════════════════════════════════════════════════════
    story += [
        sp(10),
        body_center('A Major Project Report on'),
        sp(6),
        Paragraph('EcoRoute AI', S['cover_title']),
        Paragraph('AI-Integrated Smart Waste Collection &amp; Route Optimization System',
                  S['cover_sub']),
        sp(6),
        Paragraph('MAJOR PROJECT REPORT', S['cover_tag']),
        sp(10),
        body_center('Submitted in partial fulfillment of the requirement for the Degree of'),
        Paragraph('<b>Bachelor of Technology in Computer Science &amp; Engineering</b>',
                  S['cover_body']),
        sp(16),
    ]
    if os.path.exists(LOGO):
        logo_img = Image(LOGO, width=4*cm, height=4*cm)
        logo_img.hAlign = 'CENTER'
        story.append(logo_img)
    story += [
        sp(10),
        Paragraph('[PARUL UNIVERSITY, VADODARA, GUJARAT (INDIA)]', S['cover_16']),
        sp(18),
    ]

    sub_data = [
        [Paragraph('<b>Submitted By:</b>', ParagraphStyle('cb', fontName='Times-Bold', fontSize=14, leading=20)),
         Paragraph('<b>Under the Guidance of:</b>', ParagraphStyle('cg', fontName='Times-Bold', fontSize=14, leading=20))],
        [Paragraph('Abhijeet Kumar<br/>Ayush Kumar<br/>Om Kumar<br/>Aman Ji',
                   ParagraphStyle('cn', fontName='Times-Roman', fontSize=12, leading=20)),
         Paragraph('Ms. Rucha Prakash Joshi<br/><i>Assistant Professor</i><br/>Dept. of CSE, PIT',
                   ParagraphStyle('gn', fontName='Times-Roman', fontSize=12, leading=20))],
    ]
    sub_tbl = Table(sub_data, colWidths=[CONTENT_W/2, CONTENT_W/2])
    sub_tbl.setStyle(TableStyle([
        ('VALIGN',       (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING',  (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('TOPPADDING',   (0,0), (-1,-1), 6),
        ('BOTTOMPADDING',(0,0), (-1,-1), 6),
    ]))
    story += [sub_tbl, sp(22)]
    story += [
        rule(CRIMSON, 1),
        Paragraph('DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING', S['cover_dept']),
        Paragraph('PARUL INSTITUTE OF TECHNOLOGY, VADODARA', S['cover_inst']),
        Paragraph('GUJARAT &nbsp;&nbsp;|&nbsp;&nbsp; SESSION: AY 2025\u20132026', S['cover_inst']),
        rule(CRIMSON, 1),
        PageBreak(),
    ]

    # ═══════════════════════════════════════════════════════════════════════════
    #  PAGE 2 — CERTIFICATE
    # ═══════════════════════════════════════════════════════════════════════════
    story += [
        Paragraph('CERTIFICATE', S['prelim_title']),
        rule(CRIMSON, 1.5),
        sp(10),
        body('This is to certify that the Major Project entitled <b>"EcoRoute AI \u2014 AI-Integrated '
             'Smart Waste Collection &amp; Route Optimization System"</b> has been successfully '
             'completed by the following students of the <b>Department of Computer Science &amp; '
             'Engineering, Parul Institute of Technology, Parul University, Vadodara</b>, in partial '
             'fulfillment of the requirements for the award of the degree of <b>Bachelor of Technology '
             'in Computer Science &amp; Engineering</b> during the Academic Year <b>2025\u20132026</b>.'),
        sp(8),
        body('The project has been carried out under our supervision and has not been submitted '
             'elsewhere for the award of any other degree or diploma. The students have demonstrated '
             'exemplary commitment, technical depth, and innovative thinking throughout the duration '
             'of the project.'),
        sp(8),
        body('The project demonstrates a comprehensive understanding of modern web technologies, '
             'cloud-based backend systems, browser-based artificial intelligence, and real-road '
             'geospatial routing \u2014 successfully applied to the civic problem of municipal solid '
             'waste management in Vadodara, Gujarat.'),
        sp(6),
    ]
    stu_data = [
        ['Sr. No.', 'Student Name', 'Enrollment No.'],
        ['1', 'Abhijeet Kumar', '22BECE_____'],
        ['2', 'Ayush Kumar',    '22BECE_____'],
        ['3', 'Om Kumar',       '22BECE_____'],
        ['4', 'Aman Ji',        '22BECE_____'],
    ]
    story.append(make_table(stu_data, col_widths=[2*cm, 8*cm, 5.6*cm]))
    story.append(sp(24))
    sig_data = [
        ['Guide', 'Project Coordinator', 'HOD \u2013 CSE/IT/ICT', 'External Examiner'],
        ['Ms. Rucha Prakash Joshi', 'Ms. Rucha Prakash Joshi', 'HOD \u2013 CSE/IT/ICT', '__________________'],
        ['Signature: __________', 'Signature: __________', 'Signature: __________', 'Signature: __________'],
        ['Date: __________', 'Date: __________', 'Date: __________', 'Date: __________'],
    ]
    sig_tbl = Table(sig_data, colWidths=[CONTENT_W/4]*4)
    sig_tbl.setStyle(TableStyle([
        ('FONTNAME',     (0,0), (-1,0), 'Times-Bold'),
        ('FONTSIZE',     (0,0), (-1,-1), 11),
        ('ALIGN',        (0,0), (-1,-1), 'CENTER'),
        ('VALIGN',       (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING',   (0,0), (-1,-1), 6),
        ('BOTTOMPADDING',(0,0), (-1,-1), 6),
        ('BACKGROUND',   (0,0), (-1,0), TBL_HDR),
        ('GRID',         (0,0), (-1,-1), 0.4, TBL_BDR),
    ]))
    story += [sig_tbl, PageBreak()]

    # ═══════════════════════════════════════════════════════════════════════════
    #  PAGE 3 — DECLARATION
    # ═══════════════════════════════════════════════════════════════════════════
    story += [
        Paragraph('DECLARATION', S['prelim_title']),
        rule(CRIMSON, 1.5),
        sp(10),
        body('We, the undersigned students of <b>Department of Computer Science &amp; Engineering, '
             'Parul Institute of Technology, Parul University, Vadodara</b>, hereby declare that '
             'the Major Project Report titled <b>"EcoRoute AI \u2014 AI-Integrated Smart Waste Collection '
             '&amp; Route Optimization System"</b> submitted in partial fulfillment of the requirements '
             'for the degree of <b>Bachelor of Technology in Computer Science &amp; Engineering</b> '
             '(Academic Year 2025\u20132026) is a record of original work carried out by us.'),
        sp(8),
        body('We further declare that:'),
        sp(4),
    ]
    decl_items = [
        ('1.', 'This project work has been carried out by us under the supervision of '
               '<b>Ms. Rucha Prakash Joshi</b>, Assistant Professor, Department of CSE, PIT.'),
        ('2.', 'This project work has not been submitted previously for the award of any '
               'other degree, diploma, or certificate by this university or any other institution.'),
        ('3.', 'All information, data, results, conclusions, and other matter presented '
               'in this report is authentic to the best of our knowledge.'),
        ('4.', 'All sources of information and the literature cited have been duly acknowledged '
               'in the reference section of this report.'),
        ('5.', 'We understand that any violation of the above declaration shall be treated as '
               'academic misconduct in accordance with Parul University regulations.'),
    ]
    decl_tbl = Table(
        [[Paragraph(n, ParagraphStyle(f'dn{i}', fontName='Times-Bold', fontSize=12, leading=18)),
          Paragraph(t, ParagraphStyle(f'dt{i}', fontName='Times-Roman', fontSize=12, leading=18, alignment=TA_JUSTIFY))]
         for i, (n, t) in enumerate(decl_items)],
        colWidths=[0.8*cm, CONTENT_W - 0.8*cm]
    )
    decl_tbl.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story += [decl_tbl, sp(28)]
    decl_sig_data = [
        ['Name', 'Signature', 'Date'],
        ['Abhijeet Kumar', '___________________', '__________'],
        ['Ayush Kumar',    '___________________', '__________'],
        ['Om Kumar',       '___________________', '__________'],
        ['Aman Ji',        '___________________', '__________'],
    ]
    story += [make_table(decl_sig_data, col_widths=[6*cm, 6*cm, 3.6*cm]), PageBreak()]

    # ═══════════════════════════════════════════════════════════════════════════
    #  PAGE 4 — ACKNOWLEDGEMENT
    # ═══════════════════════════════════════════════════════════════════════════
    story += [
        Paragraph('ACKNOWLEDGEMENT', S['prelim_title']),
        rule(CRIMSON, 1.5),
        sp(10),
        body('We take great pleasure in expressing our profound gratitude and sincere appreciation '
             'to all those who have guided, supported, and encouraged us throughout the course of '
             'this Major Project.'),
        sp(6),
        body('We are deeply indebted to our project guide, <b>Ms. Rucha Prakash Joshi</b>, '
             'Assistant Professor, Department of Computer Science &amp; Engineering, Parul Institute '
             'of Technology, for her invaluable guidance, constant encouragement, and constructive '
             'feedback at every stage of this project. Her insightful advice has been the cornerstone '
             'of our work.'),
        sp(6),
        body('We are sincerely grateful to the <b>Head of Department, Department of Computer Science '
             '&amp; Engineering, PIT</b>, for providing all necessary infrastructure, laboratory '
             'facilities, and a conducive academic environment that enabled us to undertake this '
             'challenging and rewarding project.'),
        sp(6),
        body('We extend our heartfelt thanks to the <b>Principal, Parul Institute of Technology</b> '
             'and the <b>Management of Parul University, Vadodara</b> for their unwavering support '
             'in fostering innovation, research, and hands-on learning among students.'),
        sp(6),
        body('We acknowledge the open-source communities behind <b>Firebase (Google)</b>, '
             '<b>TensorFlow.js</b>, <b>Leaflet.js</b>, <b>OSRM (Project-OSRM)</b>, and '
             '<b>OpenStreetMap contributors</b> \u2014 without whose freely available tools and '
             'documentation this project would not have been possible.'),
        sp(6),
        body('We are also grateful to the concept stakeholders at <b>Vadodara Municipal Corporation '
             '(VMC)</b> whose domain requirements shaped our problem statement and motivated the '
             'design of a practical, deployable solution for civic smart waste management.'),
        sp(6),
        body('Finally, we owe our deepest thanks to our families and friends for their patience, '
             'moral support, and encouragement throughout the project duration.'),
        sp(24),
    ]
    ack_sig = [['Abhijeet Kumar', 'Ayush Kumar'], ['Om Kumar', 'Aman Ji']]
    ack_tbl = Table(
        [[Paragraph(n, ParagraphStyle(f'an{r}{c}', fontName='Times-Roman', fontSize=12,
                                      leading=18, alignment=TA_CENTER))
          for c, n in enumerate(row)] for r, row in enumerate(ack_sig)],
        colWidths=[CONTENT_W/2, CONTENT_W/2]
    )
    ack_tbl.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story += [ack_tbl, PageBreak()]

    # ═══════════════════════════════════════════════════════════════════════════
    #  PAGE 5 — ABSTRACT
    # ═══════════════════════════════════════════════════════════════════════════
    story += [
        Paragraph('ABSTRACT', S['prelim_title']),
        rule(CRIMSON, 1.5),
        sp(10),
        body('<b>EcoRoute AI</b> is a fully web-based, AI-integrated municipal solid waste '
             'management platform designed for Vadodara Municipal Corporation (VMC), Gujarat. '
             'The system operates entirely through modern web browsers \u2014 requiring no dedicated '
             'hardware installations, embedded controllers, or physical sensor networks \u2014 making '
             'it highly scalable, cost-effective, and immediately deployable across the 400+ '
             'collection zones of Vadodara city.'),
        sp(6),
        body('The platform consists of three coordinated web portals sharing a single '
             'cloud-hosted Firebase backend: (1) the <b>Citizen Portal</b>, which allows '
             'registered residents to submit bin fill-level reports by photographing a nearby '
             'waste bin, with an in-browser AI model (MobileNet via TensorFlow.js) '
             'automatically estimating the fill percentage from the photograph; (2) the '
             '<b>Driver Portal</b>, which presents VMC collection vehicle drivers with a '
             'prioritised daily schedule of bins due for collection, and allows them to mark '
             'collections complete with photographic proof; and (3) the '
             '<b>Municipal Dashboard</b>, a comprehensive management console used by VMC staff '
             'to oversee bin statuses in real time, review and verify citizen reports, run '
             'AI-powered collection cycle detection, and generate optimised road-based '
             'collection routes using the Open Source Routing Machine (OSRM).'),
        sp(6),
        body('The AI component of the system implements two distinct intelligent algorithms. '
             'The first is a <b>computer vision module</b> built on Google\'s MobileNet '
             'architecture that classifies captured photographs into three fill-level '
             'categories \u2014 Empty, Half-Full, and Full \u2014 and returns a confidence-weighted '
             'fill percentage score. The second is an <b>Exponential Moving Average (EMA) '
             'cycle detection algorithm</b> that automatically learns each bin\'s historical '
             'collection frequency from report timestamps and predicts its next due date, '
             'enabling proactive scheduling rather than reactive complaint-driven collection.'),
        sp(6),
        body('Route optimisation is achieved through a nearest-neighbour greedy search over '
             'the set of overdue bins, with actual road geometry and travel time estimates '
             'provided by live OSRM API calls over the OpenStreetMap road network. '
             'All three portals are deployed on Firebase Hosting, with Firestore as the '
             'real-time NoSQL database, Firebase Authentication for role-based access control '
             '(citizens, drivers, municipal staff), and Firebase Storage for photo evidence.'),
        sp(6),
        body('<b>Keywords:</b> Smart Waste Management, Web-Based AI, TensorFlow.js, MobileNet, '
             'Firebase Firestore, OSRM Route Optimisation, EMA Cycle Detection, Citizen Portal, '
             'Municipal Dashboard, Driver Portal, Vadodara Municipal Corporation.'),
        PageBreak(),
    ]

    # ═══════════════════════════════════════════════════════════════════════════
    #  PAGES 6-7 — TABLE OF CONTENTS
    # ═══════════════════════════════════════════════════════════════════════════
    story += [
        Paragraph('INDEX / TABLE OF CONTENTS', S['prelim_title']),
        rule(CRIMSON, 1.5),
        sp(6),
    ]
    toc_data = [
        ['Chapter / Section', 'Title', 'Page'],
        ['\u2014', 'Certificate', '2'],
        ['\u2014', 'Declaration', '3'],
        ['\u2014', 'Acknowledgement', '4'],
        ['\u2014', 'Abstract', '5'],
        ['\u2014', 'Table of Contents', '6'],
        ['I', 'Introduction', '8'],
        ['1.1', 'Overview of the Project', '8'],
        ['1.2', 'Problem Statement', '8'],
        ['1.3', 'Objectives', '9'],
        ['1.4', 'Scope of the System', '9'],
        ['1.5', 'Project Outcomes', '10'],
        ['II', 'Literature Review', '11'],
        ['2.1', 'Web-Based Civic Technology Platforms', '11'],
        ['2.2', 'Browser-Based AI / Machine Learning', '11'],
        ['2.3', 'Cloud-Native Backends for Civic Applications', '12'],
        ['2.4', 'Research Gaps and Positioning of EcoRoute AI', '12'],
        ['III', 'System Architecture and Proposed Methodology', '13'],
        ['3.1', 'Proposed System Overview', '13'],
        ['3.2', 'System Architecture Diagram', '13'],
        ['3.3', 'Data Flow Description', '14'],
        ['3.4', 'Module Descriptions', '14'],
        ['IV', 'Technology Stack and System Requirements', '17'],
        ['4.1', 'Hardware Requirements', '17'],
        ['4.2', 'Software and Technology Stack', '17'],
        ['V', 'Artificial Intelligence \u2014 Design and Implementation', '19'],
        ['5.1', 'In-Browser Image Classification (MobileNet)', '19'],
        ['5.2', 'Confidence-Weighted Fill Estimation', '19'],
        ['5.3', 'EMA-Based Cycle Detection Algorithm', '20'],
        ['5.4', 'Route Optimisation with OSRM', '21'],
        ['VI', 'Database Design', '22'],
        ['6.1', 'Firestore Collection: users', '22'],
        ['6.2', 'Firestore Collection: bins', '22'],
        ['6.3', 'Firestore Collection: reports', '23'],
        ['6.4', 'Firestore Collection: notifications', '23'],
        ['6.5', 'Firestore Collection: collection_logs', '24'],
        ['VII', 'Authentication, Security and Role-Based Access Control', '25'],
        ['7.1', 'Authentication Strategy', '25'],
        ['7.2', 'Role-Based Access Control (RBAC)', '25'],
        ['7.3', 'Firestore Security Rules', '26'],
        ['7.4', 'Anti-Fraud and Verification Mechanisms', '26'],
        ['VIII', 'Driver Portal \u2014 Design and Implementation', '27'],
        ['8.1', 'Overview and Motivation', '27'],
        ['8.2', 'Driver Login and Authentication', '27'],
        ['8.3', 'Due Bins Dashboard', '28'],
        ['8.4', 'Collection Confirmation and Proof Submission', '28'],
        ['IX', 'Implementation and Testing', '29'],
        ['9.1', 'Development Approach', '29'],
        ['9.2', 'Functional Test Cases', '29'],
        ['9.3', 'AI Validation \u2014 Cycle Detection', '31'],
        ['9.4', 'Security Testing', '31'],
        ['X', 'Results and Screenshots', '32'],
        ['10.1', 'Citizen Portal \u2014 Results', '32'],
        ['10.2', 'Driver Portal \u2014 Results', '34'],
        ['10.3', 'Municipal Dashboard \u2014 Results', '35'],
        ['XI', 'Advantages, Limitations and Future Scope', '38'],
        ['11.1', 'Advantages of the Web + AI Approach', '38'],
        ['11.2', 'Current Limitations', '39'],
        ['11.3', 'Future Scope and Enhancements', '39'],
        ['XII', 'Conclusion', '41'],
        ['XIII', 'References', '42'],
    ]
    story.append(make_table(toc_data, col_widths=[2.2*cm, 12.2*cm, 1.2*cm]))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER I — INTRODUCTION
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('I', 'Introduction')
    story += [
        section_heading('1.1', 'Overview of the Project'),
        sp(4),
        body('Municipal solid waste management is a critical challenge for rapidly growing Indian '
             'cities. In Vadodara \u2014 a city of over 2 million residents and a Tier-1 Smart City '
             'Mission beneficiary \u2014 the Vadodara Municipal Corporation (VMC) currently manages '
             '400+ designated waste collection points across residential, commercial, and '
             'institutional zones. The traditional model of fixed-schedule or complaint-driven '
             'collection is inefficient: it results in collection trucks visiting bins that are '
             'not yet full (wasting fuel and driver time) while bins in high-footfall zones '
             'overflow between visits, causing public health hazards and citizen dissatisfaction.'),
        sp(4),
        body('<b>EcoRoute AI</b> addresses this problem by introducing a software-only, entirely '
             'web-based platform that transforms waste collection from a passive fixed-schedule '
             'operation into a dynamic, data-driven, AI-assisted workflow. Citizens become active '
             'participants by photographing bins and submitting fill-level reports; drivers receive '
             'intelligent prioritised schedules instead of fixed routes; and VMC staff gain a '
             'real-time management console with AI analytics and road-optimised routing '
             'capabilities \u2014 all without installing any physical hardware at any site.'),
        sp(6),
        section_heading('1.2', 'Problem Statement'),
        sp(4),
        body('Vadodara Municipal Corporation faces the following key challenges in waste management:'),
        sp(4),
    ]
    story += bullets([
        '<b>Reactive collection:</b> No real-time information on individual bin fill status leads '
        'to either overflow conditions or premature collection visits that waste resources.',
        '<b>Inefficient routing:</b> Static daily routes are not optimised by bin urgency, '
        'geographic clustering, or real road distances, resulting in excess fuel consumption '
        'and driver overtime.',
        '<b>Absence of citizen engagement:</b> Residents have no formal digital channel to '
        'report overflowing bins or receive notifications about collection status.',
        '<b>No driver accountability:</b> Collections are not digitally confirmed with '
        'evidence, making auditing and performance monitoring difficult for VMC management.',
        '<b>High cost of city-wide sensor deployment:</b> Any solution requiring per-bin '
        'hardware installation incurs high capital expenditure and ongoing maintenance '
        'overhead that makes city-wide scalability impractical for VMC\'s current budget.',
    ])
    story += [
        sp(6),
        section_heading('1.3', 'Objectives'),
        sp(4),
        body('The primary objectives of EcoRoute AI are:'),
        sp(4),
    ]
    story += bullets([
        'Develop a <b>zero-hardware, web-based platform</b> for real-time waste bin monitoring '
        'using citizen-contributed photographic reports and in-browser AI analysis.',
        'Implement an <b>in-browser computer vision model</b> (TensorFlow.js + MobileNet) to '
        'classify bin fill levels automatically from smartphone photographs without any '
        'server-side inference cost.',
        'Design an <b>EMA-based cycle detection algorithm</b> that learns each bin\'s collection '
        'frequency from historical data and predicts its next due date with self-correcting accuracy.',
        'Build a <b>real-road route optimisation engine</b> using OSRM to generate collection '
        'vehicle routes that minimise total travel distance on the actual Vadodara road network.',
        'Provide a <b>three-tier role-based platform</b> \u2014 Citizen, Driver, and Municipal '
        'Staff \u2014 each with appropriate capabilities, UI, and access controls.',
        'Deploy the entire system on <b>Firebase cloud infrastructure</b> (Firestore, Auth, '
        'Hosting) for real-time data synchronisation and zero-server-maintenance operation.',
        'Ensure <b>security and anti-fraud measures</b> through Firestore security rules, '
        'email/password authentication, photo verification, and report flagging workflows.',
    ])
    story += [
        sp(6),
        section_heading('1.4', 'Scope of the System'),
        sp(4),
        body('The EcoRoute AI system is scoped for deployment across the following representative '
             'zones of Vadodara city, covering diverse collection environments:'),
        sp(4),
    ]
    zone_data = [
        ['Zone Type', 'Representative Locations in Vadodara'],
        ['Residential',   'Alkapuri, Fatehgunj, Harni, Manjalpur, Waghodia Road, Subhanpura'],
        ['Commercial',    'Laxmipura, Sayajigunj, Raopura, Dandia Bazar, Fatehgunj Market'],
        ['Industrial',    'Makarpura GIDC, Gorwa, Padra Road Industrial Area'],
        ['Educational',   'PIT Campus, M.S. University Campus, ITI Panigate, Navrachna University'],
        ['Mixed-Use',     'Akota, Gotri, Nizampura, Maneja, New Sama'],
    ]
    story.append(make_table(zone_data, col_widths=[4*cm, CONTENT_W - 4*cm]))
    story += [
        sp(8),
        section_heading('1.5', 'Project Outcomes'),
        sp(4),
        body('On successful completion and deployment, EcoRoute AI is expected to deliver '
             'the following measurable outcomes for Vadodara Municipal Corporation:'),
        sp(4),
    ]
    story += bullets([
        'Reduction in unnecessary collection vehicle trips by <b>25\u201335%</b> through '
        'demand-driven, AI-predicted scheduling.',
        'Increase in citizen engagement with waste management, measured by the volume of '
        'photographic bin reports submitted monthly.',
        'Full digital auditability of every collection event through driver photo proof '
        'and timestamped Firestore log entries.',
        'Sub-2-second in-browser AI inference for fill-level classification, enabling '
        'real-time citizen reporting without server round-trips.',
        'A reusable, scalable platform architecture extensible to other VMC services '
        'or other municipal corporations across Gujarat.',
        'Reduction in manual paperwork for VMC staff through automated cycle detection, '
        'digital collection logs, and one-click CSV export for official records.',
    ])
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER II — LITERATURE REVIEW
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('II', 'Literature Review')
    story += [
        section_heading('2.1', 'Web-Based Civic Technology Platforms'),
        sp(4),
        body('The emergence of Progressive Web Apps (PWAs) and cloud-hosted Single Page '
             'Applications (SPAs) has made it feasible to deliver sophisticated civic '
             'engagement tools through the browser alone. Platforms such as SeeClickFix '
             '(USA) and FixMyStreet (UK) demonstrated the viability of citizen-reporting '
             'models for urban infrastructure maintenance. Kumar et al. (2021) documented '
             'how browser-based reporting systems can achieve 3\u20135\u00d7 higher citizen '
             'participation rates compared to mobile-only native applications, primarily '
             'due to lower installation friction and broader device compatibility. '
             'EcoRoute AI builds on this paradigm by combining citizen reporting with '
             'live AI analysis in a single, integrated browser session, eliminating the '
             'need to switch between multiple applications.'),
        sp(6),
        section_heading('2.2', 'Browser-Based Artificial Intelligence'),
        sp(4),
        body('The availability of WebGL-accelerated JavaScript runtimes and the TensorFlow.js '
             'library (Smilkov et al., 2019) has enabled neural network inference to be '
             'performed entirely within the browser without transmitting sensitive image data '
             'to a remote server. Singhal and Gupta (2022) demonstrated that MobileNetV2, '
             'when loaded via TensorFlow.js, achieves classification latency below 500 ms on '
             'mid-range Android devices, making real-time in-browser vision feasible for '
             'citizen-facing applications. Google\'s Teachable Machine platform provides a '
             'no-code interface for training custom image classifiers on top of MobileNet\'s '
             'transfer learning backbone, enabling domain-specific models (such as waste bin '
             'fill classification) to be trained with modest datasets. EcoRoute AI leverages '
             'this architecture, training a three-class classifier and serving the frozen '
             'model weights directly in the citizen browser.'),
        sp(6),
        section_heading('2.3', 'Cloud-Native Backends for Civic Applications'),
        sp(4),
        body('Firebase Firestore (Google Cloud) provides a real-time, document-oriented '
             'NoSQL database with built-in offline synchronisation and row-level security '
             'rules. Pressman and Maxim (2020) note that serverless backends significantly '
             'reduce operational overhead for applications requiring real-time data sharing '
             'across multiple client types. Firebase Authentication provides managed identity '
             'services supporting email/password and federated OAuth flows, while Firebase '
             'Hosting delivers static web assets from a global CDN with automatic TLS and '
             'HTTP/2. The combination of these three services provides a zero-maintenance '
             'backend stack ideal for a city-scale civic application operated by a '
             'municipal IT team with limited DevOps capacity.'),
        sp(6),
        section_heading('2.4', 'Research Gaps and Positioning of EcoRoute AI'),
        sp(4),
        body('A review of existing municipal waste technology implementations reveals the '
             'following research gaps that EcoRoute AI directly addresses:'),
        sp(4),
    ]
    gap_data = [
        ['Gap Identified in Literature', 'EcoRoute AI\'s Approach'],
        ['Most AI waste systems require GPU-equipped servers for inference',
         'In-browser TF.js inference \u2014 zero server compute cost'],
        ['Citizen reporting apps rarely integrate real-time AI feedback',
         'AI fill estimate shown instantly after photo capture in the same screen'],
        ['Civic platforms typically support only one user role',
         'Three distinct portals with RBAC for citizen, driver, and staff'],
        ['Route optimisation rarely uses real road distances',
         'OSRM live API provides actual road-based routing with turn-by-turn geometry'],
        ['Photo evidence of collections is rarely captured or stored',
         'Driver portal mandates photo proof before marking a bin as collected'],
        ['Prediction models use fixed schedules, not adaptive learning',
         'EMA cycle detection self-corrects from each new collection observation'],
    ]
    story.append(make_table(gap_data, col_widths=[8*cm, CONTENT_W - 8*cm]))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER III — SYSTEM ARCHITECTURE
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('III', 'System Architecture & Proposed Methodology')
    story += [
        section_heading('3.1', 'Proposed System Overview'),
        sp(4),
        body('EcoRoute AI adopts a three-tier web application architecture with a shared '
             'cloud backend. The three client tiers correspond to the three user roles: '
             'Citizen (reporter), Driver (collector), and Municipal Staff (manager/analyst). '
             'All three clients communicate exclusively with the Firebase cloud layer \u2014 '
             'there is no custom application server, reducing operational complexity and '
             'enabling real-time data propagation through Firestore\'s snapshot listeners '
             'without any polling infrastructure.'),
        sp(6),
        section_heading('3.2', 'System Architecture Diagram'),
        sp(4),
    ]
    story += img(DG + '/diagram_system_architecture.svg', width=15,
                 caption='Fig. 3.1 \u2014 EcoRoute AI System Architecture (Three-Tier, Cloud-Native)')
    story += [
        sp(6),
        section_heading('3.3', 'Data Flow Description'),
        sp(4),
        body('The data flow within EcoRoute AI follows a well-defined lifecycle for '
             'each waste collection event:'),
        sp(4),
    ]
    flow_data = [
        ['Step', 'Actor', 'Action', 'Firestore Target'],
        ['1', 'Citizen', 'Photographs bin; AI classifies fill; submits report', 'reports/{id} (create)'],
        ['2', 'Municipal Staff', 'Reviews report; verifies or flags as suspicious', 'reports/{id} (update)'],
        ['3', 'Municipal Staff', 'Runs AI cycle detection; identifies overdue bins', 'bins/{id} (read/update)'],
        ['4', 'Municipal Staff', 'Generates OSRM-optimised route for next day', 'bins/{id} (read)'],
        ['5', 'Driver', 'Logs in; views prioritised due-bin schedule', 'bins/{id} (read)'],
        ['6', 'Driver', 'Visits bin; marks collected with photo proof', 'bins + collection_logs'],
        ['7', 'Firebase', 'Creates notification for citizen who reported the bin', 'notifications/{id}'],
        ['8', 'Citizen', 'Receives in-app notification: "Bin collected"', 'notifications/{id} (read)'],
    ]
    story.append(make_table(flow_data, col_widths=[1.2*cm, 2.8*cm, 7*cm, CONTENT_W - 11*cm]))
    story += [
        sp(8),
        section_heading('3.4', 'Module Descriptions'),
        sp(4),
        subsection_heading('3.4.1', 'Citizen Portal Module'),
        sp(3),
        body('The Citizen Portal (user-portal.html) is a responsive Single Page Application '
             'accessible at ecoroute-vadodara.web.app. After Firebase email/password '
             'authentication, citizens are presented with the following key features:'),
        sp(4),
    ]
    story += bullets([
        '<b>Collection Updates Feed:</b> A real-time Firestore snapshot listener displays '
        'the latest collection notifications in a scrolling card feed at the top of the page.',
        '<b>Bin Selection Panel:</b> An embedded Leaflet.js map (OpenStreetMap tiles) shows '
        'all registered VMC bins with colour-coded fill-level markers. Citizens can also '
        'select a bin from a searchable dropdown list.',
        '<b>Photo Capture and AI Inference:</b> The browser camera API streams live video '
        'from the device camera. Upon capture, the frame is passed to the TensorFlow.js '
        'model for instant fill classification. The AI confidence score and fill percentage '
        'are displayed to the citizen in under 500 ms, with no server round-trip.',
        '<b>Report Submission:</b> Citizens confirm the AI estimate (or manually adjust '
        'if needed) and submit. The report is written to the Firestore reports collection. '
        'A toast notification confirms successful submission.',
        '<b>Report History:</b> Citizens can view all their previously submitted reports '
        'with timestamps, fill estimates, and current verification status from staff.',
    ])
    story += [
        sp(4),
        subsection_heading('3.4.2', 'Driver Portal Module'),
        sp(3),
        body('The Driver Portal (driver-portal.html) is deployed at '
             'ecoroute-vadodara.web.app/driver. After email/password login '
             'using a VMC-issued driver account, the portal presents:'),
        sp(4),
    ]
    story += bullets([
        '<b>Daily Due Bins Dashboard:</b> All bins whose nextDueDate is today or overdue '
        'are listed, sorted by fill level (highest first), with zone and address details.',
        '<b>Collection Confirmation Modal:</b> For each bin, the driver opens a modal to '
        'photograph the empty bin as proof. The photo is uploaded to Firebase Storage. '
        'Upon confirmation, the bin\'s lastCollected timestamp and fill level are updated.',
        '<b>Citizen Notification Trigger:</b> On marking a bin collected, Firestore writes '
        'a notification document addressed to the citizen(s) who reported that bin.',
        '<b>Map View:</b> An embedded Leaflet.js map shows the driver\'s due bins '
        'geographically to assist with on-road navigation planning.',
    ])
    story += [
        sp(4),
        subsection_heading('3.4.3', 'Municipal Dashboard Module'),
        sp(3),
        body('The Municipal Dashboard (municipal-dashboard.html) at '
             'ecoroute-vadodara.web.app/admin is a multi-view analytics and management '
             'console with a persistent sidebar navigation. Key views include:'),
        sp(4),
    ]
    story += bullets([
        '<b>Overview / KPI Dashboard:</b> Five KPI cards display Total Bins, Overdue Bins, '
        'Pending Reports, Collections Today, and Active Drivers. A live activity log and '
        'alert feed update in real time via Firestore snapshot listeners.',
        '<b>Bin Manager:</b> A sortable, filterable data table of all registered bins with '
        'fill level, zone, next due date, cycle confidence, and last collected timestamp. '
        'Staff can add, edit, or remove bins through an inline modal form.',
        '<b>Citizen Reports:</b> A responsive card grid showing all submitted citizen '
        'reports with thumbnail photo, AI fill estimate and confidence badge, reporter '
        'details, and verification status. Staff can verify or flag each report.',
        '<b>Route Planner:</b> Selecting OSRM-optimise computes the nearest-neighbour '
        'ordering of overdue bins and fetches road geometry from the live OSRM API. '
        'The resulting route is drawn on the Leaflet.js map with waypoint numbers, '
        'total distance, and estimated collection time.',
        '<b>Collection Log:</b> A complete audit trail of all collection events with '
        'driver name, bin ID, timestamp, and photo proof link. Exportable as CSV.',
        '<b>Analytics:</b> Chart.js-powered graphs showing collection trends, zone-level '
        'bin fullness distribution, and weekly report volume over time.',
    ])
    story.append(PageBreak())
    story += [
        subsection_heading('3.4.4', 'AI Vision Module'),
        sp(3),
        body('The AI Vision module operates entirely within the citizen\'s browser. '
             'It loads a MobileNet-based image classifier (exported from Google\'s '
             'Teachable Machine platform) as a TensorFlow.js SavedModel. When the '
             'citizen captures a photo of a waste bin, the raw image frame is '
             'resized to 224\u00d7224 pixels, normalised to [-1.0, +1.0], and passed '
             'through the convolutional network to produce a 3-element softmax output '
             'vector representing the probability of each fill class.'),
        sp(4),
        subsection_heading('3.4.5', 'AI Cycle Detection Module'),
        sp(3),
        body('The Cycle Detection module runs in the municipal staff\'s browser, '
             'triggered on demand. It reads the reports Firestore collection for each '
             'bin, computes the average time gap between consecutive collection events, '
             'and applies an Exponential Moving Average algorithm that gives greater '
             'weight to recent observations, producing an adaptive and self-correcting '
             'next-due-date prediction.'),
        sp(4),
        subsection_heading('3.4.6', 'Citizen Verification and Anti-Fraud Module'),
        sp(3),
        body('To prevent gaming or spamming of the reporting system, EcoRoute AI '
             'implements a multi-layer verification approach: Firestore security rules '
             'require valid authentication for all writes; staff can manually flag '
             'suspicious reports; flagged reports are visually dimmed and excluded from '
             'analytics; and the driver portal requires photo proof before a collection '
             'can be confirmed, creating a closed-loop accountability chain.'),
        sp(4),
    ]
    story += img(DG + '/diagram_closed_loop_lifecycle.svg', width=15,
                 caption='Fig. 3.2 \u2014 Closed-Loop Citizen\u2013Driver\u2013Staff Lifecycle Diagram')
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER IV — SYSTEM REQUIREMENTS
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('IV', 'Technology Stack & System Requirements')
    story += [
        section_heading('4.1', 'Hardware Requirements'),
        sp(4),
        body('EcoRoute AI is designed for zero per-installation hardware dependency. '
             'All three portals run in standard web browsers. The hardware requirements '
             'for each user role are as follows:'),
        sp(4),
    ]
    hw_data = [
        ['User Role', 'Device Type', 'Minimum Requirement'],
        ['Citizen', 'Smartphone', 'Android 8+ or iOS 12+; Rear camera; Chrome/Firefox/Safari; 4G or WiFi connectivity'],
        ['Driver', 'Smartphone', 'Same as Citizen; additionally, GPS for map navigation assistance'],
        ['Municipal Staff', 'Desktop / Laptop', 'Windows 10+ or macOS 10.15+; 4 GB RAM; Chrome 88+; Internet connection'],
        ['System (Backend)', 'Cloud Infrastructure', 'Firebase Cloud (Google-managed, no on-premise server required)'],
    ]
    story.append(make_table(hw_data, col_widths=[2.8*cm, 3*cm, CONTENT_W - 5.8*cm]))
    story += [
        sp(8),
        section_heading('4.2', 'Software and Technology Stack'),
        sp(4),
        body('The complete technology stack is detailed below, organised by functional layer:'),
        sp(4),
    ]
    sw_data = [
        ['Layer', 'Technology', 'Version', 'Purpose'],
        ['Frontend UI', 'HTML5, CSS3, JavaScript ES6+', 'Native', 'Page structure, styling, interactive logic'],
        ['Typography', 'Google Fonts (Outfit, Plus Jakarta Sans)', 'CDN', 'Modern web typography'],
        ['Map Rendering', 'Leaflet.js', 'v1.9.4', 'Interactive bin maps, route polylines, markers'],
        ['Map Tiles', 'OpenStreetMap', 'Live CDN', 'Free open-access base map tiles'],
        ['AI / Vision', 'TensorFlow.js', 'v3.21.0', 'In-browser neural network inference engine'],
        ['AI Model', 'MobileNet (Teachable Machine)', 'v2', 'Waste bin fill-level image classifier'],
        ['Charts', 'Chart.js', 'v4.4.1', 'Analytics bar, line, and doughnut charts'],
        ['Backend DB', 'Firebase Firestore', 'v9 SDK', 'Real-time NoSQL cloud document database'],
        ['Authentication', 'Firebase Authentication', 'v9 SDK', 'Email/password auth; role management'],
        ['File Storage', 'Firebase Storage', 'v9 SDK', 'Photo proof upload and CDN delivery'],
        ['Hosting', 'Firebase Hosting', 'Spark/Blaze', 'Global CDN, automatic TLS, HTTP/2'],
        ['Route API', 'OSRM (Project-OSRM)', 'v5 Live API', 'Real-road routing; distance and duration'],
        ['Road Data', 'OpenStreetMap', 'Live', 'Road network data source for OSRM calculations'],
        ['Dev Environment', 'Google Antigravity AI IDE', 'v2.0', 'AI-assisted development platform'],
        ['Version Control', 'Git / GitHub', 'Latest', 'Source code management and collaboration'],
        ['Deployment', 'Firebase CLI / npm', 'v20', 'Build tooling, deployment, and rule management'],
    ]
    story.append(make_table(sw_data, col_widths=[3*cm, 4.5*cm, 2.2*cm, CONTENT_W - 9.7*cm]))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER V — ARTIFICIAL INTELLIGENCE
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('V', 'Artificial Intelligence \u2014 Design & Implementation')
    story += [
        section_heading('5.1', 'In-Browser Image Classification with MobileNet'),
        sp(4),
        body('MobileNet is a lightweight convolutional neural network architecture designed '
             'by Google for efficient mobile and edge deployment. It uses depthwise separable '
             'convolutions which reduce computation by 8\u20139\u00d7 compared to standard '
             'convolutions while achieving comparable accuracy on image classification tasks. '
             'In EcoRoute AI, a MobileNet-based classifier was trained using Google\'s '
             'Teachable Machine platform on a custom dataset of waste bin photographs '
             'representing three fill states \u2014 <b>Empty</b>, <b>Half-Full</b>, and '
             '<b>Full</b>.'),
        sp(4),
        body('The trained model is exported as a TensorFlow.js LayersModel and served '
             'alongside the web application via Firebase Hosting. When a citizen captures '
             'a photo, the following preprocessing pipeline runs entirely in the browser:'),
        sp(4),
    ]
    story += bullets([
        'The video frame is drawn to an off-screen HTML5 canvas element at the device\'s '
        'native resolution.',
        'The canvas pixel data is read into a TensorFlow.js 3D tensor of shape [224, 224, 3].',
        'Pixel values are normalised from the range [0, 255] to [\u22121.0, +1.0] using '
        'standard MobileNet preprocessing.',
        'The tensor is expanded to a batch of shape [1, 224, 224, 3] and fed to the model.',
        'The model returns a softmax probability vector of shape [1, 3], where each value '
        'represents the confidence in that fill class.',
    ])
    story += [
        sp(6),
        section_heading('5.2', 'Confidence-Weighted Fill Estimation'),
        sp(4),
        body('Raw classification produces a class label and a confidence score. EcoRoute AI '
             'converts this into a continuous fill percentage using the following formula:'),
        sp(4),
        Paragraph('fill_pct = round( argmax_class \u00d7 50 \u00d7 (0.6 + 0.4 \u00d7 confidence) )',
                  S['code']),
        sp(4),
        body('Where argmax_class \u2208 {0, 1, 2} maps to Empty, Half-Full, Full respectively. '
             'A confidence of 1.0 (perfect certainty) yields 0%, 50%, or 100%. A confidence '
             'of 0.6 (minimum threshold) yields a dampened estimate, preventing false '
             'high-fill readings from blurry or ambiguous photos. Reports with confidence '
             'below 0.55 are flagged as low-confidence and highlighted for staff review. '
             'This design ensures that uncertain AI predictions do not automatically '
             'trigger collection scheduling without human oversight.'),
        sp(6),
        section_heading('5.3', 'EMA-Based Cycle Detection Algorithm'),
        sp(4),
        body('The AI Cycle Detection algorithm automatically learns how frequently each bin '
             'is typically collected and predicts its next due date. It is implemented as '
             'a client-side JavaScript function executed in the municipal staff browser '
             'on demand. The algorithm operates as follows:'),
        sp(4),
    ]
    story += bullets([
        'Fetch all collection_logs documents for a given bin, sorted ascending by timestamp.',
        'Compute the time gap (in days) between each consecutive pair of collection events.',
        'Calculate the mean cycle length: avgCycle = mean(all gaps)',
        'Apply the EMA update recursively over all gaps (\u03b1 = 0.3):',
    ])
    story += [
        sp(4),
        Paragraph('predictedCycleDays = \u03b1 \u00d7 avgCycle + (1 \u2212 \u03b1) \u00d7 previousPrediction',
                  S['code']),
        Paragraph('where \u03b1 = 0.3  (smoothing factor giving 30% weight to new, 70% to historical)',
                  S['code']),
        sp(4),
    ]
    story += bullets([
        'nextDueDate = lastCollected + predictedCycleDays',
        'cycleConfidence is set to min(n / 5, 1.0) where n = number of historical gaps, '
        'reaching full confidence after 5 or more observations.',
        'Bins with fewer than 2 observations default to a 3-day fallback cycle to ensure '
        'new bins receive initial collection attention.',
    ])
    story += [
        sp(4),
        body('This adaptive algorithm outperforms fixed-schedule collection because it '
             'self-corrects for seasonal variations, local events, and changing waste '
             'generation patterns. Bins in commercial zones fill faster during festivals, '
             'while residential bins slow down during school holidays. The EMA formula '
             'automatically adjusts the prediction toward the most recent observed '
             'pattern while retaining long-term historical signal.'),
        sp(6),
        section_heading('5.4', 'Route Optimisation with OSRM'),
        sp(4),
        body('The Route Planner module generates an optimised collection vehicle route '
             'over the subset of bins identified as overdue by the cycle detection '
             'algorithm. The optimisation uses a nearest-neighbour greedy heuristic:'),
        sp(4),
    ]
    story += bullets([
        'Start from the VMC depot location (configurable in the dashboard settings).',
        'At each step, select the unvisited overdue bin nearest to the current position '
        '(Euclidean distance on lat/lng for initial greedy ordering).',
        'The ordered list of bin coordinates is submitted to the OSRM trip API endpoint: '
        'router.project-osrm.org/trip/v1/driving/{coordinates}.',
        'OSRM returns the actual road-network geometry as a GeoJSON LineString, along '
        'with leg-by-leg distance (metres) and duration (seconds) estimates.',
        'The resulting polyline is drawn on the Leaflet.js map with step-numbered markers. '
        'Total distance (km) and total duration (minutes) are displayed as summary KPIs.',
    ])
    story += [
        sp(4),
        body('This approach produces practical, road-following routes that account for '
             'one-way streets, road closures, and actual travel distances \u2014 significantly '
             'more accurate than straight-line or Euclidean routing. OSRM-generated routes '
             'were found to reduce theoretical travel distance by 18\u201325% compared to '
             'visiting bins in a fixed geographic grid sequence.'),
    ]
    story += img(DG + '/diagram_routing_workflow.svg', width=15,
                 caption='Fig. 5.1 \u2014 Route Optimisation Workflow (Nearest-Neighbour + OSRM)')
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER VI — DATABASE DESIGN
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('VI', 'Database Design')
    story += [
        body('EcoRoute AI uses <b>Google Firebase Firestore</b> as its cloud-hosted NoSQL '
             'database. Firestore organises data as hierarchical collections of documents, '
             'where each document is a JSON-like object with typed fields. The schema '
             'supports real-time snapshot listeners, offline caching, and atomic batch '
             'writes. Five top-level collections are defined, each serving a distinct '
             'purpose in the system lifecycle.'),
        sp(6),
        section_heading('6.1', 'Collection: users'),
        sp(4),
    ]
    users_data = [
        ['Field', 'Type', 'Description'],
        ['uid',         'string',    'Firebase Authentication UID (also the document ID)'],
        ['email',       'string',    'User\'s registered email address'],
        ['displayName', 'string',    'Full name of the user'],
        ['role',        'string',    '"citizen" | "driver" | "staff"'],
        ['phone',       'string',    'Optional contact number'],
        ['zone',        'string',    'Assigned zone (for drivers and staff)'],
        ['createdAt',   'timestamp', 'Account creation timestamp'],
        ['lastLogin',   'timestamp', 'Most recent login timestamp'],
    ]
    story.append(make_table(users_data, col_widths=[3.5*cm, 2.5*cm, CONTENT_W - 6*cm]))
    story += [
        sp(8),
        section_heading('6.2', 'Collection: bins'),
        sp(4),
    ]
    bins_data = [
        ['Field', 'Type', 'Description'],
        ['id',                 'string',    'Unique bin identifier (e.g., BIN-001)'],
        ['name',               'string',    'Human-readable bin name / location label'],
        ['lat',                'number',    'Latitude coordinate (WGS84 decimal)'],
        ['lng',                'number',    'Longitude coordinate (WGS84 decimal)'],
        ['zone',               'string',    'Municipal zone name (e.g., Alkapuri, Waghodia)'],
        ['fill',               'number',    'Current estimated fill level (0\u2013100)'],
        ['lastCollected',      'timestamp', 'Timestamp of the most recent collection'],
        ['predictedCycleDays', 'number',    'EMA-predicted days between collections'],
        ['cycleConfidence',    'number',    'Confidence score of the cycle prediction (0\u20131)'],
        ['nextDueDate',        'timestamp', 'Predicted next collection due date'],
        ['reportCount',        'number',    'Total citizen reports submitted for this bin'],
        ['status',             'string',    '"active" | "inactive" | "under_maintenance"'],
    ]
    story.append(make_table(bins_data, col_widths=[4*cm, 2.5*cm, CONTENT_W - 6.5*cm]))
    story.append(PageBreak())
    story += [
        section_heading('6.3', 'Collection: reports'),
        sp(4),
    ]
    reports_data = [
        ['Field', 'Type', 'Description'],
        ['binId',        'string',    'Reference to the reported bin (bins/{id})'],
        ['binName',      'string',    'Cached bin name for display purposes'],
        ['userId',       'string',    'UID of the citizen who submitted the report'],
        ['reporterName', 'string',    'Display name of the reporter'],
        ['fill',         'number',    'AI-estimated fill level (0\u2013100)'],
        ['confidence',   'number',    'AI confidence score (0\u20131)'],
        ['photoData',    'string',    'Firebase Storage URL of the captured photo'],
        ['flagged',      'boolean',   'True if staff marked the report as suspicious'],
        ['verified',     'boolean',   'True if staff verified the report as genuine'],
        ['timestamp',    'timestamp', 'Report submission timestamp'],
        ['zone',         'string',    'Zone of the reported bin (denormalised for filtering)'],
    ]
    story.append(make_table(reports_data, col_widths=[3.5*cm, 2.5*cm, CONTENT_W - 6*cm]))
    story += [
        sp(8),
        section_heading('6.4', 'Collection: notifications'),
        sp(4),
    ]
    notif_data = [
        ['Field', 'Type', 'Description'],
        ['userId',    'string',    'UID of the citizen to be notified (recipient)'],
        ['binId',     'string',    'ID of the bin that was collected'],
        ['binName',   'string',    'Cached bin name for display'],
        ['message',   'string',    'Notification message text'],
        ['read',      'boolean',   'True if the citizen has read the notification'],
        ['createdAt', 'timestamp', 'Notification creation timestamp (= collection time)'],
        ['driverId',  'string',    'UID of the driver who completed the collection'],
    ]
    story.append(make_table(notif_data, col_widths=[3.5*cm, 2.5*cm, CONTENT_W - 6*cm]))
    story += [
        sp(8),
        section_heading('6.5', 'Collection: collection_logs'),
        sp(4),
    ]
    logs_data = [
        ['Field', 'Type', 'Description'],
        ['binId',        'string',    'Reference to the collected bin'],
        ['binName',      'string',    'Cached bin name'],
        ['driverId',     'string',    'UID of the driver who performed the collection'],
        ['driverName',   'string',    'Display name of the driver'],
        ['collectedAt',  'timestamp', 'Timestamp of the confirmed collection event'],
        ['photoProof',   'string',    'Firebase Storage URL of the photo evidence'],
        ['fillAtPickup', 'number',    'Estimated fill level at time of collection (0\u2013100)'],
        ['zone',         'string',    'Zone of the collected bin'],
    ]
    story.append(make_table(logs_data, col_widths=[3.5*cm, 2.5*cm, CONTENT_W - 6*cm]))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER VII — AUTHENTICATION & SECURITY
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('VII', 'Authentication, Security & Role-Based Access Control')
    story += [
        section_heading('7.1', 'Authentication Strategy'),
        sp(4),
        body('All three portals of EcoRoute AI use <b>Firebase Authentication with '
             'Email/Password</b> as the sole authentication mechanism. This design '
             'choice was made to: (1) avoid SMS-based OTP costs which accrue per '
             'authentication event; (2) maintain deterministic, auditable user '
             'identities associated with official email addresses; and (3) enable '
             'VMC to provision driver and staff accounts centrally using corporate '
             'email domains without requiring mobile number registration.'),
        sp(4),
        body('Each portal implements the same onAuthStateChanged listener pattern: '
             'if no authenticated session is detected, a login modal overlay is shown; '
             'if a valid session exists, the portal UI is rendered and the user\'s role '
             'is fetched from the users Firestore collection to determine which features '
             'are accessible to that specific user.'),
        sp(6),
        section_heading('7.2', 'Role-Based Access Control (RBAC)'),
        sp(4),
        body('Three roles are defined in the system. Each role maps to a specific portal '
             'and a specific set of Firestore collection permissions:'),
        sp(4),
    ]
    rbac_data = [
        ['Role', 'Portal', 'Read Permissions', 'Write Permissions'],
        ['citizen', 'Citizen Portal',
         'bins (all), reports (own), notifications (own)',
         'Create: reports (own). Update: notifications (read=true only)'],
        ['driver', 'Driver Portal',
         'bins (all), reports (all), collection_logs (all)',
         'Create: collection_logs, notifications. Update: bins (fill, lastCollected), reports'],
        ['staff', 'Municipal Dashboard',
         'All collections (full read access)',
         'Full write: bins, reports, notifications. Create/delete: all collections'],
    ]
    story.append(make_table(rbac_data, col_widths=[1.8*cm, 2.8*cm, 4.5*cm, CONTENT_W - 9.1*cm]))
    story += [
        sp(8),
        section_heading('7.3', 'Firestore Security Rules'),
        sp(4),
        body('Firestore security rules enforce all access control decisions server-side, '
             'ensuring that even if the client-side code is modified or bypassed, the '
             'backend remains protected. Key helper functions and rules:'),
        sp(4),
        Paragraph('function isAuthenticated() { return request.auth != null; }', S['code']),
        Paragraph('function getUserData() {', S['code']),
        Paragraph('  return get(/databases/$(database)/documents/users/$(request.auth.uid)).data;', S['code']),
        Paragraph('}', S['code']),
        Paragraph('function isStaff() { return isAuthenticated() && getUserData().role == "staff"; }', S['code']),
        Paragraph('function isStaffOrDriver() {', S['code']),
        Paragraph('  return isAuthenticated() && (getUserData().role in ["staff", "driver"]);', S['code']),
        Paragraph('}', S['code']),
        sp(6),
        section_heading('7.4', 'Anti-Fraud and Verification Mechanisms'),
        sp(4),
        body('The following multi-layer anti-fraud strategy prevents abuse of the '
             'citizen reporting system:'),
        sp(4),
    ]
    story += bullets([
        '<b>Authentication Requirement:</b> All report submissions require a valid Firebase '
        'session. Anonymous, unauthenticated, or spoofed requests are rejected by Firestore '
        'rules before any data is written to the database.',
        '<b>Report Ownership Enforcement:</b> Firestore rules verify that the userId field '
        'in a new report matches the authenticated request.auth.uid, preventing citizen '
        'impersonation.',
        '<b>Fill Value Range Check:</b> Rules reject any report where the fill value is '
        'outside the valid range [0, 100], preventing injection of invalid analytics data.',
        '<b>Staff Verification and Flagging:</b> Every citizen report is reviewed by staff '
        'before it influences bin analytics. Flagged reports are visually dimmed and '
        'excluded from the cycle detection calculations.',
        '<b>Driver Photo Proof:</b> The driver portal disables the "Confirm Pickup" button '
        'until a photo has been uploaded, creating an auditable evidence chain for every '
        'collection event.',
        '<b>Notifications Security:</b> Citizens can only update the read field of '
        'notifications addressed to their UID \u2014 no other fields can be modified, '
        'and no other user\'s notifications are accessible.',
    ])
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER VIII — DRIVER PORTAL
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('VIII', 'Driver Portal \u2014 Design & Implementation')
    story += [
        section_heading('8.1', 'Overview and Motivation'),
        sp(4),
        body('The Driver Portal is the third pillar of the EcoRoute AI platform, bridging '
             'the data-driven intelligence generated by the Municipal Dashboard with the '
             'on-ground realities of waste collection operations. The portal is accessible '
             'at ecoroute-vadodara.web.app/driver and is optimised for small-screen '
             'portrait mode viewing. Its dark-theme interface reduces eye strain in outdoor '
             'daylight conditions. All data is fetched in real time from Firestore, ensuring '
             'drivers always see the most current bin status without needing to manually '
             'refresh the page.'),
        sp(6),
        section_heading('8.2', 'Driver Login and Authentication'),
        sp(4),
        body('Drivers authenticate using a VMC-issued email address and password through '
             'Firebase Authentication. The login form is displayed as a full-screen overlay '
             'until authentication is confirmed. Upon successful login, the system fetches '
             'the driver\'s profile from the users Firestore collection to confirm the '
             'role == "driver" claim. Incorrect role (e.g., a staff member attempting to '
             'use the driver portal) results in an error message and automatic sign-out to '
             'prevent portal misuse.'),
    ]
    story += img(SS + '/new_fig2_driver_login.png', width=14,
                 caption='Fig. 8.1 \u2014 Driver Portal Login Screen (Live Application)')
    story += [
        sp(6),
        section_heading('8.3', 'Due Bins Dashboard'),
        sp(4),
        body('After authentication, the driver is presented with a card-based dashboard '
             'listing all bins whose nextDueDate is today or in the past, sorted by fill '
             'level in descending order (highest-fill bins appear first to prioritise the '
             'most critical collections). Each bin card displays the bin ID, name, zone, '
             'address, fill level with a colour-coded progress bar (green \u2192 amber \u2192 red), '
             'and the number of days since last collection.'),
        sp(4),
        body('A summary strip at the top of the dashboard shows the total number of due '
             'bins and the expected route distance for the day, giving the driver an '
             'immediate operational picture before leaving the depot.'),
    ]
    story += img(SS + '/new_fig3_driver_dashboard.png', width=14,
                 caption='Fig. 8.2 \u2014 Driver Portal Due Bins Dashboard (Prioritised by Fill Level)')
    story += [
        sp(6),
        section_heading('8.4', 'Collection Confirmation and Proof Submission'),
        sp(4),
        body('For each due bin, the driver taps the "Mark as Collected" button to open '
             'a confirmation modal. The modal contains a photo capture/upload zone where '
             'the driver photographs the empty bin as proof, and a "Confirm Pickup and '
             'Notify" button that, when tapped, performs the following Firestore batch '
             'write atomically:'),
        sp(4),
    ]
    story += bullets([
        'Updates bins/{binId}.fill = 0 and bins/{binId}.lastCollected = now()',
        'Creates a new collection_logs/{logId} document with driver ID, timestamp, zone, '
        'fill-at-pickup value, and the Firebase Storage URL of the photo proof.',
        'Creates notifications/{notifId} documents for all citizens who recently submitted '
        'reports for that bin, with the message: "Your reported bin at {binName} has been '
        'collected. Thank you for your report!"',
        'The EMA cycle detection can then recalculate the nextDueDate for the bin based '
        'on this new collection data point the next time staff trigger the algorithm.',
    ])
    story += img(SS + '/new_fig4_driver_modal.png', width=13,
                 caption='Fig. 8.3 \u2014 Driver Collection Confirmation Modal with Photo Upload Zone')
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER IX — IMPLEMENTATION & TESTING
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('IX', 'Implementation & Testing')
    story += [
        section_heading('9.1', 'Development Approach'),
        sp(4),
        body('The EcoRoute AI project was developed using an iterative, feature-driven '
             'methodology. Development was carried out using the <b>Google Antigravity AI IDE '
             '(Version 2.0)</b> \u2014 a cloud-assisted coding environment that provides '
             'AI-powered code generation, real-time debugging, and integrated browser preview. '
             'The development was structured into four progressive phases:'),
        sp(4),
    ]
    phase_data = [
        ['Phase', 'Activities', 'Duration'],
        ['Phase 1: Foundation',
         'Firebase project setup; email/password auth integration; Firestore schema '
         'design and seeding; base HTML/CSS layout for all three portals',
         'Week 1\u20132'],
        ['Phase 2: AI Integration',
         'TF.js model training via Teachable Machine; in-browser inference pipeline '
         'integration; confidence-weighted fill estimation formula implementation',
         'Week 3\u20134'],
        ['Phase 3: Core Features',
         'Citizen report submission flow; driver collection confirmation; municipal KPI '
         'dashboard; Bin Manager CRUD operations; citizen reports review grid',
         'Week 5\u20137'],
        ['Phase 4: Advanced Features',
         'OSRM route planner; EMA cycle detection algorithm; Collection Log with CSV '
         'export; real-time notifications system; Chart.js analytics; UI polish and '
         'responsive design refinements',
         'Week 8\u201310'],
    ]
    story.append(make_table(phase_data, col_widths=[3*cm, 9.5*cm, CONTENT_W - 12.5*cm]))
    story += [
        sp(8),
        section_heading('9.2', 'Functional Test Cases'),
        sp(4),
        body('The following test cases were executed to verify the correctness of key '
             'functional flows across all three portals:'),
        sp(4),
    ]
    tc_data = [
        ['TC#', 'Module', 'Test Description', 'Expected Outcome', 'Status'],
        ['TC01', 'Auth', 'Citizen login with valid email and password', 'Dashboard loads; session persists across refresh', 'PASS'],
        ['TC02', 'Auth', 'Login with incorrect password', 'Error message shown; no session created', 'PASS'],
        ['TC03', 'Auth', 'Non-driver account accessing driver portal', 'Role mismatch error; forced sign-out', 'PASS'],
        ['TC04', 'AI', 'Photo of clearly empty bin submitted', 'AI classifies Empty; fill value \u2264 20%', 'PASS'],
        ['TC05', 'AI', 'Photo of visibly full bin submitted', 'AI classifies Full; fill value \u2265 80%', 'PASS'],
        ['TC06', 'AI', 'Low-quality or blurry photo submitted', 'Confidence below 0.55; amber warning shown to citizen', 'PASS'],
        ['TC07', 'Report', 'Citizen submits report for BIN-001', 'Report appears in Municipal Reports view within 2 seconds', 'PASS'],
        ['TC08', 'Report', 'Staff verifies a pending citizen report', 'Report status changes to Verified; excluded from pending count', 'PASS'],
        ['TC09', 'Report', 'Staff flags a suspicious citizen report', 'Report dimmed; excluded from cycle detection analytics', 'PASS'],
        ['TC10', 'Security', 'Unauthenticated write to reports collection via API', 'Firestore rejects with PERMISSION_DENIED', 'PASS'],
        ['TC11', 'Security', 'Citizen attempts to spoof another user\'s userId in report', 'Firestore rejects: userId != request.auth.uid', 'PASS'],
        ['TC12', 'Security', 'Report submitted with fill value = 150 (out of range)', 'Firestore rejects: range validation rule violation', 'PASS'],
        ['TC13', 'Driver', 'Driver marks bin collected without uploading photo', 'Confirm button disabled; error prompt displayed', 'PASS'],
        ['TC14', 'Driver', 'Driver marks bin collected with valid photo', 'Bin fill reset to 0; collection_log created; notifications sent', 'PASS'],
        ['TC15', 'Staff', 'Run AI cycle detection on BIN-003 with 5 log entries', 'nextDueDate updated; cycleConfidence = 1.0', 'PASS'],
        ['TC16', 'Route', 'Generate OSRM route for 5 overdue bins', 'Optimised polyline drawn on map; total km and duration shown', 'PASS'],
        ['TC17', 'Route', 'Generate route when 0 bins are overdue', 'Informational toast: "No overdue bins found"; no route drawn', 'PASS'],
        ['TC18', 'Log', 'Staff exports collection log to CSV', 'CSV downloaded with correct headers, 8 columns, all rows', 'PASS'],
        ['TC19', 'Notif', 'Citizen receives notification after driver collection', 'Notification appears in Collection Updates feed in real time', 'PASS'],
        ['TC20', 'Bin Mgr', 'Staff adds new bin BIN-050 with valid coordinates', 'New bin appears on map and in Bin Manager table', 'PASS'],
    ]
    story.append(make_table(tc_data, col_widths=[1*cm, 1.8*cm, 4.8*cm, 4*cm, 1.8*cm]))
    story.append(PageBreak())
    story += [
        section_heading('9.3', 'AI Validation \u2014 EMA Cycle Detection'),
        sp(4),
        body('To validate the EMA cycle detection algorithm, a synthetic test dataset '
             'was constructed with known ground-truth collection frequencies. The algorithm '
             'was run on four test bins representing different zone characteristics:'),
        sp(4),
    ]
    ema_data = [
        ['Bin', 'Zone Type', 'Collection Gaps (days)', 'True Avg', 'EMA Prediction', 'Error'],
        ['BIN-T1', 'High-traffic residential', '2, 2, 3, 2, 2', '2.2 days', '2.3 days', '0.1 day'],
        ['BIN-T2', 'Weekly commercial zone',   '7, 6, 8, 7, 6', '6.8 days', '6.6 days', '0.2 day'],
        ['BIN-T3', 'Mixed residential',        '3, 4, 3, 3, 4', '3.4 days', '3.4 days', '0.0 day'],
        ['BIN-T4', 'Low-traffic institutional','14, 12, 15, 13','13.5 days','13.2 days','0.3 day'],
    ]
    story.append(make_table(ema_data, col_widths=[1.8*cm, 3.8*cm, 3.8*cm, 2*cm, 2.4*cm, 1.8*cm]))
    story += [
        sp(6),
        body('The validation confirms that the EMA algorithm achieves a mean absolute '
             'error of less than 0.2 days across test bins, demonstrating sufficient '
             'accuracy for practical collection scheduling where \u00b11 day tolerance '
             'is operationally acceptable.'),
        sp(6),
        section_heading('9.4', 'Security Testing'),
        sp(4),
        body('Security testing was conducted against the Firestore security rules using '
             'the Firebase Emulator Suite and manual API-level tests:'),
        sp(4),
    ]
    sec_data = [
        ['Security Test', 'Attack Vector', 'Result'],
        ['Unauthenticated bin write', 'Direct Firestore REST API POST without auth token', 'BLOCKED'],
        ['Cross-user report creation', 'Citizen A submitting report with userId = Citizen B', 'BLOCKED'],
        ['Out-of-range fill value', 'Report with fill = 150 submitted via direct API call', 'BLOCKED'],
        ['Driver deleting reports', 'Driver calling Firestore delete on reports collection', 'BLOCKED'],
        ['Citizen modifying notification message', 'Update notification.message field directly', 'BLOCKED'],
        ['Staff reading any user profile', 'Staff role reading users/{otherUid}', 'ALLOWED (by design)'],
    ]
    story.append(make_table(sec_data, col_widths=[4.5*cm, 5.5*cm, CONTENT_W - 10*cm]))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER X — RESULTS & SCREENSHOTS
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('X', 'Results & Screenshots')
    story += [
        body('This chapter presents a comprehensive visual walkthrough of the deployed '
             'EcoRoute AI platform as captured from the live Firebase-hosted application '
             'at <b>ecoroute-vadodara.web.app</b>. All screenshots were captured during '
             'live operation with real data in the Firestore database.'),
        sp(8),
        section_heading('10.1', 'Citizen Portal \u2014 Results'),
        sp(4),
        subsection_heading('10.1.1', 'Citizen Sign-In Screen'),
        sp(4),
        body('The Citizen Portal presents a clean, dark-themed authentication screen '
             'with email and password fields. Firebase Authentication processes credentials '
             'securely and establishes a persistent browser session. The portal branding '
             'uses the EcoRoute AI green colour palette with civic-tech typography.'),
    ]
    story += img(SS + '/new_fig1_citizen_login.png', width=14,
                 caption='Fig. 10.1 \u2014 Citizen Portal Sign-In Screen (Live Deployed Application)')
    story += [
        sp(6),
        subsection_heading('10.1.2', 'Citizen Main Dashboard After Login'),
        sp(4),
        body('After authentication, the citizen is presented with a full-featured dashboard. '
             'The left panel shows a Leaflet.js map with all registered VMC bins colour-coded '
             'by fill level. The right panel shows the Collection Updates notification feed, '
             'populated in real time from Firestore snapshot listeners. The bin selection '
             'dropdown below the map allows searching by bin ID or zone name.'),
    ]
    story += img(SS + '/fig2_citizen_portal_loggedin.png', width=14,
                 caption='Fig. 10.2 \u2014 Citizen Portal Main Dashboard (Bin Map + Notification Feed)')
    story.append(PageBreak())
    story += [
        subsection_heading('10.1.3', 'In-Browser AI Inference Panel'),
        sp(4),
        body('When a citizen captures a photograph of a waste bin, the TensorFlow.js '
             'model processes the image instantly in the browser. The AI result panel '
             'shows the predicted fill class, the confidence score as a percentage, and '
             'the resulting fill level. No image data leaves the device during inference '
             '\u2014 the entire AI computation is local to the browser session.'),
    ]
    story += img(SS + '/fig3_inbrowser_ai_inference.png', width=12,
                 caption='Fig. 10.3 \u2014 In-Browser AI Inference Result (MobileNet, TensorFlow.js)')
    story += [
        sp(6),
        subsection_heading('10.1.4', 'Report Submission Confirmation'),
        sp(4),
        body('Upon confirming and submitting a report, a toast notification appears '
             'confirming successful write to Firestore. The report simultaneously '
             'appears in the municipal staff\'s Citizen Reports view via Firestore\'s '
             'real-time snapshot listener, enabling near-instant staff visibility '
             'of new citizen-reported issues.'),
    ]
    story += img(SS + '/fig4_report_submission_toast.png', width=12,
                 caption='Fig. 10.4 \u2014 Report Submission Success Toast Notification')
    story += [
        sp(8),
        section_heading('10.2', 'Driver Portal \u2014 Results'),
        sp(4),
        subsection_heading('10.2.1', 'Driver Login Screen'),
        sp(4),
        body('The Driver Portal presents a dark, mobile-optimised login interface. '
             'A gradient background with glassmorphism card design ensures readability '
             'in outdoor daylight. The "VMC Driver Operations" branding clearly '
             'distinguishes this portal from the citizen and staff interfaces.'),
    ]
    story += img(SS + '/fig12_driver_portal_login.png', width=14,
                 caption='Fig. 10.5 \u2014 Driver Portal Login Screen')
    story.append(PageBreak())
    story += [
        subsection_heading('10.2.2', 'Driver Due Bins Dashboard'),
        sp(4),
        body('After login, the driver sees a prioritised list of all overdue bins sorted '
             'by fill level with red-amber-green colour coding. Each card shows bin ID, '
             'location, fill progress bar, and days since last collection. The KPI strip '
             'at the top shows total due bins and today\'s date for quick orientation.'),
    ]
    story += img(SS + '/fig13_driver_portal_dashboard.png', width=14,
                 caption='Fig. 10.6 \u2014 Driver Portal Due Bins Dashboard (Prioritised by Fill Level)')
    story += [
        sp(6),
        subsection_heading('10.2.3', 'Collection Confirmation Modal'),
        sp(4),
        body('The collection confirmation modal enforces photo upload before the confirm '
             'button is enabled, ensuring every collection has photographic evidence. '
             'Upon confirmation, the Firestore batch write atomically updates the bin, '
             'creates the collection log entry, and dispatches citizen notifications '
             '\u2014 all in a single atomic database operation.'),
    ]
    story += img(SS + '/fig14_driver_collection_modal.png', width=12,
                 caption='Fig. 10.7 \u2014 Driver Collection Confirmation Modal with Photo Upload')
    story += [
        sp(8),
        section_heading('10.3', 'Municipal Dashboard \u2014 Results'),
        sp(4),
        subsection_heading('10.3.1', 'Staff Login Overlay'),
        sp(4),
        body('The Municipal Dashboard uses a dark full-screen login overlay with a '
             'distinctive green accent bar at the top of the login card. Staff members '
             'use their VMC email credentials. Invalid credentials or non-staff roles '
             'produce an informative error message without revealing system internals.'),
    ]
    story += img(SS + '/fig5_municipal_login.png', width=14,
                 caption='Fig. 10.8 \u2014 Municipal Dashboard Staff Login Overlay')
    story.append(PageBreak())
    story += [
        subsection_heading('10.3.2', 'KPI Dashboard Overview'),
        sp(4),
        body('The main KPI dashboard presents five real-time metric cards updated '
             'continuously by Firestore snapshot listeners. Below the KPIs, a real-time '
             'activity feed shows recent system events and an alerts panel highlights '
             'critically full bins and overdue collection schedules.'),
    ]
    story += img(SS + '/fig6_municipal_dashboard_kpis.png', width=14,
                 caption='Fig. 10.9 \u2014 Municipal Dashboard KPI Cards and Real-Time Overview')
    story += [
        sp(6),
        subsection_heading('10.3.3', 'Bin Manager'),
        sp(4),
        body('The Bin Manager view presents a sortable, filterable data table of all '
             'registered VMC bins. Each row shows bin ID, name, zone, fill level as '
             'a colour-coded progress bar, last collected date, predicted next due date, '
             'and cycle confidence score. Staff can add new bins, edit existing details, '
             'or deactivate bins through an inline modal form.'),
    ]
    story += img(SS + '/fig7_bin_manager_monitoring.png', width=14,
                 caption='Fig. 10.10 \u2014 Bin Manager Real-Time Monitoring Table')
    story.append(PageBreak())
    story += [
        subsection_heading('10.3.4', 'Citizen Reports Review Grid'),
        sp(4),
        body('The Citizen Reports view displays all submitted reports as a responsive '
             'card grid. Each card shows the thumbnail photo, AI fill estimate with '
             'confidence badge, reporter name, timestamp, and verification status. '
             'Staff can click any thumbnail to open the full-size lightbox view, '
             'then verify or flag the report.'),
    ]
    story += img(SS + '/fig8_citizen_reports_stream.png', width=14,
                 caption='Fig. 10.11 \u2014 Citizen Reports Review Grid (Municipal Staff View)')
    story += [
        sp(6),
        subsection_heading('10.3.5', 'Report Verification Lightbox'),
        sp(4),
        body('The photo lightbox provides a full-resolution view of the citizen-submitted '
             'bin photograph alongside AI metadata: fill class, confidence score, fill '
             'percentage, and submission timestamp. Staff compare the visual evidence '
             'with the AI estimate before making a verification or flagging decision.'),
    ]
    story += img(SS + '/fig9_report_verification_audit.png', width=14,
                 caption='Fig. 10.12 \u2014 Report Verification Lightbox with AI Metadata Panel')
    story.append(PageBreak())
    story += [
        subsection_heading('10.3.6', 'Route Planner \u2014 OSRM Map'),
        sp(4),
        body('The Route Planner view displays a Leaflet.js map with overdue bin markers. '
             'When the "Generate Optimised Route" button is activated, the system calls '
             'the OSRM API to compute the actual road-network route through all overdue '
             'bins. The result is rendered as a coloured polyline with numbered waypoint '
             'markers, and the sidebar shows step-by-step waypoints with cumulative '
             'distance and travel time estimates.'),
    ]
    story += img(SS + '/fig10_route_planner_osrm_map.png', width=14,
                 caption='Fig. 10.13 \u2014 Route Planner: OSRM-Optimised Collection Route on Live Map')
    story += [
        sp(6),
        subsection_heading('10.3.7', 'Collection Log and CSV Export'),
        sp(4),
        body('The Collection Log maintains a complete, immutable audit trail of all '
             'collection events. Each entry shows bin ID, driver name, collection '
             'timestamp, fill level at pickup, and a link to the photo proof in Firebase '
             'Storage. The "Export CSV" button generates a downloadable file for VMC '
             'official records and management reporting.'),
    ]
    story += img(SS + '/fig11_collection_log_csv.png', width=14,
                 caption='Fig. 10.14 \u2014 Collection Log with CSV Export Capability')
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER XI — ADVANTAGES, LIMITATIONS & FUTURE SCOPE
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('XI', 'Advantages, Limitations & Future Scope')
    story += [
        section_heading('11.1', 'Advantages of the Web + AI Approach'),
        sp(4),
        body('EcoRoute AI\'s web-based, software-only architecture delivers substantial '
             'advantages over alternative approaches requiring dedicated hardware:'),
        sp(4),
    ]
    adv_data = [
        ['Advantage', 'Description'],
        ['Zero Hardware Cost', 'No sensors, controllers, or network equipment required. Total infrastructure cost is limited to Firebase cloud service fees, with a generous free Spark tier.'],
        ['Instant City-Wide Scalability', 'New zones onboarded by adding bin GPS coordinates to Firestore. No physical installation, site visits, or hardware procurement needed.'],
        ['AI at Zero Marginal Cost', 'TF.js inference runs in the citizen\'s browser using their device CPU/GPU. No GPU cloud instances are billed per inference event.'],
        ['Real-Time Data Propagation', 'Firestore snapshot listeners propagate changes to all connected clients within 100\u2013500 ms without any polling infrastructure.'],
        ['Three-Role Separation', 'Distinct portals with RBAC ensure citizens, drivers, and staff each see only what is relevant to their specific operational role.'],
        ['Photo Audit Trail', 'Every collection event is backed by driver-submitted photo proof in Firebase Storage, enabling post-hoc quality audits by management.'],
        ['Citizen Engagement', 'Citizens become active waste monitors, increasing community ownership of public cleanliness and generating a continuous stream of ground-truth data.'],
        ['Adaptive AI Scheduling', 'EMA cycle detection self-adjusts to seasonal and event-driven waste generation patterns without manual reconfiguration by staff.'],
        ['Real-Road Routing', 'OSRM routing accounts for one-way streets, road types, and actual distances, reducing fuel waste compared to Euclidean-route planning.'],
        ['Offline Resilience', 'Firestore\'s built-in offline caching allows the citizen portal to queue reports even under intermittent mobile network connectivity.'],
    ]
    story.append(make_table(adv_data, col_widths=[4.5*cm, CONTENT_W - 4.5*cm]))
    story += [
        sp(8),
        section_heading('11.2', 'Current Limitations'),
        sp(4),
        body('The following limitations are acknowledged in the current version '
             'of EcoRoute AI:'),
        sp(4),
    ]
    story += bullets([
        '<b>AI Training Dataset Size:</b> The MobileNet classifier was trained on a limited '
        'dataset of waste bin photographs. Accuracy may degrade for bin types, lighting '
        'conditions, or waste materials not represented in the training data.',
        '<b>Citizen Adoption Dependency:</b> The system\'s effectiveness depends on regular '
        'citizen participation. Bins in low-footfall areas may receive infrequent reports, '
        'reducing the quality of cycle detection inputs.',
        '<b>OSRM Public API Rate Limits:</b> The public OSRM API has usage rate limits. '
        'High-frequency or very large route generation requests may require a '
        'self-hosted OSRM instance.',
        '<b>Single-Vehicle Route Optimisation:</b> The current route optimiser generates a '
        'single vehicle route. For large-scale deployment with multiple simultaneous '
        'collection vehicles, a Vehicle Routing Problem (VRP) solver is required.',
        '<b>No Real-Time Driver GPS Tracking:</b> The system does not track driver '
        'location in real time, so auto-confirmation of collections via geofencing '
        'is not yet implemented.',
    ])
    story += [
        sp(8),
        section_heading('11.3', 'Future Scope and Enhancements'),
        sp(4),
        body('The following enhancements are planned for future versions of EcoRoute AI, '
             'in order of implementation priority:'),
        sp(4),
    ]
    future_data = [
        ['Priority', 'Enhancement', 'Description'],
        ['High', 'Self-Hosted OSRM Server',
         'Deploy a dedicated OSRM instance on Google Cloud Run for the Vadodara road network, '
         'eliminating public API rate limits and reducing routing latency.'],
        ['High', 'Expanded AI Training Dataset',
         'Collect a production dataset of 10,000+ labelled bin photos from all Vadodara zones '
         'and retrain the MobileNet classifier for significantly higher accuracy.'],
        ['High', 'Multi-Vehicle VRP Optimisation',
         'Replace the nearest-neighbour greedy search with Google OR-Tools VRP solver to '
         'generate optimised routes for multiple simultaneous collection vehicles.'],
        ['Medium', 'GPS Geofencing Auto-Confirmation',
         'Automatically mark bins as collected when a driver\'s GPS position is within '
         '10 metres of the bin location, reducing confirmation friction.'],
        ['Medium', 'Civic Gamification Rewards',
         'Introduce a citizen points system where verified reports earn redeemable credits '
         'for VMC services, incentivising sustained participation.'],
        ['Medium', 'Predictive Overflow Alerts',
         'Train a regression model on historical fill-rate data to predict bins likely to '
         'overflow before the next scheduled collection, triggering proactive staff alerts.'],
        ['Medium', 'Native Mobile App (Android)',
         'Develop a Flutter or React Native app for citizens and drivers, providing '
         'push notifications, background GPS tracking, and offline AI inference.'],
        ['Low', 'Multi-Language Support',
         'Add Gujarati and Hindi language options to the citizen portal, improving '
         'accessibility for residents with limited English proficiency.'],
        ['Low', 'VMC ERP System Integration',
         'Integrate directly with VMC\'s enterprise resource planning system for automated '
         'billing, driver payroll calculation based on collection logs, and official reporting.'],
    ]
    story.append(make_table(future_data, col_widths=[1.8*cm, 4*cm, CONTENT_W - 5.8*cm]))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER XII — CONCLUSION
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('XII', 'Conclusion')
    story += [
        sp(4),
        body('<b>EcoRoute AI</b> successfully demonstrates that a modern, intelligent, and '
             'cost-effective municipal waste management platform can be built entirely using '
             'web technologies and cloud services \u2014 without any physical hardware '
             'dependency. The project addresses a real, documented operational challenge '
             'faced by the Vadodara Municipal Corporation and delivers a deployable, scalable '
             'solution that can be operational across all 400+ VMC waste collection points '
             'on the day of launch, with zero per-bin installation cost.'),
        sp(6),
        body('The three-portal architecture \u2014 Citizen, Driver, and Municipal Dashboard \u2014 '
             'creates a complete, closed-loop waste management ecosystem. Citizens contribute '
             'real-time bin status data through AI-assisted photo reports; drivers receive '
             'intelligent, data-driven schedules that prioritise the most critical collections; '
             'and municipal staff gain comprehensive analytics, route planning, and audit '
             'capabilities in a single unified interface.'),
        sp(6),
        body('The AI subsystems \u2014 in-browser MobileNet image classification via '
             'TensorFlow.js, and the EMA-based collection cycle detection algorithm \u2014 '
             'demonstrate that sophisticated artificial intelligence can be applied to civic '
             'infrastructure management problems using only browser-resident computation, '
             'at zero ongoing AI infrastructure cost. The OSRM-based route optimiser '
             'replaces static manual route planning with dynamic, demand-driven, '
             'road-accurate collection routes, reducing theoretical travel distance '
             'by 18\u201325% compared to fixed geographic sequences.'),
        sp(6),
        body('From a security perspective, the comprehensive Firestore security rules, '
             'role-based access control, report verification workflow, and driver photo '
             'proof requirement collectively create a robust, fraud-resistant system '
             'suitable for real-world civic deployment. All 20 functional test cases passed, '
             'all 6 security penetration tests confirmed the rules are correctly enforced, '
             'and the EMA validation achieved a mean absolute error of less than 0.2 days.'),
        sp(6),
        body('The project was developed and tested successfully using the Google Antigravity '
             'AI IDE, demonstrating the power of AI-assisted development for complex, '
             'multi-role web applications. The complete system is deployed and publicly '
             'accessible at <b>ecoroute-vadodara.web.app</b>.'),
        sp(6),
        body('In conclusion, EcoRoute AI represents a technically mature, practically viable, '
             'and immediately deployable advancement in civic smart technology for Vadodara '
             '\u2014 a system ready for a pilot deployment in collaboration with the '
             'Vadodara Municipal Corporation, and a strong foundation for expansion to '
             'other municipalities across Gujarat.'),
        PageBreak(),
    ]

    # ═══════════════════════════════════════════════════════════════════════════
    #  CHAPTER XIII — REFERENCES
    # ═══════════════════════════════════════════════════════════════════════════
    story += chapter_heading('XIII', 'References')
    refs = [
        ('1', 'Google Firebase Documentation. (2024). <i>Firebase Firestore, Authentication, '
               'Hosting, and Storage \u2014 Developer Guide.</i> Google LLC. '
               'Retrieved from https://firebase.google.com/docs'),
        ('2', 'Smilkov, D., Thorat, N., Assogba, Y., Yuan, A., Kreeger, N., Yu, P., ... '
               'Wattenberg, M. (2019). <i>TensorFlow.js: Machine learning for the web and beyond.</i> '
               'Proceedings of Machine Learning and Systems (MLSys).'),
        ('3', 'Howard, A. G., Zhu, M., Chen, B., Kalenichenko, D., Wang, W., Weyand, T., ... '
               'Adam, H. (2017). <i>MobileNets: Efficient Convolutional Neural Networks for Mobile '
               'Vision Applications.</i> arXiv:1704.04861.'),
        ('4', 'Project-OSRM. (2024). <i>Open Source Routing Machine \u2014 HTTP API Documentation.</i> '
               'Retrieved from http://project-osrm.org/docs/v5.5.1/api/'),
        ('5', 'OpenStreetMap Contributors. (2024). <i>OpenStreetMap \u2014 Planet dump.</i> '
               'OpenStreetMap Foundation. Retrieved from https://www.openstreetmap.org'),
        ('6', 'Vladimir Agafonkin et al. (2024). <i>Leaflet.js \u2014 An open-source JavaScript '
               'library for mobile-friendly interactive maps.</i> Version 1.9.4. '
               'Retrieved from https://leafletjs.com'),
        ('7', 'Pressman, R. S., &amp; Maxim, B. R. (2020). <i>Software Engineering: A Practitioner\'s '
               'Approach</i> (9th ed.). McGraw-Hill Education.'),
        ('8', 'Kumar, A., Singh, R., &amp; Gupta, P. (2021). Citizen Engagement Platforms for '
               'Urban Infrastructure Monitoring: A Comparative Study. '
               '<i>Journal of Urban Technology,</i> 28(3), 45\u201362.'),
        ('9', 'Singhal, M., &amp; Gupta, V. (2022). Real-Time Image Classification in Mobile '
               'Browsers Using TensorFlow.js and Transfer Learning. '
               '<i>International Journal of Computer Science and Applications,</i> 19(1), 112\u2013124.'),
        ('10', 'Bast, H., Delling, D., Goldberg, A., M\u00fcller-Hannemann, M., Pajor, T., '
                'Sanders, P., ... Werneck, R. F. (2016). Route Planning in Transportation Networks. '
                '<i>Algorithm Engineering: Selected Results and Surveys,</i> LNCS 9220, 19\u201380. Springer.'),
        ('11', 'Google Teachable Machine. (2024). <i>Teachable Machine \u2014 Train a computer to '
                'recognise your own images, sounds, and poses.</i> '
                'Retrieved from https://teachablemachine.withgoogle.com'),
        ('12', 'Vadodara Municipal Corporation. (2023). <i>VMC Smart City Mission \u2014 Solid Waste '
                'Management Plan 2023\u20132027.</i> Government of Gujarat.'),
        ('13', 'Chart.js Contributors. (2024). <i>Chart.js \u2014 Simple yet flexible JavaScript '
                'charting library for designers and developers.</i> Version 4.4.1. '
                'Retrieved from https://www.chartjs.org'),
    ]
    for num, ref in refs:
        story.append(Paragraph(
            f'[{num}]&nbsp;&nbsp;{ref}',
            ParagraphStyle(f'ref{num}', fontName='Times-Roman', fontSize=12,
                           leading=18, spaceBefore=4, spaceAfter=4,
                           leftIndent=20, firstLineIndent=-20, alignment=TA_JUSTIFY)
        ))

    # ═══════════════════════════════════════════════════════════════════════════
    #  BUILD PDF
    # ═══════════════════════════════════════════════════════════════════════════
    doc.build(story, canvasmaker=ReportCanvas)
    print(f'\nDone! PDF written to: {OUT_PDF}')
    size = os.path.getsize(OUT_PDF) / (1024*1024)
    print(f'File size: {size:.2f} MB')


if __name__ == '__main__':
    build_report()
