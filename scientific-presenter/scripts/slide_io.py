"""PowerPoint package helpers. Slide numbers follow presentation order, including hidden slides."""
from pathlib import Path
import posixpath
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as ET

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
C = 'http://schemas.openxmlformats.org/drawingml/2006/chart'
PKG = 'http://schemas.openxmlformats.org/package/2006/relationships'
CT = 'http://schemas.openxmlformats.org/package/2006/content-types'
NS = dict(p=P,a=A,c=C,r=R)
def xml(data):
    return ET.fromstring(data, ET.XMLParser(resolve_entities=False, no_network=True))
def dump(e):
    return ET.tostring(e,encoding='UTF-8',xml_declaration=True,standalone=True)
def require(ok, msg):
    if not ok:
        raise ValueError(msg)
def relfile(part):
    d,n=posixpath.split(part)
    return posixpath.join(d,'_rels',n+'.rels')
def target(z,part,rid,kind):
    rel=next((e for e in xml(z.read(relfile(part))) if e.get('Id')==rid),None)
    require(rel is not None and rel.get('Type','').endswith('/'+kind) and
            rel.get('TargetMode')!='External',f'Missing or external {kind} in {part}')
    name=posixpath.normpath(posixpath.join(posixpath.dirname(part),rel.get('Target'))).lstrip('/')
    require(name in z.namelist(),f'Missing part {name}')
    return name
def slide(z,n):
    p='ppt/presentation.xml'
    root=xml(z.read(p))
    ids=root.findall('p:sldIdLst/p:sldId',NS)
    require(type(n)==int and 1<=n<=len(ids),'Invalid slide number')
    part=target(z,p,ids[n-1].get('{%s}id'%R),'slide')
    sz=root.find('p:sldSz',NS)
    unit=int(sz.get('cx'))/1280
    return part,xml(z.read(part)),unit,int(sz.get('cy'))/unit
def objects(root):
    for e in root.find('p:cSld/p:spTree',NS):
        name=e.find('./*/p:cNvPr',NS)
        if name is not None and e.tag!='{%s}nvGrpSpPr'%P:
            yield name.get('name'),e
def find(root,name):
    hits=[e for k,e in objects(root) if k==name]
    require(len(hits)==1,f'Expected exactly one top-level object named {name!r}, found {len(hits)}')
    return hits[0]
def frame(e,unit):
    t=next((e.find(path,NS) for path in ['p:xfrm','p:spPr/a:xfrm','p:grpSpPr/a:xfrm']
            if e.find(path,NS) is not None),None)
    require(t is not None and not int(t.get('rot',0)) and all(t.get(k,'0') in ['0','false'] for k in ['flipH','flipV']),
            'Use unrotated, unflipped top-level objects with explicit positions')
    off=t.find('a:off',NS)
    ext=t.find('a:ext',NS)
    box=[int(off.get('x'))/unit,int(off.get('y'))/unit,int(ext.get('cx'))/unit,int(ext.get('cy'))/unit]
    require(min(box[2:])>0,'Object has no visible area')
    return off,box
def save(z,changes,out):
    require(not any(k.startswith('_xmlsignatures/') for k in z.namelist()),'Cannot preserve a digital signature')
    with ZipFile(out,'x',ZIP_DEFLATED) as dst:
        for k in z.namelist():
            if k not in changes:dst.writestr(k,z.read(k))
        for k,v in changes.items():dst.writestr(k,v)
