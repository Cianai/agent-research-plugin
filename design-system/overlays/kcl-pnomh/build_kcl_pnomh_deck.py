#!/usr/bin/env python3
"""Builds and verifies a KCL IoPPN PNoMH 5-section APA-7 .pptx scaffold with automated OOXML AABB overlap checking."""
from __future__ import annotations
import json, pathlib, sys, zipfile
import xml.etree.ElementTree as ET
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

HERE = pathlib.Path(__file__).resolve().parent
FULL_BADGE = HERE / "kcl-pnomh-title-full.png"
WM_BADGE = HERE / "kcl-pnomh-content-watermark.png"

WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SUBTLE = RGBColor(0xF8, 0xF9, 0xFA)
INK = RGBColor(0x12, 0x13, 0x17)
CHARCOAL = RGBColor(0x3C, 0x40, 0x43)
MUTED = RGBColor(0x5F, 0x63, 0x68)
RULE = RGBColor(0xDA, 0xDC, 0xE0)
COBALT_BG, COBALT = RGBColor(0xE8, 0xF0, 0xFE), RGBColor(0x1A, 0x73, 0xE8)
EMERALD_BG, EMERALD = RGBColor(0xE6, 0xF4, 0xEA), RGBColor(0x18, 0x80, 0x38)
CORAL_BG, CORAL = RGBColor(0xFC, 0xE8, 0xE6), RGBColor(0xC5, 0x22, 0x1F)


def apply_apa_hanging_indent(paragraph, indent_emu: int = 342900) -> None:
    pPr = paragraph._p.get_or_add_pPr()
    pPr.set("marL", str(indent_emu))
    pPr.set("indent", str(-indent_emu))


