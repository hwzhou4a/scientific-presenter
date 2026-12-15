"""Place native text at a measured center, with no automatic reflow."""
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from text_blocks import rich_run
from pptx.util import Pt


def add_label(slide, i, text, cx, cy, w, h, angle, size, spacing, family, bold, italic, color):
    shape = slide.shapes.add_textbox(Pt(cx-w/2), Pt(cy-h/2), Pt(w), Pt(h))
    shape.name = f'Label {i} · {text.splitlines()[0][:40]}'
    shape.rotation = angle % 360
    tf = shape.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for j,line in enumerate(text.splitlines()):
        p=tf.add_paragraph() if j else tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT if '\n' in text else PP_ALIGN.CENTER
        p.space_before = p.space_after = Pt(0)
        p.line_spacing = Pt(spacing)
        rich_run(p,line,size,family,bold,italic,color)
