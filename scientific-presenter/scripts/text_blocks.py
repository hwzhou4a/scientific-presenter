"""Reconstruct editable scientific text by reading unit, preserving inline styles."""
from itertools import groupby
import math
import re
import unicodedata
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Pt


def script_parts(text):
    """Convert explicit one-character super/subscript equivalents, never plain words."""
    def position(ch):
        decomp=unicodedata.decomposition(ch).split()
        if len(decomp)==2 and decomp[0] in ('<super>', '<sub>'):
            return 30000 if decomp[0]=='<super>' else -20000
        return 0
    for shift,chars in groupby(text,position):
        yield ''.join(chr(int(unicodedata.decomposition(c).split()[1],16))
                      if shift else c for c in chars),shift


def rich_run(paragraph,text,size,family,bold,italic,color,shift=0):
    for content,baseline in script_parts(text):
        run=paragraph.add_run()
        run.text=content
        font=run.font
        font.name=family
        font.size=Pt(size)
        font.bold=bold
        font.italic=italic
        font.color.rgb=RGBColor.from_string(color)
        if shift or baseline:
            run._r.get_or_add_rPr().set('baseline',str(shift or baseline))


def family_name(name):
    base=name.split('+')[-1].split('-')[0]
    if base in ('DejaVu Sans Book','DejaVu Sans Bold','DejaVuSans'):
        return 'DejaVu Sans'
    return {'ArialMT':'Arial','NimbusRoman':'Times New Roman'}.get(base,base)


def line_record(parts,direction):
    dx,dy=direction
    # Measure along the normal to the writing direction, including rotated axes.
    normal=lambda s: dx*s['origin'][1]-dy*s['origin'][0]
    base=max(parts,key=lambda s:(s['size']*min(5,len(s['text'].strip())),s['size']))
    runs=[]
    for s in parts:
        delta=(normal(base)-normal(s))/base['size']
        shift=0
        if s['size']<.94*base['size'] and .09<abs(delta)<.8:
            shift=round(delta*100000)
        runs.append((s['text'],base['size'] if shift else s['size'],family_name(s['font']),
                     bool(s['flags']&16),bool(s['flags']&2),'%06X'%s['color'],shift))
    return dict(runs=runs,angle=math.degrees(math.atan2(dy,dx))%360,
                size=base['size'],y=base['origin'][1],x=parts[0]['origin'][0],
                box=tuple(op(s['bbox'][i] for s in parts)
                          for i,op in enumerate((min,min,max,max))))


def read_lines(page):
    import pymupdf as mu
    for block in page.get_text('dict',flags=mu.TEXTFLAGS_DICT & ~mu.TEXT_PRESERVE_IMAGES)['blocks']:
        for line in block.get('lines',[]):
            parts=line['spans']
            if not any(s['text'].strip() for s in parts):
                continue
            # Do not join adjacent columns or a stand-alone panel letter with a statistic.
            start=0
            for i in range(1,len(parts)):
                a,b=parts[i-1],parts[i]
                if line['dir']==(1,0) and (b['bbox'][0]-a['bbox'][2]>a['size'] or
                    (i==1 and a['flags']&16 and len(a['text'].strip())==1
                     and b['text'].isspace() and abs(a['origin'][1]-parts[-1]['origin'][1])>.5)):
                    if any(s['text'].strip() for s in parts[start:i]):
                        yield line_record(parts[start:i],line['dir'])
                    start=i
            if any(s['text'].strip() for s in parts[start:]):
                yield line_record(parts[start:],line['dir'])


def blocks(lines, height, top=None):
    """Recognize a contiguous bottom caption. Explicit top is in page points."""
    horizontal=sorted((s for s in lines if not s['angle']),key=lambda s:(s['y'],s['x']))
    if top is None:
        for i,s in enumerate(horizontal[:-1]):
            text=''.join(r[0] for r in s['runs']).strip()
            tail=horizontal[i:]
            named=re.match(r'^(?:(?:main|supplementary|extended data)\s+)?(?:fig(?:ure)?\.?|legend|caption)\b',text,re.I)
            heading=(len(tail)>=3 and s['runs'][0][3] and len(text)>12
                     and any(len(t['runs'][0][0])>45 for t in tail[1:]))
            if (s['y']>.42*height and (named or heading)
                    and all(abs(t['x']-s['x'])<s['size']*1.5 for t in tail)
                    and all(.45*s['size'] < b['y']-a['y'] < 3.5*s['size']
                            for a,b in zip(tail,tail[1:]))):
                top=s['y']-.01
                break
    caption=[s for s in horizontal if top is not None and s['y']>=top]
    if any(b['y']-a['y']<.45*min(a['size'],b['size']) for a,b in zip(caption,caption[1:])):
        raise ValueError('Multiple columns in caption area. Check --legend-top or use --separate.')
    used={id(s) for s in caption}
    for s in lines:
        if id(s) not in used:
            yield [s],False
    if caption:
        yield caption,True


def write_block(slide,lines,legend=False):
    first=lines[0]
    angle=first['angle']
    left,top,right,bottom=(op(t['box'][i] for t in lines)
                           for i,op in enumerate((min,min,max,max)))
    if legend:
        width=right-left+2
        height=lines[-1]['y']-first['y']+1.2*first['size']
        x,y=left,first['y']-first['size']
    else:
        width=math.hypot(right-left,bottom-top)+2
        height=first['size']*1.18
        x,y=(left+right-width)/2,(top+bottom-height)/2
    shape=slide.shapes.add_textbox(Pt(x),Pt(y),Pt(width),Pt(height))
    shape.rotation=angle
    shape.name='Figure legend' if legend else 'Label '+str(shape.shape_id)
    tf=shape.text_frame
    tf.auto_size=MSO_AUTO_SIZE.NONE
    tf.word_wrap=False
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    tf.vertical_anchor=MSO_ANCHOR.TOP if legend else MSO_ANCHOR.MIDDLE
    # Keep typographic wraps inside their paragraph. Use the measured gap
    # before a new paragraph, independently of its internal line spacing.
    for i,line in enumerate(lines):
        gap=line['y']-lines[i-1]['y'] if i else first['size']*1.18
        continuation=(legend and i>1 and abs(line['x']-lines[i-1]['x'])<.5
                      and abs(gap-p.line_spacing.pt)<.25 and not line.get('start'))
        if continuation:
            p.add_line_break()
        else:
            p=tf.add_paragraph() if i else tf.paragraphs[0]
            p.alignment=PP_ALIGN.LEFT if legend else PP_ALIGN.CENTER
            step=gap
            if legend and i and i+1<len(lines):
                following=lines[i+1]['y']-line['y']
                if .8*line['size']<following<gap:
                    step=following
            p.space_before=Pt(max(0,gap-step))
            p.space_after=Pt(0)
            p.line_spacing=Pt(step)
            if legend:
                p._p.get_or_add_pPr().set('marL',str(Pt(max(0,line['x']-left))))
        for run in line['runs']:
            rich_run(p,*run)
    return shape.text
