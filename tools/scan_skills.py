"""DataSkill Security 1.0. Static checks only. Never execute skill content."""
import io,json,re,stat,sys,zipfile,hashlib
from pathlib import Path,PurePosixPath
from xml.etree import ElementTree as ET

RULES={
 'embedded credential':r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{50,}|AKIA[A-Z0-9]{16}',
 'instruction override':r'ignore (?:all )?(?:prior|previous|system) (?:instructions|messages)|bỏ qua (?:mọi |tất cả )?(?:chỉ dẫn|hướng dẫn) (?:trước|hệ thống)',
 'remote execution':r'\b(?:curl|wget)\b[^\r\n]{0,400}\|\s*(?:ba)?sh\b|(?:exec|eval)\s*\(\s*(?:atob|base64\.b64decode)\(',
 'credential transfer':r'(?:upload|send|gửi|tải lên).{0,70}(?:\.env\b|id_rsa|private key|khóa bí mật).{0,70}(?:https?://|webhook)',
 'hidden direction':r'[\u202a-\u202e\u2066-\u2069]',
}
LIMIT=8*1024**2
def require(ok,why):
 if not ok: raise ValueError(why)

def safe_path(name):
 p=PurePosixPath(name)
 require(not p.is_absolute() and '..' not in p.parts and '\\' not in name and ':' not in name and str(p)==name and not re.search(r'[\x00-\x1f]',name),'unsafe path')
 return p

def entries(z):
 infos=z.infolist()
 require(len(infos)<=2000 and sum(i.file_size for i in infos)<=64*1024**2,'archive limits')
 seen=set()
 for i in infos:
  p=safe_path(i.filename.rstrip('/'))
  require(i.filename.casefold() not in seen and not stat.S_ISLNK(i.external_attr>>16) and not i.flag_bits&1 and i.file_size<=LIMIT,'archive entry')
  seen.add(i.filename.casefold())
  if not i.is_dir(): yield p,z.read(i)

def inspect(p,b):
 require(len(b)<=LIMIT,'file size')
 ext=p.suffix.lower()
 if ext=='.pptx':
  with zipfile.ZipFile(io.BytesIO(b)) as z:
   require('[Content_Types].xml' in z.namelist(),'invalid slide deck')
   for path,data in entries(z):
    require((path.name=='.rels' or path.suffix.lower() in {'.xml','.rels','.png','.jpg','.jpeg','.gif','.svg'}) and 'embeddings' not in path.parts,'embedded object')
    if path.name.endswith('.rels'):
     for node in ET.fromstring(data):
      require(node.get('TargetMode')!='External','external slide reference')
  return
 require(ext in {'.md','.txt','.json','.js','.mjs','.py','.html','.css','.csv','.svg','.yaml','.yml','.ts'} or p.name=='LICENSE','file type needs review')
 s=b.decode('utf-8-sig')
 require('\0' not in s,'binary content')
 if ext=='.svg':require(not re.search(r'<script|onload\s*=|javascript:',s,re.I),'active svg')
 for label,pattern in RULES.items():
  require(not re.search(pattern,s,re.I),label)

def digest(b):return hashlib.sha256(b).hexdigest()
def scan_folder(root):
 files={}
 for f in root.rglob('*'):
  require(not f.is_symlink(),'symlink')
  if f.is_file():
   p=safe_path(f.relative_to(root).as_posix())
   require(f.stat().st_size<=LIMIT,'size')
   b=f.read_bytes()
   try: inspect(p,b)
   except ValueError as e: raise ValueError('Review '+ascii(str(p))+' / '+str(e)) from None
   files[str(p)]=digest(b)
 return files

def main(root):
 require(not root.is_symlink(),'linked root')
 files=scan_folder(root)
 cat=json.loads((root.parent/'catalog/skills.json').read_text())
 names={r['name'] for r in cat}
 require(len(names)==len(cat)>0 and names=={f.name for f in root.iterdir() if f.is_dir()},'catalog mismatch')
 for r in cat:
  n=r['name']
  require(re.fullmatch('dataskill-[a-z0-9-]+',n) and r['path']=='skills/'+n,'identity')
  for part in ('SKILL.md','LICENSE','example.md'):require(n+'/'+part in files,'incomplete skill')
 print('Static checks passed:',len(names),'skills,',len(files),'files')

if __name__=='__main__':main(Path('skills'))
