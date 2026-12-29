"""Render editable kinetic typography from the supplied template. No network access."""
import argparse, tempfile, unicodedata
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from layouts import FRAMES
from morph import E, xml, ns, run, order
ns=dict(ns,a='http://schemas.openxmlformats.org/drawingml/2006/main')

def demo(output,word='MORPH',ms=1500,hold=0):
    word=unicodedata.normalize('NFC',word.upper())
    if len(word)!=5 or not word.isalpha(): raise ValueError('Expected five letters')
    template=Path(__file__).resolve().parents[1]/'assets'/'letters.pptx'
    with tempfile.TemporaryDirectory() as tmp:
        draft=Path(tmp)/'frames.pptx'
        with ZipFile(template) as z, ZipFile(draft,'w',compression=ZIP_DEFLATED) as out:
            slides=order(z)
            if len(slides)!=len(FRAMES): raise ValueError('One layout per slide required')
            for name in z.namelist():
                buf=z.read(name)
                if name in slides:
                    title,body,bg,layout=FRAMES[slides.index(name)]
                    slide=xml(buf)
                    slide.find('p:cSld/p:bg/p:bgPr/a:solidFill/a:srgbClr',ns).set('val',bg[1:])
                    for t in slide.findall('p:cSld/p:spTree/p:sp',ns):
                        key=t.find('p:nvSpPr/p:cNvPr',ns).get('name')
                        label=t.find('.//a:t',ns)
                        if key in ('Title','Body'):
                            label.text=title if key=='Title' else body.replace('chữ O','chữ '+word[1])
                            continue
                        k=int(key.removeprefix('!!Letter'))
                        x,y,pt,rot=layout[k]
                        label.text=word[k]
                        trans=t.find('p:spPr/a:xfrm',ns)
                        trans.set('rot',str(round(rot*60000)))
                        w,h=pt*1.36,pt*1.58
                        for tag,vals in [('off',dict(x=x-w/2,y=y-h/2)),('ext',dict(cx=w,cy=h))]:
                            for attr,val in vals.items(): trans.find('a:'+tag,ns).set(attr,str(round(val*9525)))
                        for r in t.findall('.//a:rPr',ns): r.set('sz',str(round(pt*100)))
                    buf=E.tostring(slide,encoding='utf-8',xml_declaration=True)
                elif name.startswith('ppt/notesSlides/notesSlide') and name.endswith('.xml'):
                    root=xml(buf)
                    for t in root.findall('.//a:t',ns):
                        t.text=(t.text or '').replace('chữ O màu cam và chữ P màu xanh',f'chữ {word[1]} màu cam và chữ {word[3]} màu xanh')
                    buf=E.tostring(root,encoding='utf-8',xml_declaration=True)
                out.writestr(name,buf)
        run(draft,output,ms,True,'byObject',hold)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    p.add_argument('--word',default='MORPH')
    p.add_argument('--ms',type=int,default=1500)
    p.add_argument('--hold',type=int,default=0)
    a=p.parse_args()
    demo(a.output,a.word,a.ms,a.hold)
