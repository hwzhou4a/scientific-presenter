"""Local, single-figure conversion. Read references/fidelity.md before use."""
import argparse
import json
import re
import shutil
import subprocess
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

import pymupdf as mu
from PIL import Image, ImageChops
from pptx import Presentation
from pptx.dml.color import RGBColor
from text_blocks import read_lines, blocks, write_block
from pptx.util import Pt


def require(ok, why):
    if not ok:
        raise ValueError(why)


def recover_png(src, plan):
    """Use verified clean artwork and measured baselines. No automatic erasure."""
    cfg = json.loads(plan.read_text(encoding='utf8'))
    clean = plan.parent / cfg['art']
    with Image.open(src) as a, Image.open(clean) as b:
        require(a.size == b.size, 'Art and source pixel sizes differ')
        if 'A' in a.getbands() or 'A' in b.getbands():
            diff = ImageChops.difference(a.convert('RGBA'), b.convert('RGBA'))
            diff = ImageChops.lighter(diff.convert('RGB'), diff.getchannel('A').convert('RGB'))
        else:
            diff = ImageChops.difference(a.convert('RGB'), b.convert('RGB'))
        width, height = a.size
    require(float(cfg['dpi'])>0, 'Source DPI must be positive')
    scale = 72 / float(cfg['dpi'])
    doc = mu.open()
    p = doc.new_page(width=width*scale, height=height*scale)
    p.insert_image(p.rect, filename=str(clean))
    for i, label in enumerate(cfg['labels']):
        box = tuple(label['box'])
        require(diff.crop(box).getbbox(), 'Missing source difference in label '+str(i))
        diff.paste((0,0,0), box)
        font = label.get('font','helv')
        file = label.get('file')
        fontfile = str(plan.parent/file) if file else None
        if file:
            font = 'Font'+str(i)
        face = mu.Font(fontname=None if file else font,fontfile=fontfile)
        require(all(face.has_glyph(ord(c),fallback=False) for c in label['text']),
                'Missing glyph. Specify a compatible font file.')
        p.insert_text(tuple(x*scale for x in label['baseline']),label['text'],
                      fontsize=label['size']*scale, fontname=font,fontfile=fontfile,
                      color=mu.sRGB_to_pdf(int(label['color'].lstrip('#'),16)),
                      rotate=label.get('rotation',0))
    require(cfg['labels'] and diff.getbbox() is None, 'Unexplained artwork changes outside label boxes')
    print('Reconstruction from supplied labels. Check every glyph and the fixed artwork.')
    return doc


def read_svg(src):
    """Use measured SVG anchors for the plotting helper's DejaVu labels."""
    from lxml import etree as et
    root=et.parse(str(src),et.XMLParser(resolve_entities=False,no_network=True))
    labels=root.findall('.//{*}text')
    def fallback():
        print('Generic SVG renderer. Review fonts, CSS, dimensions and clipping for substitutions.')
        return mu.open('pdf',mu.open(src).convert_to_pdf())
    if not labels or not root.findall('.//{*}g[@id="figure_1"]'):
        return fallback()
    records=[]
    for node in labels:
        style=dict(x.strip().split(': ',1) for x in node.get('style','').split(';') if ': ' in x)
        if (style.get('font-family')!="'DejaVu Sans'" or len(node) or not node.text
                or any('transform' in g.attrib for g in node.iterancestors())
                or not style.get('font-size','').endswith('px')
                or not re.fullmatch('#[0-9a-fA-F]{6}',style.get('fill','#000000'))
                or set(style)-{'fill','font-size','font-weight','font-family','text-anchor'}):
            return fallback()
        transform=node.get('transform','')
        if transform.startswith('translate(') and 'x' not in node.attrib:
            x,y=map(float,transform[10:-1].split())
            rotation=0
        elif transform.startswith(('rotate(-0 ','rotate(-90 ')):
            x,y=float(node.get('x')),float(node.get('y'))
            rotation=90 if transform.startswith('rotate(-90 ') else 0
        else:
            return fallback()
        records.append((node.text,x,y,rotation,style))
    try:
        from matplotlib.font_manager import findfont
    except ImportError:
        return fallback()
    for node in labels:
        node.getparent().remove(node)
    art=mu.open('svg',et.tostring(root))
    doc=mu.open('pdf',art.convert_to_pdf())
    p=doc[0]
    for text,x,y,rotation,style in records:
        bold=style.get('font-weight') in ('bold','700')
        font=str(findfont('DejaVu Sans:bold' if bold else 'DejaVu Sans'))
        size=float(style['font-size'][:-2])
        offset={'start':0,'middle':.5,'end':1}[style.get('text-anchor','start')]
        shift=mu.Font(fontfile=font).text_length(text,fontsize=size)*offset
        anchor=(x,y+shift) if rotation else (x-shift,y)
        p.insert_text(anchor,text,fontsize=size,fontname='DVbold' if bold else 'DV',
                      fontfile=font,rotate=rotation,
                      color=mu.sRGB_to_pdf(int(style.get('fill','#000000')[1:],16)))
    doc.subset_fonts()
    return doc


