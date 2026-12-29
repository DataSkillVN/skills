"""Run python -B tools/check.py from anywhere. No network or secrets required."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json,sys,re,unittest
root=Path(__file__).resolve().parents[1]
items=json.loads((root/'catalog/skills.json').read_text(encoding='utf8'))
names={s['name'] for s in items}
assert len(names)==len(items)>0
assert names=={p.parent.name for p in (root/'skills').glob('*/SKILL.md')}
for s in items:
    d=root/s['path']
    assert d==root/'skills'/s['name']
    assert re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*',d.name) and len(d.name)<=64
    head=(d/'SKILL.md').read_text(encoding='utf8').split('---',2)[1]
    assert 'name: '+d.name+'\n' in head
    assert 0<len(re.search('description: (.+)',head)[1])<=1024
    assert (d/'example.md').is_file()
    assert (d/'LICENSE').read_text()==(root/'LICENSE').read_text()
for p in (root/'packs').glob('*.json'):
    pack=json.loads(p.read_text())
    assert pack['id']==p.stem and pack['skills'] and set(pack['skills'])<=names
for file in root.rglob('*.pp*x'):
    with ZipFile(file) as z:
        assert z.testzip() is None and not any('vbaproject' in x.lower() for x in z.namelist())
d=root/'skills/dataskill-csv-audit'
sys.path.insert(0,str(d/'scripts'))
from audit import audit
assert audit(d/'sample.csv','id')==dict(records=4,width_valid=3,bad_width=1,first_bad_records=[5],blanks={'city':1},duplicate_keys=1)
with TemporaryDirectory() as tmp:
    p=Path(tmp)/'a.csv'
    p.write_text('id;city\n001;"An; B"\n1;Hue\n;Hue\n',encoding='utf-8-sig')
    assert audit(p,'id',';')['duplicate_keys']==0
    for raw in ['id,id\n','id,\n','']:
        p.write_text(raw)
        try: audit(p)
        except ValueError:continue
        raise AssertionError('invalid header accepted')
print('Catalog, packs, examples and CSV checks passed.')
suite=unittest.defaultTestLoader.discover(str(root/'skills/dataskill-morph/tests'))
sys.exit(not unittest.TextTestRunner().run(suite).wasSuccessful())
