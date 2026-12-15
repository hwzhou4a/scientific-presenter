"""Render one grouped plot or a two-to-four-panel figure from a JSON specification."""
import argparse
import json
import string
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from palette import palette, outlined, mix

def require(ok, message):
    if not ok:
        raise ValueError(message)

def draw(ax, panel, colors, styles, letter):
    kind = panel['kind']
    groups = panel['groups']
    require(kind in ('dot', 'bar', 'bar-dots', 'box', 'violin'), 'Unsupported plot type')
    require(1 <= len(groups) <= 6, 'Use one to six groups')
    require(panel.get('ylabel') and panel.get('title'), 'Supply title and y-axis label with units')
    for i, (label, data) in enumerate(groups.items()):
        color = styles[label]
        face, edge = outlined(matplotlib.colors.to_hex(color))
        values = np.asarray(data, dtype=float)
        require(values.ndim == 1 and values.size and np.isfinite(values).all(),
                'Provide finite individual observations for '+label)
        x = i + 1
        if kind == 'violin':
            require(len(np.unique(values)) >= 3, 'Use dots for constant or very sparse data')
            body = ax.violinplot(values, [x], widths=.76, showextrema=False, bw_method='scott')['bodies'][0]
            body.set(facecolor=color, edgecolor=color, alpha=.23, linewidth=.8)
        if kind == 'box':
            ax.boxplot(values, positions=[x], widths=.55, showfliers=False,
                       boxprops=dict(color=color), whiskerprops=dict(color=color),
                       capprops=dict(color=color), medianprops=dict(color=colors['ink']))
        if kind in ('bar', 'bar-dots'):
            # A lighter bar leaves room for individual points in the same hue.
            overlay = kind == 'bar-dots'
            tint = mix(face, "FFFFFF", .80 if overlay else .52)
            _, border = outlined(face, "bar")
            ax.bar(x, values.mean(), width=.58, facecolor=tint,
                   edgecolor=mix(face, border, .45) if overlay else border, linewidth=.65 if overlay else .75)
        if kind != 'bar':
            offsets = np.random.default_rng(923+i).uniform(-.13,.13,len(values))
            if len(values)==1:
                offsets[:] = 0
            rgba = matplotlib.colors.to_rgba(face, matplotlib.colors.to_rgba(color)[3])
            ax.scatter(x+offsets,values,s=15,facecolor=tuple(rgba),edgecolor=edge,linewidth=.6,
                       marker=['o','s','^','D','v','P'][i],zorder=3)
        if kind in ('dot','violin'):
            ax.plot([x-.21,x+.21],[np.median(values)]*2,color=colors['ink'],lw=1.2,zorder=4)
    ax.set_xticks(np.arange(1,len(groups)+1),list(groups))
    ax.set_xlim(.45,len(groups)+.55)
    ax.set_ylabel(panel['ylabel'])
    ax.set_title(panel['title'],loc='left',fontsize=9,fontweight='bold',pad=9)
    ax.tick_params(direction='out',width=.7,length=3)
    ax.spines[['top','right']].set_visible(False)
    ax.margins(y=.12)
    if kind in ('bar','bar-dots'):
        lo,hi=ax.get_ylim()
        if lo<0<hi:
            ax.axhline(0,color=colors['axis'],lw=.6)
        if all(min(g)>=0 for g in groups.values()):
            ax.set_ylim(bottom=0)
    if letter:
        ax.text(-.21,1.064,letter,transform=ax.transAxes,fontweight='bold',fontsize=11)
    desc={'dot':'Dots show individual observations. Lines mark medians.',
          'bar':'Bars show means.',
          'bar-dots':'Bars show means. Points show individual observations.',
          'violin':'Violin widths show density (Scott bandwidth). Points show observations and lines mark medians.',
          'box':'Boxes show quartiles and medians. Whiskers reach the most extreme values within 1.5 interquartile ranges. Points show all observations.'}
    counts=', '.join(f'{label} n = {len(g)}' for label,g in groups.items())
    if not letter: return ''
    return f"{letter}  {panel['caption']} {desc[kind]} {counts}."

DEFAULT_FORMATS = ('pptx', 'svg', 'pdf')
FORMATS = DEFAULT_FORMATS + ('png', 'txt')

