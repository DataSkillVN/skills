"""Add native PowerPoint by-object Morph transitions to an authored PPTX."""
from pathlib import Path
import argparse, posixpath, zipfile
from lxml import etree as E

P='http://schemas.openxmlformats.org/presentationml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
MC='http://schemas.openxmlformats.org/markup-compatibility/2006'
M='http://schemas.microsoft.com/office/powerpoint/2015/09/main'
D='http://schemas.microsoft.com/office/powerpoint/2010/main'
ns=dict(p=P,r=R,mc=MC,p159=M,p14=D)
def xml(buf):
    root=E.fromstring(buf,parser=E.XMLParser(resolve_entities=False,no_network=True))
    if root.getroottree().docinfo.doctype: raise ValueError('Unexpected DTD')
    return root

def order(z):
    rel=xml(z.read('ppt/_rels/presentation.xml.rels'))
    targets={r.get('Id'):posixpath.normpath(posixpath.join('ppt',r.get('Target'))).lstrip('/') for r in rel if r.get('Type')==R+'/slide' and r.get('TargetMode')!='External'}
    ids=xml(z.read('ppt/presentation.xml')).findall('p:sldIdLst/p:sldId',ns)
    slides=[targets[i.get('{'+R+'}id')] for i in ids]
    if len(slides)<2 or len(set(slides))!=len(slides): raise ValueError('Need at least two distinct slides')
    return slides

def objects(root):
    result={}
    for item in root.find('p:cSld/p:spTree',ns):
        nv=item.find('./*/p:cNvPr',ns)
        if nv is None: continue
        name=nv.get('name','')
        if not name.startswith('!!'): continue
        if name in result: raise ValueError('Duplicate match name '+name)
        t=item.find('./*/{http://schemas.openxmlformats.org/drawingml/2006/main}xfrm')
        if t is None: continue
        result[name]=(item.tag,tuple((v.tag,sorted(v.attrib.items())) for v in t),sorted(t.attrib.items()))
    return result

def add(root,ms,mode,hold):
    for child in list(root):
        if child.tag=='{'+P+'}transition': root.remove(child)
        elif child.tag=='{'+MC+'}AlternateContent' and child.findall('.//p:transition',ns):
            if any(el.tag!='{'+P+'}transition' for br in child for el in br):
                raise ValueError('Mixed alternate content. Preserve it by editing the source first.')
            root.remove(child)
    alt=E.Element('{'+MC+'}AlternateContent',nsmap=ns)
    choice=E.SubElement(alt,'{'+MC+'}Choice',Requires='p159')
    tr=E.SubElement(choice,'{'+P+'}transition',{'{'+D+'}dur':str(ms),'spd':'slow','advClick':'1'})
    E.SubElement(tr,'{'+M+'}morph',option=mode)
    fallback=E.SubElement(alt,'{'+MC+'}Fallback')
    E.SubElement(E.SubElement(fallback,'{'+P+'}transition',spd='med',advClick='1'),'{'+P+'}fade')
    if hold:
        for part in alt.iter('{'+P+'}transition'): part.set('advTm',str(hold))
    index=next((i for i,v in enumerate(root) if v.tag in ('{'+P+'}timing','{'+P+'}extLst')),len(root))
    root.insert(index,alt)
    return E.tostring(root,encoding='UTF-8',xml_declaration=True,standalone=True)

def run(src,dest,ms=1600,strict=False,mode='byObject',hold=0):
    dest=Path(dest)
    if dest.suffix.lower() not in ('.pptx','.ppsx'): raise ValueError('Expected .pptx or .ppsx')
    if hold and not 500<=hold<=60000: raise ValueError('Use 500 to 60000 ms per slide')
    if mode not in ['byObject','byWord','byChar']: raise ValueError('Unknown mode')
    if not 300<=ms<=8000: raise ValueError('Use 300 to 8000 ms')
    with zipfile.ZipFile(src) as z:
        if len(set(z.namelist()))!=len(z.namelist()) or sum(f.file_size for f in z.infolist())>500_000_000:
            raise ValueError('Duplicate parts or oversized file')
        if any(n.startswith('_xmlsignatures/') or n.endswith('vbaProject.bin') for n in z.namelist()):
            raise ValueError('Use unsigned, macro-free PPTX')
        paths=order(z)
        edits={}
        typ='[Content_Types].xml'
        types=xml(z.read(typ))
        main=next(e for e in types if e.get('PartName')=='/ppt/presentation.xml')
        fmt='slideshow' if dest.suffix.lower()=='.ppsx' else 'presentation'
        main.set('ContentType','application/vnd.openxmlformats-officedocument.presentationml.'+fmt+'.main+xml')
        edits[typ]=E.tostring(types,encoding='utf-8',xml_declaration=True)
        if hold:
            first=xml(z.read(paths[0]))
            add(first,ms,mode,hold)
            alt=next(a for a in first.findall('mc:AlternateContent',ns) if a.find('.//p159:morph',ns) is not None)
            first.replace(alt,E.Element('{'+P+'}transition',advTm=str(hold),advClick='1'))
            edits[paths[0]]=E.tostring(first,encoding='utf-8',xml_declaration=True)
            prop='ppt/presProps.xml'
            if prop in z.namelist():
                prefs=xml(z.read(prop))
                show=prefs.find('p:showPr',ns)
                if show is None:
                    show=E.Element('{'+P+'}showPr')
                    prefs.insert(1 if prefs.find('p:htmlPubPr',ns) is not None else 0,show)
                show.set('useTimings','1')
                show.set('showAnimation','1')
                edits[prop]=E.tostring(prefs,encoding='utf-8',xml_declaration=True)
        prior=objects(xml(z.read(paths[0])))
        for i,path in enumerate(paths[1:],2):
            slide=xml(z.read(path))
            current=objects(slide)
            moving=sorted(k for k,v in current.items() if k in prior and prior[k][0]==v[0] and prior[k]!=v)
            if not moving and strict: raise ValueError(f'Slide {i} needs a moving !! object')
            print(i,', '.join(moving) or 'No explicit motion pair. Inspect playback.')
            edits[path]=add(slide,ms,mode,hold)
            prior=current
        with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED) as out:
            for n in z.namelist(): out.writestr(n,edits[n] if n in edits else z.read(n))
    with zipfile.ZipFile(dest) as check:
        if check.testzip(): raise ValueError('Corrupt package')
        for path in order(check)[1:]:
            root=xml(check.read(path))
            effects=root.findall('mc:AlternateContent/mc:Choice/p:transition/p159:morph',ns)
            if len(effects)!=1 or effects[0].get('option')!=mode or effects[0].getparent().get('{'+D+'}dur')!=str(ms):
                raise ValueError('Morph verification failed: '+path)
    print('Verified',len(paths)-1,'Morph transitions')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--ms',type=int,default=1600)
    parser.add_argument('--strict',action='store_true')
    parser.add_argument('--mode',choices=['byObject','byWord','byChar'],default='byObject')
    parser.add_argument('--hold',type=int,default=0,help='Auto advance delay in milliseconds, 0 for manual')
    a=parser.parse_args()
    run(a.source,a.output,a.ms,a.strict,a.mode,a.hold)