def open_source(a, folder):
    src = a.source.resolve()
    kind = src.suffix.lower()
    if kind == '.png':
        require(a.labels, 'PNG needs a verified --labels plan or matching --spec. Never guess hidden content.')
        return recover_png(src,a.labels)
    if kind == '.pptx':
        office = shutil.which('soffice') or shutil.which('libreoffice')
        require(office, 'Export the presentation locally to PDF or install LibreOffice.')
        subprocess.run([office,'-env:UserInstallation='+(folder/'profile').as_uri(),
                        '--headless','--convert-to','pdf:impress_pdf_Export:{"UseLosslessCompression":{"type":"boolean","value":"true"},"ReduceImageResolution":{"type":"boolean","value":"false"}}','--outdir',str(folder),str(src)],
                       check=True,timeout=120)
        src = folder/(src.stem+'.pdf')
    elif kind == '.svg':
        return read_svg(src)
    else:
        require(kind=='.pdf','Expected PPTX, PDF, SVG or PNG')
    return mu.open(src)


def simple_paths(page):
    # Conservative native-shape route for ordinary solid lines, bars and circles.
    if page.get_images() or any(x[0] in ('fill-image','fill-shade') for x in page.get_bboxlog()):
        return None
    paths = page.get_drawings()
    for d in paths:
        if (d.get('dashes') not in (None,'[] 0') or d.get('fill_opacity') not in (None,1)
                or d.get('stroke_opacity') not in (None,1) or not d['items']
                or any(len(d[k])!=3 for k in ('fill','color') if d.get(k))
                or any(t[0] not in ('l','c','re') for t in d['items'])
                or len(d['items'])>1 and any(t[0]=='re' for t in d['items'])):
            return None
        if any(abs(t[1]-prev[-1])>.001 for prev,t in zip(d['items'],d['items'][1:])):
            return None
        if any(abs(x-y)>.01 for x,y in zip(d['rect'], d.get('scissor',page.rect) & d['rect'])) and not d['rect'].is_empty:
            return None
    return paths


def add_path(slide,d):
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.oxml.xmlchemy import OxmlElement
    from pptx.oxml.ns import qn
    r = d['rect']
    w,h = max(1,Pt(r.width)),max(1,Pt(r.height))
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,Pt(r.x0),Pt(r.y0),w,h)
    el = shape._element
    el.remove(el.find(qn('p:style')))
    if d['items'][0][0]!='re':
        def child(parent,tag,**attrs):
            node = OxmlElement('a:'+tag)
            for k,v in attrs.items():
                node.set(k,str(v))
            parent.append(node)
            return node
        geo = OxmlElement('a:custGeom')
        el.spPr.replace(el.spPr.prstGeom,geo)
        for name in ('avLst','gdLst','ahLst','cxnLst'):
            child(geo,name)
        child(geo,'rect',l='l',t='t',r='r',b='b')
        path = child(child(geo,'pathLst'),'path',w=w,h=h)
        def point(parent,p):
            child(parent,'pt',x=Pt(p.x-r.x0),y=Pt(p.y-r.y0))
        point(child(path,'moveTo'),d['items'][0][1])
        for item in d['items']:
            segment = child(path,'lnTo' if item[0]=='l' else 'cubicBezTo')
            for pt in item[2:]:
                point(segment,pt)
        if d.get('closePath'):
            child(path,'close')
    for key,fill in [('fill',shape.fill),('color',shape.line.fill)]:
        if d.get(key) is None or (key=='color' and not d.get('width')):
            fill.background()
        else:
            fill.solid()
            fill.fore_color.rgb = RGBColor(*(round(x*255) for x in d[key]))
    if d.get('width'):
        shape.line.width=Pt(d['width'])


