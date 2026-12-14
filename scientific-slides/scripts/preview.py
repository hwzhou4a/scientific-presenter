"""Render the same synthetic comparison under one anchor and several palettes."""
import argparse
from PIL import Image,ImageDraw,ImageFont
from combos import COMBOS,resolve
from palette import palette

def preview(theme, ids, output):
    base=palette(theme)
    img=Image.new('RGB',(1320,206+150*len(ids)),'white')
    d=ImageDraw.Draw(img)
    def label(x,y,txt,size,color=base['ink'],bold=False,anchor='lm'):
        for face in (['Arial Bold.ttf','DejaVuSans-Bold.ttf'] if bold else ['Arial.ttf','DejaVuSans.ttf']):
            try:
                font=ImageFont.truetype(face,size)
                break
            except OSError:
                font=None
        if font is None:
            try:font=ImageFont.load_default(size=size)
            except TypeError:font=ImageFont.load_default()
        d.text((x,y),txt,font=font,fill=color,anchor=anchor)
    tab=base['tab']
    d.rectangle((48,34,226,88),fill=tab,outline=base['axis'] if base['tab_text']=='#000000' else tab)
    label(137,61,tab,23,base['tab_text'],True,'mm')
    label(254,61,'Scientific color studies',38,bold=True)
    label(48,128,'COMBINATION',18,base['muted'],True)
    label(328,128,'REFERENCE / CUSTOM SWATCHES',18,base['muted'],True)
    label(960,128,'PLOT PREVIEW',18,base['muted'],True)
    for row,num in enumerate(ids):
        y=160+row*150
        name,raw,_=resolve(num)
        tag = '%02d'%int(num) if name!='Custom' else 'C%d'%(row+1)
        p=palette(theme,num)
        d.line((48,y,1272,y),fill='#E3E6E9',width=2)
        label(48,y+73,tag,22,base['muted'])
        label(94,y+73,name,24,bold=True)
        for i,h in enumerate(raw.split()):
            x=328+144*i
            d.rectangle((x,y+31,x+139,y+89),fill='#'+h)
            label(x+70,y+111,'#'+h,19,anchor='mm')
        for i,(role,lo,mid,hi) in enumerate([('primary',110,159,219),('comparison',15,71,130)]):
            cy=y+49+i*50
            x=1030
            col=p[role]
            label(1008,cy,'A' if not i else 'B',20,anchor='rm')
            d.line((x+lo,cy,x+hi,cy),fill=col,width=4)
            for k in (lo,hi):
                d.line((x+k,cy-8,x+k,cy+8),fill=col,width=3)
            box=(x+mid-9,cy-9,x+mid+9,cy+9)
            if i:d.rectangle(box,fill='white',outline=col,width=4)
            else:d.ellipse(box,fill=col)
    label(48,img.height-25,'Illustrative estimates only.  A = focal series.  B = comparison.  Light swatches may be darkened for small marks.',19,base['muted'])
    img.save(output)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('theme')
    parser.add_argument('output')
    parser.add_argument('ids',nargs='*',help='reference IDs or custom comma-separated swatches')
    args=parser.parse_args()
    try:preview(args.theme,args.ids or list(COMBOS),args.output)
    except ValueError as exc:parser.error(str(exc))
