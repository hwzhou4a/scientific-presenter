"""Print coordinated slide, plot and workbook colors as JSON. Python 3.8+."""
import argparse
import json
import re

# Anchor, primary series, comparison series, third series, increase, decrease
PRESETS = {
    'kyoto': '00205B 305C98 876199 997023 CE4A34 00877D',
    'pku': '94070A 445E86 905C80 926B24 C6492C 007E78',
    'harvard': 'A51C30 365F80 84588A 916B32 BF492A 007D76',
    'cuhk': '72246C 714681 31698E 956D0B C34E33 007F79',
}

def rgb(h):
    return tuple(bytes.fromhex(h.lstrip('#')))

def mix(a, b, weight):
    return '#' + ''.join('%02X' % round(x*(1-weight)+y*weight)
                         for x,y in zip(rgb(a),rgb(b)))

def lum(h):
    values = [x/255 for x in rgb(h)]
    return sum(w*(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4)
               for w,x in zip((.2126,.7152,.0722), values))

def contrast(a,b):
    x,y = sorted((lum(a),lum(b)))
    return (y+.05)/(x+.05)

def outlined(color, kind="dot"):
    """Return a hex interior and a darker opaque edge for a filled mark."""
    strength = {"dot": .54, "bar": .30, "line": .36}[kind]
    channels = rgb(color)
    # Leave room for a darker edge even for an explicitly black fill.
    lift = max(0, 26 - max(channels))
    face = "#" + "".join(f"{v + lift:02X}" for v in channels)
    edge = mix(face, "000000", strength if max(channels) >= 64 else .85)
    return face, edge

def mark(h, ink):
    # Keep the original hue when possible. Darken only as much as needed on white.
    return next(c for c in (mix(h,ink,i/100) for i in range(101))
                if contrast(c,'#FFFFFF') >= 3)

def palette(name, combo=None):
    key = name.strip().lower()
    if key in PRESETS:
        anchor,primary,other,third,up,down = ['#'+s for s in PRESETS[key].split()]
    elif re.fullmatch('#?[a-f0-9]{6}',key):
        anchor = '#'+key.lstrip('#').upper()
        primary,other,third,up,down = [mix(s,anchor,.12) for s in
            ('285587','805181','865C11','CB4325','00766F')]
    else:
        raise ValueError('Choose kyoto, pku, harvard, cuhk or a six-digit hex color')
    white,black = '#FFFFFF','#000000'
    on_tab = max((white,black),key=lambda c:contrast(c,anchor))
    ink = mix('192333',anchor,.09)
    p = dict(canvas=white,tab=anchor,tab_text=on_tab,ink=ink,
             muted=mix('465463',anchor,.13),grid=mix(white,anchor,.12),
             axis=mix('56616C',anchor,.13),neutral=mix('81868C',anchor,.09),
             primary=primary,comparison=other,third=third,
             increase=up,decrease=down,fit=mix(primary,ink,.4),
             diagram_fill=mix(white,anchor,.08),diagram_stroke=primary,
             interval=mix(primary,white,.78),missing='#ECEDEF')
    if combo is not None:
        from combos import resolve
        _, raw, order = resolve(combo)
        sw = ['#'+h for h in raw.split()]
        colors = [mark(sw[i],ink) for i in order]
        if len(set(colors)) != len(colors):
            raise ValueError('Series colors coincide after contrast adjustment')
        a,b = colors[:2]
        c = colors[2] if len(colors)==3 else mark(p['neutral'],ink)
        p.update(primary=a, comparison=b, third=c, fit=mix(a,ink,.32),
                 diagram_fill=mix(sw[0],white,.55), diagram_stroke=a,
                 interval=mix(a,white,.80), peer_fill=mix(sw[order[1]],white,.65),
                 accent_fill=sw[0])
    for role in ('increase','decrease'):
        p[role+'_secondary'] = mix(p[role],white,.46)
        p[role+'_cell'] = mix(p[role],white,.84)
    return p

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('theme',nargs='?',default='kyoto')
    parser.add_argument('--combo',help='ID or fill,peer,focal[,third] in hex')
    args = parser.parse_args()
    try:
        print(json.dumps(palette(args.theme,args.combo),indent=2))
    except ValueError as exc:
        parser.error(str(exc))
