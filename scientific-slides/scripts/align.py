"""Measure visible landmarks on a full-slide render. Optionally translate top-level PPTX objects."""
import argparse,json,statistics,sys
from slide_io import (Path,ZipFile,slide,objects,find,frame,require,save,dump)
import numpy as np
from PIL import Image,ImageDraw

def axis_candidates(ink,vertical):
    """Long uninterrupted strokes, with adjacent dark rows collapsed into one line."""
    arr=ink.T if vertical else ink
    minimum=max(18,int(arr.shape[1]*.30))
    rows=[]
    for i in np.flatnonzero(arr.sum(axis=1)>=minimum):
        pairs=np.flatnonzero(np.diff(np.r_[False,arr[i],False])).reshape(-1,2)
        l,r=map(int,pairs[np.argmax(pairs[:,1]-pairs[:,0])])
        if r-l>=minimum:rows.append((int(i),l,r))
    groups=[]
    for y,l,r in rows:
        if groups and y==groups[-1][-1][0]+1:
            groups[-1].append((y,l,r))
        else:groups.append([(y,l,r)])
    out=[]
    for g in groups:
        if len(g)>max(8,arr.shape[0]*.025):continue
        _,lo,hi=max(g,key=lambda line:line[2]-line[1])
        out.append(((g[0][0]+g[-1][0]+1)/2,lo,hi))
    return out

def detect(im,box,threshold):
    x0,y0,x1,y1=box
    ink=np.asarray(im.crop(box).convert('L'))<threshold
    h,w=ink.shape
    tol=max(4,min(w,h)*.04)
    crosses=[]
    for x,t,b in axis_candidates(ink,True):
        for y,l,r in axis_candidates(ink,False):
            if abs(l-x)<=tol and abs(b-y)<=tol and x>w*.012 and y<h*.988 and x<w*.55 and y>h*.42:
                crosses.append([x+x0,y+y0,r+x0,t+y0])
    require(len(crosses)==1,f'{len(crosses)} candidate axis pairs. Isolate the plot or mark a verified feature explicitly.')
    return crosses[0]

def check_box(box,height):
    x,y,w,h=box
    require(x>=-.01 and y>=-.01 and x+w<=1280.01 and y+h<=height+.01,'Object outside slide')

