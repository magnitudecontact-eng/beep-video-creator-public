#!/usr/bin/env python3
"""Locate, verify and prepare the complete publicly downloadable Segment Zero companion."""
import argparse,hashlib,json,os,shutil,subprocess,tempfile,zipfile,re,urllib.request,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'skill'
MAN=json.loads((ROOT/'references/segment-zero-manifest.json').read_text())

PUBLIC_ARCHIVE_URL='https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.8.2/segment-zero-style-1.2.0.zip'

def download_install(dest):
 if dest.exists():
  bad=verify(dest)
  if bad:raise RuntimeError('Existing companion changed; preserving it. Choose another --destination.')
  return dest
 dest.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
  archive=Path(tmp)/'segment-zero.zip'
  req=urllib.request.Request(PUBLIC_ARCHIVE_URL,headers={'User-Agent':'Beep-Video-Creator/4.8.2'})
  with urllib.request.urlopen(req,timeout=120) as response,archive.open('wb') as out:
   total=0
   while chunk:=response.read(1024*1024):
    total+=len(chunk)
    if total>25_000_000:raise RuntimeError('Archive exceeds download budget')
    out.write(chunk)
  return install(archive,dest)

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(root):
 errors=[]
 for f in MAN['files']:
  p=root/f['path']
  if not p.is_file() or p.is_symlink() or digest(p)!=f['sha256']:errors.append(f['path'])
 return errors
def candidates():
 if os.environ.get('BEEP_SEGMENT_ZERO_ROOT'):yield Path(os.environ['BEEP_SEGMENT_ZERO_ROOT']).expanduser()
 yield ROOT/'assets/packs/segment-zero'
 for host in ['.codex','.claude']:
  yield Path.home()/host/'skills/beep-video-creator/assets/packs/segment-zero'
 yield Path.home()/'.cache/beep-video-creator/segment-zero/1.2.0'
def locate():
 for r in candidates():
  if (r/'plugin/skills/sz-visual/engine/main.js').is_file():
   bad=verify(r)
   if bad:raise RuntimeError('Pack changed; preserving existing files: '+str(r)+' '+str(bad[:5]))
   return r
 raise RuntimeError('Complete companion not found. Run install to download the public verified pack, or set BEEP_SEGMENT_ZERO_ROOT to the unzipped marketplace folder.')
def install(archive,dest):
 if digest(archive)!=MAN['archive_sha256']:raise RuntimeError('Archive hash does not match supplied Segment Zero 1.2.0')
 if dest.exists():
  bad=verify(dest)
  if bad:raise RuntimeError('Existing destination differs; preserving it. Choose another --destination.')
  return dest
 dest.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
  with zipfile.ZipFile(archive) as z:
   for f in z.infolist():
    p=Path(f.filename)
    if p.is_absolute() or '..' in p.parts or ((f.external_attr>>16)&0o170000)==0o120000:raise RuntimeError('Unsafe archive member')
   z.extractall(tmp)
  r=Path(tmp)/'segment-zero-style';bad=verify(r)
  if bad:raise RuntimeError('Pack file verification failed: '+str(bad[:5]))
  shutil.move(str(r),dest)
 return dest
def local_catalog(root):
 visual=root/'plugin/skills/sz-visual';rows=[];section=''
 for line in (visual/'CATALOG.md').read_text(encoding='utf-8').splitlines():
  if line.startswith('## '):section=line[3:]
  if not line.startswith('| ') or line.startswith('|---'):continue
  cells=[c.strip().strip('`') for c in line.strip('|').split('|')]
  if cells[0] in ['id','preset']:continue
  if len(cells)==5 and line.startswith('| `'):
   m=re.search(r'`([^`]+\.js)`',line);preview=re.search(r'`(catalog/[^`]+)`',line)
   rows.append({'id':'segment-zero:'+cells[0],'name':cells[1],'category':section,'use_when':cells[2],'module':m.group(1) if m else cells[3],'preview':str(visual/preview.group(1)) if preview else None})
  elif section.startswith('Materials') and len(cells)==3:
   rows.append({'id':'segment-zero:material:'+cells[0],'name':cells[0],'category':'Materials','family':cells[1],'use_when':cells[2],'module':'materials/lib.js','native_key':cells[0]})
  elif section.startswith('Skies') and len(cells)==4:
   rows.append({'id':'segment-zero:sky:'+cells[0],'name':cells[0],'category':'Skies','family':cells[1],'use_when':cells[2],'module':'world/skies.js','native_key':cells[0],'light_state':cells[3]})
 for filename,symbol in [('costumes.js','CAST'),('costumes_civil.js','CAST_CIVIL'),('costumes_military.js','CAST_MILITARY')]:
  text=(visual/'engine/cast'/filename).read_text(encoding='utf-8');match=re.search(r'export const '+symbol+r'\s*=\s*\{(.*?)\};',text,re.S)
  if not match:raise RuntimeError('Native character registry missing: '+filename)
  for name in re.findall(r'\b([a-z][a-z0-9_]*)\s*:',match.group(1)):
   rows.append({'id':'segment-zero:character:'+name,'name':name,'category':'Characters','module':'cast/'+filename,'native_export':symbol,'native_key':name})
 return rows

