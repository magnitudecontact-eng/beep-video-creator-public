#!/usr/bin/env python3
"""Prepare and reproduce Beep's public style tests without private repository access."""
from pathlib import Path
import argparse,importlib.util,json,os,shutil,subprocess,sys,uuid,hashlib,tempfile
from concurrent.futures import ThreadPoolExecutor
ROOT=Path(__file__).resolve().parents[1]
def run(args,**kw):subprocess.run([str(x) for x in args],check=True,**kw)
def mod():
 spec=importlib.util.spec_from_file_location('beep_upstream',ROOT/'scripts/upstream.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def payload(cache,archive=None):
 return mod().fetch(json.loads((ROOT/'references/style-test-payload.json').read_text(encoding='utf-8')),cache,archive)
def native(cache,key):
 # Copy the bundled core once. Install dependencies in its writable cache only.
 record=json.loads((ROOT/'references/upstream-manifests/stickman-video-director.json').read_text(encoding='utf-8'));repo=cache/'native'/record['commit'];engine=repo/'skills/directing-stickman-videos'
 if not repo.exists():run([sys.executable,ROOT/'scripts/prepare-public.py','stickman-video-director',repo])
 prefixes={'B1':['skills/directing-stickman-videos/assets/b1/'],'B5':['skills/directing-stickman-videos/examples/b5-causal-interruption/'],'B6':['skills/directing-stickman-videos/assets/b6/'],'B8':['skills/directing-stickman-videos/assets/b8/midas-replay-v1/']}.get(key,[])
 if prefixes:
  for r in record['files']:
   target=repo/r['path']
   if any(r['path'].startswith(s) for s in prefixes) and target.is_file() and mod().digest(target)!=r['sha256']:raise RuntimeError('Native cache changed; preserving '+str(target))
  selected=[r for r in record['files'] if any(r['path'].startswith(s) for s in prefixes) and not (repo/r['path']).exists() and (key!='B1' or r['path'].endswith('.png'))]
  def fetch_asset(r):
   run([sys.executable,ROOT/'scripts/upstream.py','asset','stickman-video-director','--file',r['path'],'--output',repo/r['path']])
  with ThreadPoolExecutor(max_workers=8) as pool:list(pool.map(fetch_asset,selected))
 if not (engine/'node_modules/sharp/package.json').exists():run(['npm','ci','--no-audit','--no-fund'],cwd=engine)
 return engine
def python_env(cache):
 v=cache/'python';py=v/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
 requirements='Pillow==11.3.0\nnumpy==2.0.2\nscipy==1.13.1\nopencv-python-headless==4.11.0.86\n'
 if not py.exists():run([sys.executable,'-m','venv',v])
 marker=v/'beep-requirements.txt'
 if not marker.exists() or marker.read_text()!=requirements:
  run([py,'-m','pip','install','--only-binary=:all:',*requirements.splitlines()]);marker.write_text(requirements)
 return py

def docker_run(a):
 if a.project.exists():raise RuntimeError('Project destination exists; preserving it. Choose a new --project.')
 d=['docker']+(['--context',a.docker_context] if a.docker_context else []);image='beep-public-v47';container='beep-public-v47'
 if subprocess.run(d+['image','inspect',image],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode:
  run(d+['build','-t',image,str(ROOT/'assets/public-runtime')])
 if subprocess.run(d+['container','inspect',container],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode:
  run(d+['create','--name',container,image,'sleep','infinity'])
 else:
  inspected=json.loads(subprocess.check_output(d+['container','inspect',container],text=True))[0]
  if inspected['Config']['Image']!=image:raise RuntimeError('Container name belongs to another image; preserving it')
 run(d+['start',container]);run(d+['exec',container,'mkdir','-p','/opt/beep/skill','/work/projects'])
 fingerprint=hashlib.sha256(b''.join((ROOT/name).read_bytes() for name in ['scripts/style-test.py','scripts/upstream.py','scripts/prepare-public.py','scripts/beep_runtime.py','references/runtime-payload.json','references/install-files.json','references/style-test-payload.json'])).hexdigest()
 prior=subprocess.run(d+['exec',container,'cat','/opt/beep/skill/.beep-copy'],capture_output=True,text=True)
 if prior.returncode or prior.stdout.strip()!=fingerprint:
  run(d+['cp',str(ROOT)+'/.',container+':/opt/beep/skill']);run(d+['exec',container,'python3','-c',"from pathlib import Path;import sys;Path('/opt/beep/skill/.beep-copy').write_text(sys.argv[1])",fingerprint])
 # Source cache and package downloads stay inside Linux. No host tool or secret mounts.
 remote='/work/projects/test-'+uuid.uuid4().hex[:10];cmd=d+['exec',container,'python3','/opt/beep/skill/scripts/style-test.py',a.command,a.id,'--project',remote,'--cache','/opt/beep/cache']
 if a.frame is not None:cmd+=['--frame',str(a.frame)]
 if a.payload_archive:
  run(d+['cp',str(a.payload_archive),container+':/opt/beep/payload.zip']);cmd+=['--payload-archive','/opt/beep/payload.zip']
 run(cmd);a.project.parent.mkdir(parents=True,exist_ok=True);export_script="from pathlib import Path;import sys,zipfile;r=Path(sys.argv[1]);z=zipfile.ZipFile(sys.argv[2],'w',zipfile.ZIP_DEFLATED);[(z.write(p,'project/'+p.relative_to(r).as_posix())) for p in r.rglob('*') if p.is_file() and not {'node_modules','__pycache__','.venv','.cache'}.intersection(p.relative_to(r).parts)];z.close()"
 archive='/tmp/beep-export-'+uuid.uuid4().hex+'.zip';run(d+['exec',container,'python3','-c',export_script,remote,archive])
 with tempfile.TemporaryDirectory(prefix='beep-export-') as td:
  local=Path(td)/'project.zip';run(d+['cp',container+':'+archive,str(local)]);a.project.mkdir();mod().safe_extract(local,a.project)
 print(json.dumps({'project':str(a.project.resolve()),'style':a.id,'runtime':'Linux Docker; no Mac tools or private repository'},indent=2))

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['list','show','prepare','render']);p.add_argument('id',nargs='?');p.add_argument('--project',type=Path);p.add_argument('--cache',type=Path,default=Path(os.environ.get('BEEP_TEST_CACHE',str(Path.home()/'.cache/beep-video-creator/style-tests'))));p.add_argument('--payload-archive',type=Path);p.add_argument('--frame',type=int);p.add_argument('--docker',action='store_true');p.add_argument('--docker-context');a=p.parse_args();index=json.loads((ROOT/'references/style-tests.json').read_text(encoding='utf-8'));rows=index['tests'];by={r['id']:r for r in rows}
 if a.command=='list':print(json.dumps([{'id':r['id'],'kind':r['kind'],'preview':r['preview']} for r in rows],indent=2));return
 if a.id not in by:p.error('Choose a stable style ID from list')
 r=by[a.id]
 if a.command=='show':print(json.dumps(r,ensure_ascii=False,indent=2));return
 if not a.project:p.error('--project NEW_DIRECTORY is required')
 a.project=a.project.resolve()
 if a.docker:docker_run(a);return
 if a.project.exists():raise RuntimeError('Project destination exists; preserving it. Choose a new --project.')
 source=payload(a.cache,a.payload_archive);a.project.mkdir(parents=True);(a.project/'beep-style-test.json').write_text(json.dumps(r,indent=2)+'\n')
 key=a.id.split(':',1)[1]
 if a.id.startswith('shotcraft:'):
  shutil.copytree(source/'shotcraft',a.project,dirs_exist_ok=True)
  if a.command=='render':
   lock=hashlib.sha256((a.project/'package-lock.json').read_bytes()).hexdigest();nodecache=a.cache/'npm'/('shotcraft-'+lock[:16]);nodecache.mkdir(parents=True,exist_ok=True)
   if not (nodecache/'node_modules/remotion/package.json').exists():
    for name in ['package.json','package-lock.json']:shutil.copy2(a.project/name,nodecache/name)
    run(['npm','ci','--no-audit','--no-fund'],cwd=nodecache)
   try:(a.project/'node_modules').symlink_to(nodecache/'node_modules',target_is_directory=True)
   except OSError:run(['npm','ci','--no-audit','--no-fund'],cwd=a.project)
   cmd=['node',a.project/'render.mjs','--id',a.id,'--output',a.project/'out']
   if a.frame is not None:cmd+=['--frame',str(a.frame)]
   run(cmd,cwd=a.project)
 elif key.startswith('A'):
  reqs=json.loads((source/'stickman/model-prompts.json').read_text(encoding='utf-8'));request=next(x for x in reqs if x['style_id']==a.id);(a.project/'generation-request.json').write_text(json.dumps(request,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');(a.project/'README.md').write_text('Model-generated style. Open the public preview, then use generation-request.json with your own connected provider account. Adapt the story to your brief. No owner credentials are included.\n');print('Prompt and public reference prepared; new model generation requires your own connected provider account.')
 else:
  if a.command=='prepare':
   shutil.copytree(source/'stickman',a.project/'source',dirs_exist_ok=True);print('Editable test source prepared. Use render with a new project directory for runtime setup and encoding.');return
  engine=native(a.cache,key);py=python_env(a.cache);out=a.project/'out';out.mkdir()
  if key=='B1':
   shutil.copytree(source/'stickman/B1',a.project,dirs_exist_ok=True);run(['node',engine/'scripts/autopilot.mjs','preview',a.project/'project.json','--seconds','16.4'])
  elif key in ['B2','B3','B4']:
   shutil.copytree(source/'stickman',a.project/'source',dirs_exist_ok=True);run([py,a.project/'source/build-native-studies.py']);run(['node',a.project/'source/render-study.mjs',engine,a.project/'source/projects'/key/'study.json',out/(key+'.mp4')])
  elif key=='B5':run(['node',engine/'examples/b5-causal-interruption/render-demo.cjs','--output',out/'B5-stage.mp4'])
  elif key=='B6':
   project=a.project/'project';run(['node',engine/'scripts/autopilot.mjs','init',project,'--style','B6','--ratio','16:9']);shutil.copytree(source/'stickman/B6',project,dirs_exist_ok=True);env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'};run([py,project/'run.py','preview',project,'--ratio','16:9','--seconds','7.5','--output','outputs/beep-test','--trusted-code'],env=env)
  elif key=='B7':run([py,source/'stickman/render-b7.py',engine,out/'B7.mp4'])
  elif key=='B8':run([py,engine/'scripts/b8_workflow.py','demo','--start','4.65','--end','12.65','--fps','30','--width','1280','--height','720','--output',out/'B8.mp4'])
 print(json.dumps({'style':a.id,'project':str(a.project),'purpose':r['kind'],'production_approval':'not inferred from a test; apply native story/quality gates to a new film'},indent=2))
if __name__=='__main__':
 try:main()
 except (OSError,ValueError,RuntimeError,subprocess.CalledProcessError) as e:print(str(e),file=sys.stderr);sys.exit(1)
