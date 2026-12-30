"""python -m pip install python-pptx ; python render.py storyboard.json out.pptx"""
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
from pathlib import Path
from textwrap import wrap
import json,sys
data=json.loads(Path(sys.argv[1]).read_text(encoding='utf8'))
if not isinstance(data,list) or not 1<=len(data)<=80:raise ValueError('1–80 slides')
r=Presentation();r.slide_width=Inches(13.333);r.slide_height=Inches(7.5)
def box(x,y,w,h,t,size,color,bold=False):
 f=slide.shapes.add_textbox(*map(Inches,(x,y,w,h))).text_frame
 f.word_wrap=True;f.auto_size=None;f.text=t
 for p in f.paragraphs:
  p.font.name='Arial';p.font.size=Pt(size);p.font.color.rgb=RGBColor.from_string(color);p.font.bold=bold
for i,a in enumerate(data,1):
 title,body,notes,source=[a[k] for k in ('title','body','notes','source')]
 if not isinstance(body,list) or not 1<=len(body)<=3 or not all(isinstance(t,str) and t.strip() for t in [title,*body,notes,source]):raise ValueError(i)
 if len(wrap(title,33))>2 or any(len(wrap(t,53))>2 for t in body) or len(source)>85:raise ValueError(f'Shorten slide {i}')
 slide=r.slides.add_slide(r.slide_layouts[6]);slide.notes_slide.notes_text_frame.text=notes
 fg,bg=('FFFFFF','142738') if i==1 else ('142738','FAF7F1')
 fill=slide.background.fill;fill.solid();fill.fore_color.rgb=RGBColor.from_string(bg)
 box(.7,.4,11,.5,f'{i:02}   /   {len(data):02}',18,'FF8656' if i==1 else 'A13711',True)
 box(.7,1,12,1.75,title,40,fg,True)
 for j,t in enumerate(body):box(.72,3+j*1.15,.6,.6,str(j+1),21,'FF8656' if i==1 else 'A13711',True);box(1.45,3+1.15*j,11,1.1,t,23,fg)
 box(.7,6.82,12,.55,source,15,fg)
with open(sys.argv[2],'xb') as out:r.save(out)
