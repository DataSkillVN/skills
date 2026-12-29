import sys,tempfile,unittest
from pathlib import Path
from zipfile import ZipFile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from demo import demo
from morph import run,xml,order,ns
class TestMorph(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.base=Path(d.name)
        self.src=self.base/'sample.pptx'
        demo(self.src,'SKILL')
    def check_output(self,path,mode,auto):
        with ZipFile(path) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(len(order(z)),11)
            for i,n in enumerate(order(z)):
                slide=xml(z.read(n))
                choices=slide.findall('.//p159:morph',ns)
                self.assertEqual([e.get('option') for e in choices],[mode] if i else [])
                for t in slide.findall('.//p:transition',ns):
                    self.assertEqual(t.get('advTm'),'1500' if auto else None)
                self.assertIn('SKILL',''.join(slide.itertext()))
    def test_manual(self): self.check_output(self.src,'byObject',False)
    def test_auto(self):
        out=self.base/'autoplay.ppsx'
        run(self.src,out,hold=1500)
        self.check_output(out,'byObject',True)
        with ZipFile(out) as z:self.assertIn(b'presentationml.slideshow.main+xml',z.read('[Content_Types].xml'))
    def test_text(self):
        for mode in ['byWord','byChar']:
            out=self.base/(mode+'.pptx')
            run(self.src,out,mode=mode)
            self.check_output(out,mode,False)
    def test_refuse_overwrite(self):
        with self.assertRaises(FileExistsError):run(self.src,self.src)
    def test_wrong_word(self):
        with self.assertRaises(ValueError):demo(self.base/'invalid.pptx','TOO LONG')