def render(spec,stem,only,pptx=None,*,formats=None):
    selected = set(DEFAULT_FORMATS if formats is None else formats)
    if pptx is True:
        selected.add('pptx')
    elif pptx is False:
        selected.discard('pptx')
    require(selected and selected.issubset(FORMATS),'Choose a supported format')
    colors=palette(spec.get('theme','kyoto'),spec.get('combo'))
    panels=spec['panels']
    require(1<=len(panels)<=4,'Provide one to four panels')
    labels=list(dict.fromkeys(g for panel in panels for g in panel['groups']))
    style=spec.get('group_colors',{})
    defaults=[colors['primary'],colors['comparison'],colors['third']]
    styles={g:style.get(g,defaults[i%3]) for i,g in enumerate(labels)}
    require(all(matplotlib.colors.is_color_like(c) for c in styles.values()),'Invalid group color')
    if only is not None:
        require(1<=only<=len(panels),'Panel index out of range')
        panels=[panels[only-1]]
    single=len(panels)==1
    width=float(spec.get('single_width_mm' if single else 'width_mm',90 if single else 180))
    dpi=int(spec.get('png_dpi',600))
    require(40<=width<=400 and 72<=dpi<=1200,'Check width in mm and PNG dpi')
    cols=1 if single else 2
    rows=(len(panels)+cols-1)//cols
    plt.rcParams.update({'text.parse_math':False,'font.family':'DejaVu Sans','font.size':8,'svg.fonttype':'none',
        'pdf.fonttype':42,'axes.linewidth':.7,'axes.edgecolor':colors['axis'],
        'text.color':colors['ink'],'axes.labelcolor':colors['ink'],
        'xtick.color':colors['ink'],'ytick.color':colors['ink']})
    legend=[]
    if not single:
        require(spec.get('heading') and spec.get('methods'),'Include a legend heading and methods')
    fig=plt.figure(figsize=(width/25.4,2.55*rows))
    for j,panel in enumerate(panels):
        ax=fig.add_subplot(rows,cols,j+1)
        caption=draw(ax,panel,colors,styles,'' if single else string.ascii_lowercase[j])
        legend.append(caption)
    fig.tight_layout(pad=1.35,w_pad=2.3,h_pad=2)
    stem.parent.mkdir(parents=True,exist_ok=True)
    require(not (single and 'txt' in selected), 'Text legend export needs a composite')
    if not single:
        lines=[spec['heading'],*legend,spec['methods']]
        wrapped=[textwrap.fill(line,max(20,int(width/25.4*15))) for line in lines]
        gap=.075
        distance=[(s.count('\n')+1)*.155+gap for s in wrapped]
        extra=sum(distance)+.24
        prev=fig.get_figheight()
        positions=[a.get_position().bounds for a in fig.axes]
        fig.set_figheight(prev+extra)
        for ax,(x,y,w,h) in zip(fig.axes,positions):
            ax.set_position([x,(y*prev+extra)/(prev+extra),w,h*prev/(prev+extra)])
        y=extra-.02
        for i,(s,d) in enumerate(zip(wrapped,distance)):
            fig.text(.048,y/(prev+extra),s,va='top',fontsize=8,weight='bold' if i==0 else 'normal')
            y-=d
        if formats is None or 'txt' in selected:
            Path(str(stem)+'.txt').write_text('\n\n'.join(lines)+'\n',encoding='utf-8')
    if 'pdf' in selected:
        fig.savefig(str(stem)+'.pdf',metadata={'CreationDate':None,'ModDate':None})
    if 'svg' in selected:
        fig.savefig(str(stem)+'.svg',metadata={'Date':None})
    if 'png' in selected:
        fig.savefig(str(stem)+'.png',dpi=dpi)
    if 'pptx' in selected:
        from figure_pptx import export
        export(fig, str(stem)+'.pptx', dpi)
    plt.close(fig)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec',type=Path)
    parser.add_argument('stem',type=Path)
    parser.add_argument('--only',type=int,help='Export one panel by its one-based index')
    parser.add_argument('--formats',nargs='+',choices=FORMATS,
                        help='Default: pptx svg pdf plus txt for composites. PNG is optional.')
    parser.add_argument('--pptx',action='store_true',default=None,help=argparse.SUPPRESS)
    args=parser.parse_args()
    try:
        render(json.loads(args.spec.read_text(encoding='utf-8')),args.stem,args.only,args.pptx,formats=args.formats)
    except (ValueError,TypeError,KeyError) as exc:
        parser.error(str(exc))
