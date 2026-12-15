"""Add or verify native PowerPoint charts against the same JSON data specification."""
import argparse,json,math,re
from io import BytesIO
from slide_io import (ET,ZipFile,NS,A,C,P,PKG,CT,R,xml,dump,slide,target,find,objects,
                      relfile,require,save,Path)
from palette import palette, outlined

def check_spec(spec):
    require(spec.get('charts'),'Provide at least one chart')
    seen=set()
    for item in spec['charts']:
        key=(item['slide'],item['name'])
        require(key not in seen and item['name'].strip(),'Duplicate or blank chart name')
        seen.add(key)
        require(item['kind'] in ('column','bar','line','scatter'),'Unsupported chart type')
        require(len({s['name'] for s in item['series']})==len(item['series']),'Use distinct series names')
        require(item['source'].strip() and item['x_title'].strip() and item['y_title'].strip(),
                'Give the source and both axis titles')
        x=item['x']
        require(len(x)>=2 and 1<=len(item['series'])<=3,'Use at least two categories and one to three series')
        num=lambda v:type(v) in (float,int) and math.isfinite(v)
        require(all(num(v) for v in x) if item['kind']=='scatter' else
                all(isinstance(v,str) and v.strip() for v in x),'Scatter x must be numeric. Category x must be text.')
        for s in item['series']:
            require(s['name'].strip() and len(s['values'])==len(x) and all(num(v) for v in s['values']),
                    'Each named series needs one finite number per observation')
        if 'limits' in item:
            lo,hi=item['limits']
            require(num(lo) and num(hi) and lo<hi and all(lo<=v<=hi for s in item['series'] for v in s['values']),
                    'Value limits omit data or are invalid')
            if item['kind'] in ('column','bar'):require(lo<=0<=hi,'Bars must include zero')

def make(item,theme):
    import xlsxwriter
    buf=BytesIO()
    w=xlsxwriter.Workbook(buf,{'in_memory':True,'strings_to_formulas':False,'strings_to_urls':False})
    data=w.add_worksheet('Data')
    header=w.add_format({'font_name':'Arial','bold':True,'font_color':theme['tab_text'],'bg_color':theme['tab']})
    body=w.add_format({'font_name':'Arial'})
    data.set_column(0,len(item['series']),23)
    data.write_string(0,0,item['y_title'] if item['kind']=='bar' else item['x_title'],header)
    data.write_column(1,0,item['x'],body)
    meta=w.add_worksheet('Source')
    meta.set_column(0,0,90)
    meta.write_string(0,0,item['source'],body)
    kind=item['kind']
    chart=w.add_chart({'type':kind})
    n=len(item['x'])
    for j,s in enumerate(item['series'],1):
        color=theme[s.get('role',['primary','comparison','third'][j-1])]
        color,edge=outlined(color,'bar' if kind in ('bar','column') else 'dot')
        fmt=w.add_format({'font_name':'Arial','bold':True,'bottom':2,'bottom_color':color})
        data.write_string(0,j,s['name'],fmt)
        data.write_column(1,j,s['values'],body)
        opts={'name':['Data',0,j],'categories':['Data',1,0,n,0],'values':['Data',1,j,n,j]}
        if kind in ('column','bar'):
            opts.update(fill={'color':color},border={'color':edge,'width':.75},gap=85,overlap=-30)
        else:
            opts.update(line={'none':True} if kind=='scatter' else {'color':color,'width':1.6},
                        marker={'type':['circle','square','diamond'][j-1],'size':6,
                                'fill':{'color':color},'border':{'color':edge,'width':.75}})
        chart.add_series(opts)
    font={'name':'Arial','size':14,'color':theme['ink']}
    for axis,title in [('x',item['x_title']),('y',item['y_title'])]:
        opts={'name':title,'name_font':font,'num_font':font,'line':{'color':theme['axis'],'width':1},
              'major_tick_mark':'outside','minor_tick_mark':'none','major_gridlines':{'visible':False},'label_position':'low'}
        if 'limits' in item and axis==('x' if kind=='bar' else 'y'):
            opts.update(min=item['limits'][0],max=item['limits'][1])
        getattr(chart,'set_'+axis+'_axis')(opts)
    if len(item['series'])==1:chart.set_legend({'none':True})
    else:chart.set_legend({'position':'top','font':font})
    chart.set_chartarea({'border':{'none':True},'fill':{'none':True}})
    chart.set_plotarea({'border':{'none':True},'fill':{'none':True}})
    data.insert_chart('G2',chart)
    w.close()
    with ZipFile(buf) as x:
        ch=xml(x.read('xl/charts/chart1.xml'))
    for e in ch.findall('c:printSettings',NS):ch.remove(e)
    for ax in ch.findall('.//c:valAx',NS)+ch.findall('.//c:catAx',NS):
        mark=ax.find('c:minorTickMark',NS)
        if mark is None:
            mark=ET.Element('{%s}minorTickMark'%C)
            ax.insert(ax.index(ax.find('c:majorTickMark',NS))+1,mark)
        mark.set('val','none')
    ed=ET.SubElement(ch,'{%s}externalData'%C,{'{%s}id'%R:'rId1'})
    ET.SubElement(ed,'{%s}autoUpdate'%C,val='0')
    return dump(ch),buf.getvalue()

