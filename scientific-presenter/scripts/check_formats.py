"""Run local export and conversion checks on synthetic observations in a temporary folder."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
import pymupdf as mu
from figure import render
from convert import main

def check(ok, reason):
    if not ok:
        raise ValueError(reason)

def labels(path):
    if path.suffix=='.pdf':
        with mu.open(path) as doc:
            return doc[0].get_text().splitlines()
    if path.suffix=='.svg':
        return [''.join(t.itertext()) for t in ET.parse(path).findall('.//{*}text')]
    return [line for s in Presentation(str(path)).slides[0].shapes if s.has_text_frame
            for line in s.text.splitlines()]

def check_legend(path,folder):
    deck=Presentation(path)
    frames=[s for s in deck.slides[0].shapes if s.name=='Figure legend']
    check(len(frames)==1,'Expected one complete legend')
    frame=frames[0]
    check('Figure 1.' in frame.text and 'performed.' in frame.text,'Incomplete legend')
    check('\v' in frame.text,'Wrapped legend lines were split into paragraphs')
    original=frame.text.splitlines()
    neighbor=[(s.left,s.top) for s in deck.slides[0].shapes if s.name!='Figure legend']
    frame.left+=Pt(2)
    frame.text_frame.paragraphs[0].runs[0].text='Changed'
    deck.save(folder/'moved.pptx')
    shapes=Presentation(folder/'moved.pptx').slides[0].shapes
    moved=next(s for s in shapes if s.name=='Figure legend')
    check(moved.left==frame.left and moved.text.startswith('Changed')
          and moved.text.splitlines()[1:]==original[1:],'Legend move/edit failed')
    check([(s.left,s.top) for s in shapes if s.name!='Figure legend']==neighbor,'Neighbor moved')


def check_scripts(folder):
    from text_blocks import line_record,write_block
    def span(text,x,y,size,flags=0):
        return dict(text=text,origin=(x,y),size=size,font='Arial',color=0,
                    flags=flags,bbox=(x,y-size,x+size*len(text)/2,y+2))
    row=line_record([span('X',20,40,10,18),span('3',25,37,7),
                     span(' + H',29,40,10),span('2',49,42,7),
                     span('O',53,40,10)],(1,0))
    deck=Presentation()
    slide=deck.slides.add_slide(deck.slide_layouts[6])
    write_block(slide,[row])
    write_block(slide,[line_record([span('A⁺ Bᵍʰ plain',10,64,10)],(1,0))])
    deck.save(folder/'scripts.pptx')
    shapes=Presentation(folder/'scripts.pptx').slides[0].shapes
    runs=shapes[0].text_frame.paragraphs[0].runs
    shifts=lambda shape:[int(r._r.get_or_add_rPr().get('baseline',0))
                         for r in shape.text_frame.paragraphs[0].runs]
    check(shifts(shapes[0])==[0,30000,0,-20000,0] and runs[0].font.bold
          and runs[0].font.italic and shapes[0].text=='X3 + H2O','Rich runs changed')
    check(shifts(shapes[1])==[0,30000,0,30000,0] and shapes[1].text=='A+ Bgh plain',
          'Unicode script conversion failed')


def run(folder, office):
    spec=Path(__file__).resolve().parents[1]/'references'/'example-figure.json'
    stem=folder/'source'
    formats=['pdf','svg','pptx','png']
    render(json.loads(spec.read_text(encoding='utf8')),stem,None,formats=formats)
    check_scripts(folder)
    check_legend(stem.with_suffix('.pptx'),folder)
    def normalized(path):
        return sorted(''.join(t.split()) for t in labels(path) if t.strip())
    expected=normalized(stem.with_suffix('.svg'))
    check('Vehicle' in expected,'No reference labels')
    for kind in formats:
        source=stem.with_suffix('.'+kind)
        if kind!='png':
            check(normalized(source)==expected,'Source label mismatch: '+kind)
        if kind=='pptx' and not office:
            print('PPTX input skipped. Use --office with LibreOffice.')
            continue
        args=argparse.Namespace(source=source,stem=folder/kind,formats=formats,
            dpi=600,only=None,page=None,labels=None,spec=spec if kind=='png' else None,
            fixed_art=False,transparent=False)
        main(args)
        for target in set(formats)-{kind}:
            path=args.stem.with_suffix('.'+target)
            if target=='pptx':
                check_legend(path,folder)
            if target=='png':
                with Image.open(path) as png:
                    check(abs(png.info['dpi'][0]-600)<1,'PNG resolution')
            else:
                check(normalized(path)==expected, f'Label mismatch in {kind} to {target}')
        print(kind,'input passed')
    # Make a real text change, move it and reopen each disposable output.
    ppt=Presentation(str(stem)+'.pptx')
    obj=next(s for s in ppt.slides[0].shapes if s.has_text_frame and s.text=='Vehicle')
    obj.left+=Pt(3)
    obj.text='Edited'
    ppt.save(str(folder/'edited.pptx'))
    check(any(s.has_text_frame and s.text=='Edited' and s.left==obj.left
              for s in Presentation(str(folder/'edited.pptx')).slides[0].shapes),'PPTX edit failed')
    svg=ET.parse(str(stem)+'.svg')
    node=next(t for t in svg.findall('.//{*}text') if t.text=='Vehicle')
    node.text='Edited'
    node.set('x',str(float(node.get('x'))+3))
    svg.write(folder/'edited.svg',encoding='utf-8')
    check('Edited' in labels(folder/'edited.svg'),'SVG edit failed')
    with mu.open(str(stem)+'.pdf') as doc:
        p=doc[0]
        rect=p.search_for('Vehicle')[0]
        p.add_redact_annot(rect,fill=False)
        p.apply_redactions(images=0,graphics=0)
        p.insert_text((rect.x0+3,rect.y1-2),'Edited',fontsize=8)
        doc.save(folder/'edited.pdf')
    check('Edited' in labels(folder/'edited.pdf') and labels(folder/'edited.pdf').count('Vehicle')==1,
          'PDF text replacement failed')
    print('PPTX/SVG edits and PDF replacement passed. Review appearance separately.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--office',action='store_true')
    with TemporaryDirectory() as tmp:
        run(Path(tmp),parser.parse_args().office)