def selection(project=None):
 ready=False;asset_error=None
 try:root=locate();ready=True
 except RuntimeError as e:asset_error=str(e)
 record={'style_id':'segment-zero/story','name':'Segment Zero — 3D story films','gallery_url':'https://magnitudecontact-eng.github.io/beep-video-styles/?view=selected&ids=segment-zero%2Fstory','guide_url':'https://magnitudecontact-eng.github.io/beep-video-styles/segment-zero/','asset_status':'verified' if ready else 'public download available','verified_files':462 if ready else 0,'private_github_required':False,'next_step':'setup --project CHANNEL --font --dependencies' if ready else 'install'}
 if asset_error:record['asset_detail']=asset_error
 if project:
  folder=project.expanduser().resolve();target=folder/'beep-selection.json'
  if target.exists():raise RuntimeError('Existing selection preserved: '+str(target))
  folder.mkdir(parents=True,exist_ok=True);target.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(record,ensure_ascii=False,indent=2))

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['status','install','catalog','api','select','setup','doctor','new','render']);p.add_argument('--archive',type=Path);p.add_argument('--destination',type=Path,default=Path.home()/'.cache/beep-video-creator/segment-zero/1.2.0');p.add_argument('--project',type=Path);p.add_argument('--slug');p.add_argument('--example',choices=['golden-spike','town-square']);p.add_argument('--query',default='');p.add_argument('--font',action='store_true');p.add_argument('--dependencies',action='store_true');p.add_argument('--final',action='store_true');p.add_argument('--stills',default='0.5,2.5');a=p.parse_args()
 if a.command=='select':selection(a.project);return
 if a.command in ['catalog','api']:
  root=locate();terms=a.query.lower().split()
  if a.command=='catalog':rows=local_catalog(root)
  else:
   rows=[]
   for module in sorted((root/'plugin/skills/sz-visual/engine').rglob('*.js')):
    if terms and not all(q in module.as_posix().lower() for q in terms):continue
    text=module.read_text(encoding='utf-8');header=[]
    for line in text.splitlines():
     if line.startswith('//'):header.append(line[2:].strip())
     else:break
    rows.append({'module':module.relative_to(root/'plugin/skills/sz-visual/engine').as_posix(),'header':'\n'.join(header),'exports':re.findall(r'^export\s+(?:async\s+)?(?:function|const|class)\s+(\w+)',text,re.M)})
  print(json.dumps([r for r in rows if all(q in json.dumps(r).lower() for q in terms)],ensure_ascii=False,indent=2));return
 if a.command=='install':
  dest=a.destination.expanduser().resolve()
  r=install(a.archive.expanduser().resolve(),dest) if a.archive else download_install(dest)
  print(r);return
 r=locate()
 if a.command=='status':print(json.dumps({'passed':True,'version':MAN['version'],'pack_root':str(r),'verified_files':len(MAN['files']),'private_github_required':False},indent=2));return
 if not a.project:p.error(a.command+' needs --project')
 w=a.project.expanduser().resolve();setup=r/'plugin/skills/sz-setup';vis=r/'plugin/skills/sz-visual'
 def run(args):subprocess.run([str(x) for x in args],cwd=w,check=True)
 if a.command=='setup':
  w.mkdir(parents=True,exist_ok=True)
  if not (w/'package.json').exists():
   j=json.loads((setup/'scripts/test-render/package.json').read_text());j['dependencies']['puppeteer-core']='24.37.2';(w/'package.json').write_text(json.dumps(j,indent=2)+'\n')
  if not (w/'tools/test-render').exists():shutil.copytree(setup/'scripts/test-render',w/'tools/test-render')
  # Native installer preserves an existing engine. Extras is its additive update route.
  args=['node',setup/'scripts/install-engine.mjs']
  if (w/'engine/main.js').exists():args+=['--extras']
  bundled=ROOT/'assets/segment-zero-font/Montserrat.ttf'
  if a.font and not bundled.is_file():args+=['--font']
  run(args)
  if a.font and bundled.is_file() and not (w/'engine/core/Montserrat.ttf').exists():
   shutil.copy2(bundled,w/'engine/core/Montserrat.ttf');shutil.copy2(ROOT/'assets/segment-zero-font/OFL.txt',w/'engine/core/Montserrat-OFL.txt');print('Installed bundled Montserrat caption font (OFL).')
  if a.dependencies:run(['npm','ci' if (w/'package-lock.json').exists() else 'install','--no-audit','--no-fund'])
 elif a.command=='doctor':run(['node',setup/'scripts/doctor.mjs'])
 elif a.command=='new':
  if not a.slug:p.error('new needs --slug')
  run(['node',w/'tools/new-episode.mjs',a.slug]+(['--example',a.example] if a.example else []))
 elif a.command=='render':
  if not a.slug or not __import__('re').fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._-]*',a.slug):p.error('render needs a safe --slug')
  ep=w/'episodes'/a.slug
  if a.final:run(['node',w/'tools/render.mjs',f'episodes/{a.slug}/index.html','--q','s=2&mb=6&mbmax=32&sh=.7','--out',ep/'out/final-picture.mp4'])
  else:run(['node',w/'tools/render.mjs',f'episodes/{a.slug}/index.html','--q','s=1','--stills',a.stills,'--dir',w/'qc'/a.slug/'preview'])
if __name__=='__main__':
 if os.environ.get('BEEP_UPDATE_MANAGED')!='1':
  raise SystemExit(subprocess.call([sys.executable,'-B','-X','utf8',str(ROOT/'scripts/beep.py'),'segment-zero',*sys.argv[1:]]))
 try:main()
 except (RuntimeError,subprocess.CalledProcessError) as e:raise SystemExit(str(e))
