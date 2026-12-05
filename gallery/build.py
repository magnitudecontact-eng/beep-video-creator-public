#!/usr/bin/env python3
"""Build the working gallery from catalogue data and the reviewed UI source."""
from pathlib import Path
import argparse,json,re,shutil
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--catalogue',required=True);p.add_argument('--examples',required=True);p.add_argument('--output',required=True);p.add_argument('--version',default='4.5.0');a=p.parse_args()
if not re.fullmatch(r'\d+\.\d+\.\d+',a.version):p.error('Version must be MAJOR.MINOR.PATCH.')
B=Path(__file__).resolve().parent;D=Path(a.output).resolve();rows=json.loads(Path(a.catalogue).read_text(encoding='utf-8'));examples=json.loads(Path(a.examples).read_text(encoding='utf-8'));ids=[x['uid'] for x in rows];assert len(ids)==len(set(ids)),'Duplicate canonical IDs'
D.mkdir(parents=True,exist_ok=True);shell=(B/'shell.html').read_text(encoding='utf-8');shell=re.sub(r'releases/download/v\d+\.\d+\.\d+/beep-video-creator-v\d+\.\d+\.\d+\.skill','releases/download/v'+a.version+'/beep-video-creator-v'+a.version+'.skill',shell);shell=re.sub(r'beep-video-creator-v\d+\.\d+\.\d+\.skill','beep-video-creator-v'+a.version+'.skill',shell);shell=re.sub(r'v=\d+\.\d+\.\d+','v='+a.version,shell);shell=re.sub(r'\d+ references ·',str(len(rows))+' references ·',shell)
def script(id,data):return '<script id="'+id+'" type="application/json">'+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+'</script>'
(D/'index.html').write_text(shell+script('data',rows)+script('examples-data',examples)+'<script src="gallery.js?v='+a.version+'"></script></body></html>\n',encoding='utf-8')
for name in ['gallery.css','gallery.js']:
 src=B/name;dest=D/name
 if src.resolve()!=dest.resolve():shutil.copy2(src,dest)
print(json.dumps({'canonical_entries':len(rows),'examples':len(examples),'version':a.version,'output':str(D)}))
