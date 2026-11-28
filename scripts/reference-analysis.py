#!/usr/bin/env python3
"""Run pinned REA static JavaScript reference analysis without global agent setup."""
from pathlib import Path
import argparse,shutil,subprocess,sys,uuid,json
ROOT=Path(__file__).resolve().parents[1]/'skill'
p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('evidence',type=Path);p.add_argument('--source-path',action='append',default=[]);p.add_argument('--docker',action='store_true');p.add_argument('--docker-context');a=p.parse_args();a.source=a.source.resolve();a.evidence=a.evidence.resolve()
if not a.source.is_dir():p.error('SOURCE must be an existing authorized source directory')
if a.evidence.exists():p.error('Evidence destination exists; preserving it')
for name in a.source_path:
 rel=Path(name)
 if rel.is_absolute() or '..' in rel.parts or not (a.source/rel).is_file():p.error('Use exact existing relative --source-path values')
args=[]
for name in a.source_path:args+=['--source-path',name]
def run(cmd,**kw):return subprocess.run([str(x) for x in cmd],check=True,**kw)
try:
 if a.docker:
  d=['docker']+(['--context',a.docker_context] if a.docker_context else []);image='beep-public-v47'
  if subprocess.run(d+['image','inspect',image],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode:run(d+['build','-t',image,str(ROOT/'assets/public-runtime')])
  name='beep-rea-'+uuid.uuid4().hex[:10];run(d+['create','--name',name,image,'sleep','infinity']);run(d+['start',name])
  try:
   run(d+['exec',name,'mkdir','-p','/work/source']);run(d+['cp',str(a.source)+'/.',name+':/work/source']);run(d+['exec',name,'npm','install','--prefix','/opt/rea','rea-agents@6.10.1','--ignore-scripts','--no-audit','--no-fund']);result=subprocess.check_output(d+['exec',name,'/opt/rea/node_modules/.bin/rea','analyze-javascript-application','/work/source',*args,'--detail','summary','--evidence_output','/work/evidence','--json'],text=True);a.evidence.parent.mkdir(parents=True,exist_ok=True);run(d+['cp',name+':/work/evidence',str(a.evidence)]);a.evidence.with_suffix('.summary.json').write_text(result,encoding='utf-8')
  finally:run(d+['stop',name])
 else:
  executable=shutil.which('rea');cmd=[executable] if executable else ['npx','--yes','rea-agents@6.10.1'];run(cmd+['analyze-javascript-application',a.source,*args,'--detail','summary','--evidence_output',a.evidence,'--json'])
 print(json.dumps({'evidence':str(a.evidence),'scope':'static source evidence, not proof of runtime behavior','agent_configuration_changed':False},indent=2))
except (OSError,subprocess.CalledProcessError) as e:print(str(e),file=sys.stderr);sys.exit(1)