def build_reference_deck(out_pptx: pathlib.Path, diag_png: pathlib.Path, plot_png: pathlib.Path, apa_refs: list[str]) -> dict:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    def new_slide(headline: str, size_pt: int = 20):
        s = prs.slides.add_slide(blank)
        bg = s.background.fill
        bg.solid()
        bg.fore_color.rgb = WHITE
        tb = s.shapes.add_textbox(Inches(0.60), Inches(0.40), Inches(11.80), Inches(0.92))
        tb.text_frame.word_wrap = True
        p = tb.text_frame.paragraphs[0]
        p.text = headline
        p.font.name = "DM Sans"
        p.font.size = Pt(size_pt)
        p.font.bold = True
        p.font.color.rgb = INK
        return s

    def add_content_footer_with_kcl_watermark(s, caption_text: str, apa_cite: str):
        # Shortened footer zone: x in [0.60, 11.20] -> guaranteed >=0.28 in gap before badge at x=11.483!
        rule = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.60), Inches(6.78), Inches(10.60), Inches(0.012))
        rule.fill.solid(); rule.fill.fore_color.rgb = RULE; rule.line.fill.background()
        cb = s.shapes.add_textbox(Inches(0.60), Inches(6.84), Inches(8.35), Inches(0.48))
        cb.text_frame.word_wrap = True
        cp = cb.text_frame.paragraphs[0]
        cp.text = caption_text
        cp.font.name = "DM Sans"; cp.font.size = Pt(9.5); cp.font.color.rgb = MUTED
        rb = s.shapes.add_textbox(Inches(9.05), Inches(6.84), Inches(2.15), Inches(0.48))
        rp = rb.text_frame.paragraphs[0]
        rp.text = apa_cite
        rp.font.name = "DM Mono"; rp.font.size = Pt(9.0); rp.font.color.rgb = CHARCOAL
        # Flush bottom-right KCL PNoMH 55% watermark (aspect 2.813 -> 1.85 x 0.658 in)
        s.shapes.add_picture(str(WM_BADGE), Inches(13.333 - 1.85), Inches(7.5 - 0.658), width=Inches(1.85))

    # 1. Slide 1: Cover Sheet Slot
    s1 = new_slide("Coursework Cover Sheet")
    slot = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.60), Inches(1.45), Inches(12.133), Inches(5.45))
    slot.fill.solid(); slot.fill.fore_color.rgb = SUBTLE
    slot.line.color.rgb = RULE; slot.line.width = Pt(1.0)
    stf = slot.text_frame; stf.word_wrap = True; stf.margin_left = Inches(0.4); stf.margin_top = Inches(2.3)
    sp = stf.paragraphs[0]; sp.text = "[Insert Screenshot of Completed KCL Coursework Cover Sheet Here]"
    sp.font.name = "DM Sans"; sp.font.size = Pt(15); sp.font.color.rgb = MUTED

    # 2. Slide 2: Lay Summary Title Slide (Full-opacity PNoMH badge flush bottom-right)
    s2 = new_slide("Teaching AI Assistants to Spot Harm Using Written Principles Instead of Human Trauma Reviewers", size_pt=25)
    sub = s2.shapes.add_textbox(Inches(0.60), Inches(1.75), Inches(10.80), Inches(1.10))
    sub.text_frame.word_wrap = True
    subp = sub.text_frame.paragraphs[0]
    subp.text = "A plain-language summary and critical appraisal of Constitutional AI (Bai et al., 2022) — examining how written rules can guide safer AI responses while noting real-world limits."
    subp.font.name = "DM Sans"; subp.font.size = Pt(14); subp.font.color.rgb = CHARCOAL
    meta = s2.shapes.add_textbox(Inches(0.60), Inches(6.65), Inches(8.50), Inches(0.50))
    mp = meta.text_frame.paragraphs[0]; mp.text = "IoPPN · MSc Psychology & Neuroscience of Mental Health · Lay Summary Coursework"
    mp.font.name = "DM Sans"; mp.font.size = Pt(10.5); mp.font.color.rgb = MUTED
    s2.shapes.add_picture(str(FULL_BADGE), Inches(13.333 - 2.05), Inches(7.5 - 0.729), width=Inches(2.05))

    # 3. Slide 3: Lay-Register Mechanism Slide (Chromeless 2K PaperBanana Schematic + Watermark)
    s3 = new_slide("How Written Principles Guide Self-Correction and Safer AI Choices in Two Steps")
    # Mount figure cleanly above y=6.68 in: width 9.10 in -> height 5.08 in (top 1.42 -> bottom 6.50 in)
    s3.shapes.add_picture(str(diag_png), Inches(2.116), Inches(1.42), width=Inches(9.10))
    add_content_footer_with_kcl_watermark(
        s3,
        "Figure 1. Step a practices rewriting unsafe drafts against a written constitution; Step b trains a judge model to prefer safer, helpful replies.",
        "(Bai et al., 2022)"
    )

    # 4. Slide 4: Lay-Register Findings Slide (Chromeless Vector/2K Plot + Watermark)
    s4 = new_slide("Repeated Self-Revision Improved Safety Ratings Without Refusing Everyday Questions")
    # Plot aspect 2758x1580 (1.7456) -> width 8.95 in -> height 5.13 in (top 1.42 -> bottom 6.55 in)
    s4.shapes.add_picture(str(plot_png), Inches(2.191), Inches(1.42), width=Inches(8.95))
    add_content_footer_with_kcl_watermark(
        s4,
        "Figure 2. Safety rating gains across self-revision rounds compared with an unguided helpful-only model (shaded bands indicate rating uncertainty).",
        "(Bai et al., 2022)"
    )

    # 5. Slide 5: Completed Quality Checklist Slot
    s5 = new_slide("Critical Appraisal: Completed Study Quality Checklist")
    qslot = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.60), Inches(1.42), Inches(12.133), Inches(5.48))
    qslot.fill.solid(); qslot.fill.fore_color.rgb = SUBTLE; qslot.line.color.rgb = RULE; qslot.line.width = Pt(1.0)
    qtf = qslot.text_frame; qtf.word_wrap = True; qtf.margin_left = Inches(0.4); qtf.margin_top = Inches(2.2)
    qp = qtf.paragraphs[0]; qp.text = "[Insert Cropped Screenshot(s) of Completed Quality Checklist — No Voiceover Required]"
    qp.font.name = "DM Sans"; qp.font.size = Pt(14); qp.font.color.rgb = MUTED

    # 6. Slide 6: Research In Context (Graduate Critical-Appraisal Register)
    s6 = new_slide("Research in Context: Strengths, Boundary Conditions, and Clinical Caution")
    cols = [
        ("Methodological Strengths", "Replaces thousands of distressing human harm-labeling tasks with transparent, auditable written principles while preserving helpfulness on benign prompts (Bai et al., 2022).", COBALT_BG, COBALT),
        ("Key Limitations", "Crowdworker preference scores do not measure clinical safety; written rules reflect their authors' cultural assumptions and can still be bypassed under adversarial framing.", CORAL_BG, CORAL),
        ("Implications for Mental Health AI", "Rule-guided AI feedback lowers baseline toxicity, but mental-health deployments still require human clinical governance and validated outcome trials.", EMERALD_BG, EMERALD),
    ]
    for i, (ct, cb_txt, fc, ec) in enumerate(cols):
        box = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.60 + i * 4.12), Inches(1.55), Inches(3.88), Inches(4.85))
        box.fill.solid(); box.fill.fore_color.rgb = fc; box.line.color.rgb = ec; box.line.width = Pt(1.25)
        tf = box.text_frame; tf.word_wrap = True; tf.margin_left = Inches(0.22); tf.margin_right = Inches(0.22); tf.margin_top = Inches(0.22)
        p0 = tf.paragraphs[0]; p0.text = ct; p0.font.name = "DM Sans"; p0.font.size = Pt(14); p0.font.bold = True; p0.font.color.rgb = INK
        p1 = tf.add_paragraph(); p1.text = "\n" + cb_txt; p1.font.name = "DM Sans"; p1.font.size = Pt(12); p1.font.color.rgb = CHARCOAL

    # 7. Slide 7: APA 7th Edition Reference List (OOXML Hanging Indents)
    s7 = new_slide("References")
    rtb = s7.shapes.add_textbox(Inches(0.60), Inches(1.45), Inches(12.133), Inches(5.40))
    rtf = rtb.text_frame; rtf.word_wrap = True
    for idx, ref in enumerate(apa_refs):
        p = rtf.paragraphs[0] if idx == 0 else rtf.add_paragraph()
        p.text = ref
        p.font.name = "DM Sans"; p.font.size = Pt(12); p.font.color.rgb = INK
        p.space_after = Pt(14)
        apply_apa_hanging_indent(p, 342900)

    prs.save(str(out_pptx))

    # Automated AABB Bounding-Box Collision Audit across EVERY slide!
    overlaps = []
    for s_idx, sl in enumerate(prs.slides, 1):
        boxes = []
        for sh in sl.shapes:
            boxes.append((sh.name, int(sh.left), int(sh.top), int(sh.left + sh.width), int(sh.top + sh.height)))
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                n1, l1, t1, r1, b1 = boxes[i]
                n2, l2, t2, r2, b2 = boxes[j]
                if l1 < r2 and r1 > l2 and t1 < b2 and b1 > t2:
                    overlaps.append({"slide": s_idx, "shape_a": n1, "shape_b": n2})

    # Verify OOXML hanging indent attributes on Slide 7
    with zipfile.ZipFile(str(out_pptx), "r") as z:
        s7_xml = z.read("ppt/slides/slide7.xml").decode()
        has_hanging = 'marL="342900"' in s7_xml and 'indent="-342900"' in s7_xml

    return {"slides": len(prs.slides), "aabb_overlaps": overlaps, "apa_hanging_indent_xml": has_hanging}


if __name__ == "__main__":
    p_out, p_diag, p_plot, refs_json = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    res = build_reference_deck(pathlib.Path(p_out), pathlib.Path(p_diag), pathlib.Path(p_plot), json.loads(refs_json))
    print(json.dumps(res))