def add(z,spec,out):
    theme=palette(spec.get('theme','kyoto'), spec.get('combo'))
    types=xml(z.read('[Content_Types].xml'))
    changes={}
    def rel(root,i,k,t):
        ET.SubElement(root,'{%s}Relationship'%PKG,Id=i,Type=R+'/'+k,Target=t)
    def override(k,t):
        ET.SubElement(types,'{%s}Override'%CT,PartName='/'+k,ContentType='application/vnd.openxmlformats-officedocument.'+t)
    for idx,item in enumerate(spec['charts'],1):
        part,root,unit,height=slide(z,item['slide'])
        if part in changes:root=xml(changes[part])
        require(not any(n==item['name'] for n,e in objects(root)),'Use a unique object name')
        x,y,w,h=item['box']
        require(min(x,y)>=0 and min(w,h)>0 and x+w<=1280 and y+h<=height,'Chart outside slide')
        k=idx
        while True:
            base='scientific'+str(k)
            cp='ppt/charts/'+base+'.xml'
            wp='ppt/embeddings/'+base+'.xlsx'
            if not any(v in changes or v in z.namelist() for v in [cp,wp,relfile(cp)]):break
            k+=1
        changes[cp],changes[wp]=make(item,theme)
        override(cp,'drawingml.chart+xml')
        override(wp,'spreadsheetml.sheet')
        cr=ET.Element('{%s}Relationships'%PKG,nsmap={None:PKG})
        rel(cr,'rId1','package','../embeddings/'+base+'.xlsx')
        changes[relfile(cp)]=dump(cr)
        rp=relfile(part)
        rr=xml(changes[rp] if rp in changes else z.read(rp))
        rid='rIdChart'+str(k)
        while any(e.get('Id')==rid for e in rr):rid+='x'
        rel(rr,rid,'chart','../charts/'+base+'.xml')
        changes[rp]=dump(rr)
        oid=max(int(e.get('id')) for e in root.findall('.//p:cNvPr',NS))+1
        frame=xml(f'''<p:graphicFrame xmlns:p="{P}" xmlns:a="{A}" xmlns:c="{C}" xmlns:r="{R}">
        <p:nvGraphicFramePr><p:cNvPr id="{oid}" name=""/><p:cNvGraphicFramePr/><p:nvPr/></p:nvGraphicFramePr>
        <p:xfrm><a:off x="{round(x*unit)}" y="{round(y*unit)}"/><a:ext cx="{round(w*unit)}" cy="{round(h*unit)}"/></p:xfrm>
        <a:graphic><a:graphicData uri="{C}"><c:chart r:id="{rid}"/></a:graphicData></a:graphic></p:graphicFrame>'''.encode())
        nv=frame.find('.//p:cNvPr',NS)
        nv.set('name',item['name'])
        nv.set('descr',item['source'])
        tree=root.find('p:cSld/p:spTree',NS)
        ext=tree.find('p:extLst',NS)
        if ext is None:tree.append(frame)
        else:tree.insert(tree.index(ext),frame)
        changes[part]=dump(root)
    changes['[Content_Types].xml']=dump(types)
    save(z,changes,out)

def verify(z,spec):
    import openpyxl
    def same(a,b):
        if type(b) in (float,int):return type(a) in (float,int) and math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-14)
        return a==b
    for item in spec['charts']:
        part,root,_,_=slide(z,item['slide'])
        obj=find(root,item['name'])
        ref=obj.find('.//c:chart',NS)
        require(ref is not None,f"{item['name']} is not a native chart")
        cp=target(z,part,ref.get('{%s}id'%R),'chart')
        ch=xml(z.read(cp))
        ed=ch.find('c:externalData',NS)
        require(ed is not None,'Missing chart workbook')
        wp=target(z,cp,ed.get('{%s}id'%R),'package')
        book=openpyxl.load_workbook(BytesIO(z.read(wp)),read_only=True,data_only=True)
        kind=item['kind']
        plot=ch.find('.//c:'+{'bar':'barChart','column':'barChart','scatter':'scatterChart','line':'lineChart'}[kind],NS)
        require(plot is not None,'Unexpected chart type')
        if kind in ('bar','column'):
            require(plot.find('c:barDir',NS).get('val')==('col' if kind=='column' else 'bar'),'Unexpected bar orientation')
        series=plot.findall('c:ser',NS)
        require(len(series)==len(item['series']),'Series count differs')
        for ser,s in zip(series,item['series']):
            for tag,expected in [('tx',[s['name']]),('xVal' if kind=='scatter' else 'cat',item['x']),
                                 ('yVal' if kind=='scatter' else 'val',s['values'])]:
                node=ser.find('c:'+tag,NS)
                require(node is not None and node.find('.//c:f',NS) is not None,'Missing linked range '+tag)
                formula=node.find('.//c:f',NS).text
                sheet,addr=formula.rsplit('!',1)
                ws=book[sheet.strip("'").replace("''","'")]
                addr=addr.replace('$','')
                require(re.fullmatch(r'[A-Z]+[0-9]+(:[A-Z]+[0-9]+)?',addr),'Unsupported range')
                cells=[ws[addr].value] if ':' not in addr else [cell.value for row in ws[addr] for cell in row]
                pts=node.findall('.//c:pt',NS)
                cached={int(q.get('idx')):q.find('c:v',NS).text for q in pts}
                require(len(pts)==len(cells)==len(expected) and set(cached)==set(range(len(expected))),formula+' wrong length')
                for i,b in enumerate(expected):
                    a=cached[i] if isinstance(b,str) else float(cached[i])
                    require(same(a,b) and same(cells[i],b),f"{item['name']} {formula} index {i} differs from input")
        book.close()
        print('Verified native chart, cached values and embedded workbook:',item['name'])

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('deck');cli.add_argument('spec')
    cli.add_argument('--add',metavar='NEW.pptx',help='Add charts and verify. Omit for read-only verification.')
    args=cli.parse_args()
    spec=json.loads(Path(args.spec).read_text(encoding='utf-8'))
    check_spec(spec)
    if args.add:
        with ZipFile(args.deck) as z:add(z,spec,args.add)
    with ZipFile(args.add or args.deck) as z:verify(z,spec)