def powerpoint(p, dest, dpi, fixed, legend_top=None):
    deck = Presentation()
    deck.slide_width,deck.slide_height=Pt(p.rect.width),Pt(p.rect.height)
    slide = deck.slides.add_slide(deck.slide_layouts[6])
    labels = list(read_lines(p))
    require(labels,'No live labels. Reconstruct the rendered page using verified labels.')
    paths = None if fixed else simple_paths(p)
    if paths is not None:
        for d in paths:
            add_path(slide,d)
        print(len(paths),'native paths. Review clipping and stacking. Retry --fixed-art for complex marks.')
    else:
        copy = mu.open()
        copy.insert_pdf(p.parent,from_page=p.number,to_page=p.number,annots=False)
        art = copy[0]
        art.add_redact_annot(art.rect,fill=False,cross_out=False)
        art.apply_redactions(images=0,graphics=0,text=0)
        require(not art.get_text().strip(),'Residual text after separation')
        png = art.get_pixmap(dpi=dpi).tobytes('png')
        slide.shapes.add_picture(BytesIO(png),0,0,deck.slide_width,deck.slide_height)
        print('Fixed artwork layer. Verify no outlined or baked labels remain.')
    expected=[write_block(slide,group,legend) for group,legend in blocks(labels,p.rect.height,legend_top)]
    deck.core_properties.author=deck.core_properties.comments=''
    deck.save(str(dest))
    require([x.text for x in Presentation(str(dest)).slides[0].shapes if x.has_text_frame and x.text]
            ==expected, 'Text mismatch on reopening')
    print(len(expected),'native text objects. Review font substitution, panel grouping and layout.')


def main(a):
    kind=a.source.suffix.lower().lstrip('.')
    require(not a.labels or kind=='png','Use --labels on PNG only')
    require(not a.only or a.spec,'--only requires --spec')
    targets=set(a.formats or ['pdf','pptx','svg'])-{kind}
    require(targets,'Select a different target format')
    paths={k:Path(str(a.stem)+'.'+k) for k in targets}
    require(not any(p.exists() for p in paths.values()),'Use a fresh output stem')
    require(72<=a.dpi<=1200,'Choose 72–1200 dpi')
    a.stem.parent.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)
        if a.spec:
            from figure import render
            require(kind=='png','Use --spec for a matching grouped-plot PNG')
            spec=json.loads(a.spec.read_text(encoding='utf8'))
            render(spec,folder/'proof',a.only,formats=targets|{'png'})
            with Image.open(a.source) as src, Image.open(folder/'proof.png') as proof:
                require(src.size==proof.size and not ImageChops.difference(
                    src.convert('RGBA'),proof.convert('RGBA')).getbbox(alpha_only=False),
                    'Spec does not reproduce source pixels. Check data, dimensions, DPI and styling.')
            for k,path in paths.items():
                shutil.copyfile(folder/('proof.'+k),path)
            print('Verified identical PNG pixels before re-export. Check each target renderer separately.')
            return
        doc=open_source(a,folder)
        require(len(doc)==1 or a.page is not None,'Choose one rendered page with --page N')
        index=0 if a.page is None else a.page-1
        require(0<=index<len(doc),'Page outside source')
        p=doc[index]
        if p.rotation:
            p.remove_rotation()
        if 'png' in targets:
            p.get_pixmap(dpi=a.dpi,alpha=a.transparent).save(paths['png'])
        if 'pdf' in targets:
            one=mu.open()
            one.insert_pdf(doc,from_page=index,to_page=index)
            one.save(paths['pdf'],garbage=4,deflate=True)
        if 'svg' in targets:
            svg=p.get_svg_image(text_as_path=False)
            # MuPDF emits unitless physical dimensions. Retain page points.
            svg=re.sub(r'(width|height)="([0-9.]+)"',r'\1="\2pt"',svg,count=2)
            paths['svg'].write_text(svg,encoding='utf8')
        if not p.get_text().strip():
            print('No live text detected. Vector/raster facsimiles only.')
        if 'pptx' in targets:
            powerpoint(p,paths['pptx'],a.dpi,a.fixed_art,getattr(a,'legend_top',None))
        print('Check full-page overlay and reopened labels before delivery.')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source',type=Path)
    cli.add_argument('stem',type=Path)
    cli.add_argument('--formats',nargs='+',choices=['pptx','svg','pdf','png'])
    cli.add_argument('--page',type=int)
    cli.add_argument('--dpi',type=int,default=600)
    cli.add_argument('--transparent',action='store_true')
    cap=cli.add_mutually_exclusive_group()
    cap.add_argument('--legend-top',type=float,help='First caption baseline or slightly above, in points from page top')
    cap.add_argument('--separate',dest='legend_top',action='store_const',const=float('inf'),help='Disable caption detection')
    cli.add_argument('--fixed-art',action='store_true')
    source=cli.add_mutually_exclusive_group()
    source.add_argument('--labels',type=Path)
    source.add_argument('--spec',type=Path)
    cli.add_argument('--only',type=int)
    try:
        main(cli.parse_args())
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        cli.error(str(exc))