def run(args):
    spec=json.loads(Path(args.spec).read_text(encoding='utf-8'))
    with ZipFile(args.deck) as z:
        part,root,unit,H=slide(z,spec['slide'])
        if args.list:
            for name,e in objects(root):
                try:b=[round(v,2) for v in frame(e,unit)[1]]
                except ValueError:b=None
                print(name,b)
            return 0
        require(args.render,'Provide a fresh full-slide PNG')
        im=Image.open(args.render).convert('RGBA')
        bg=Image.new('RGB',im.size,'white');bg.paste(im,mask=im.getchannel('A'));im=bg
        scale=im.width/1280
        require(abs(im.height-scale*H)<=1.5,'Render aspect ratio does not match slide')
        tol=spec.get('tolerance',2)
        require(0<tol<=10,'Tolerance must be in (0,10] design units')
        overlay=im.copy();draw=ImageDraw.Draw(overlay)
        groups={};members={};issues=[];log=[];spans={}
        for obj in spec['objects']:
            key=obj['name']
            require(key not in members,'Duplicate object '+key)
            off,box=frame(find(root,key),unit)
            check_box(box,H)
            x,y,w,h=box
            u,v,U,V=obj.get('roi',[0,0,1,1])
            require(0<=u<U<=1 and 0<=v<V<=1,'Invalid fractional ROI')
            rect=tuple(round(t*scale) for t in (x+w*u,y+h*v,x+w*U,y+h*V))
            require(rect[2]>rect[0] and rect[3]>rect[1],'Empty search region')
            manual='point' in obj
            if manual:
                require(not any(k in obj for k in ['plot_height','plot_width','roi']),'Manual points use the full object and no automatic spans')
                a,b=obj['point']
                require(obj.get('feature','').strip() and 0<=a<=1 and 0<=b<=1,'Name the measured feature and give fractional x,y')
                px,py=(x+w*a)*scale,(y+h*b)*scale
            else:
                try:px,py,right,top=detect(im,rect,obj.get('threshold',170))
                except ValueError as err:raise ValueError(key+': '+str(err)) from err
                draw.line([(px,top),(px,py),(right,py)],fill='#F72585',width=max(2,round(scale)))
                for name,length in [('plot_width',(right-px)/scale),('plot_height',(py-top)/scale)]:
                    if name in obj and isinstance(obj[name],str):
                        spans.setdefault((name,obj[name]),[]).append(length)
                    elif name in obj and abs(length-obj[name])>tol:
                        issues.append(f'{key} {name} {length:.2f} expected {obj[name]} (resize or replot separately)')
            radius=max(5,round(5*scale))
            draw.ellipse([px-radius,py-radius,px+radius,py+radius],outline='#FF8300',width=max(2,round(scale*2)))
            members[key]=(off,box,[0.,0.])
            row={'name':key,'feature':obj.get('feature','axis intersection'),'manual':manual,
                 'x':round(px/scale,2),'y':round(py/scale,2)}
            if not manual:row.update(plot_width=round((right-px)/scale,2),plot_height=round((py-top)/scale,2))
            log.append(row)
            require('x' in obj or 'y' in obj,'Specify a column (x) or row (y) guide')
            for d,(axis,value) in enumerate([('x',px/scale),('y',py/scale)]):
                if axis not in obj:continue
                label=obj[axis]
                require(isinstance(label,str) and label.strip(),'Each guide needs a name')
                groups.setdefault((d,label),[]).append((key,value))
        require(groups,'No alignment constraints')
        for (dim,label),sizes in spans.items():
            require(len(sizes)>1,'A shared span needs two or more plots')
            if max(sizes)-min(sizes)>tol:issues.append(f'{dim} {label} differs by {max(sizes)-min(sizes):.2f}. Replot or resize before translating.')
        for axis,labels in spec.get('guides',{}).items():
            require(axis in ['x','y'] and all(('xy'.index(axis),k) in groups for k in labels),'Unused guide in '+axis)
        failed=False
        for (d,label),pairs in groups.items():
            axis='xy'[d]
            values=[v for k,v in pairs]
            fixed=spec.get('guides',{}).get(axis,{}).get(label)
            require(fixed is not None or len(pairs)>=2,'Singleton guide needs an explicit target: '+label)
            target=fixed if fixed is not None else statistics.median(values)
            require(0<=target<=(1280 if d==0 else H),'Guide outside slide')
            spread=max(values)-min(values)
            error=max(abs(v-target) for v in values)
            fail=spread>tol or error>tol
            failed|=fail
            for key,v in pairs:members[key][2][d]=target-v if fail else 0.
            print(f'{axis} {label}: target={target:.2f} spread={spread:.2f} max_error={error:.2f}', 'FAIL' if fail else 'PASS')
        for entry in log:
            k=entry['name'];off,box,delta=members[k]
            entry['shift']=[round(v,2) for v in delta]
            print(json.dumps(entry,ensure_ascii=False))
            for d,attr in enumerate('xy'):
                off.set(attr,str(int(off.get(attr))+round(delta[d]*unit)))
                box[d]+=delta[d]
        if args.overlay:
            with open(args.overlay,'xb') as handle:overlay.save(handle,format='PNG')
        for key,(off,b,_) in members.items():
            check_box(b,H)
            x,y,w,h=b
            for other,(_,bb,_) in members.items():
                if other<=key:continue
                X,Y,W,L=bb
                if min(x+w,X+W)-max(x,X)>tol and min(y+h,Y+L)-max(y,Y)>tol:
                    print('REVIEW overlapping object frames:',key,other)
        if issues:
            for msg in issues:print(msg,file=sys.stderr)
            return 2
        if args.fix:
            require(args.confirm,'Inspect overlay and confirm corresponding landmarks with --confirm before applying')
            save(z,{part:dump(root)},args.fix)
            print('Wrote draft. Render again and run a fresh check before delivery.')
            return 0
        return 1 if failed else 0

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('deck');p.add_argument('spec');p.add_argument('render',nargs='?')
    p.add_argument('--list',action='store_true');p.add_argument('--overlay')
    p.add_argument('--fix',metavar='NEW.pptx');p.add_argument('--confirm',action='store_true')
    try:sys.exit(run(p.parse_args()))
    except (ValueError,KeyError,OSError) as e:sys.exit('Cannot verify: '+str(e))
