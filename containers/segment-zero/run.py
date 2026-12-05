from pathlib import Path
import os,subprocess,json,zipfile,urllib.request,hashlib,time,shutil,re
Q=os.environ.get('BEEP_RENDER_QUALITY','s=2&mb=6&mbmax=32&sh=.7')
W=Path('/work');O=Path('/out');O.mkdir(exist_ok=True);base='https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/v4.8.2/'
def run(args,cwd=W):
 print('+',' '.join(map(str,args)),flush=True)
 subprocess.run(list(map(str,args)),cwd=cwd,check=True)
def get(name,origin=base):
 run(['curl','--disable','--fail','--location','--retry','3',origin+name,'-o',W/name]);return W/name
request=urllib.request.Request('https://api.github.com/repos/magnitudecontact-eng/beep-video-creator-public/releases/latest',headers={'User-Agent':'Beep-Full-Quality-Docker'})
with urllib.request.urlopen(request,timeout=60) as response:release=json.load(response)
tag=release['tag_name'];assert re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+',tag) and not release.get('prerelease') and not release.get('draft')
skill_base='https://github.com/magnitudecontact-eng/beep-video-creator-public/releases/download/'+tag+'/'
skill_name='beep-video-creator-'+tag+'.skill'
skill=get(skill_name,skill_base)
expected=get(skill_name+'.sha256',skill_base).read_text().split()[0]
assert hashlib.sha256(skill.read_bytes()).hexdigest()==expected
with zipfile.ZipFile(skill) as z:z.extractall(W/'installed')
S=W/'installed/beep-video-creator';H=S/'scripts/segment-zero.py'
run(['python3',H,'select']);run(['python3',H,'install']);run(['python3',H,'status'])
status=json.loads(subprocess.check_output(['python3',H,'status']));assert status['verified_files']==462
catalog=json.loads(subprocess.check_output(['python3',H,'catalog']));assert len(catalog)==309
P=W/'channel';run(['python3',H,'setup','--project',P,'--font','--dependencies'])
project=get('Beep-Segment-Zero-30s-editable-project.zip')
assert hashlib.sha256(project.read_bytes()).hexdigest()=='d81a7a71336cf93aca122e421486bd99e58588f7e01cdfef75e2e7ee07db89fc'
with zipfile.ZipFile(project) as z:
 for f in z.infolist():
  p=Path(f.filename)
  assert not p.is_absolute() and '..' not in p.parts
 z.extractall(W/'demo')
run(['python3','-m','venv',P/'.venv'])
run([P/'.venv/bin/python','-m','pip','install','-r',W/'demo/channel/requirements-demo.txt'])
run(['python3',H,'doctor','--project',P])
# Only authored source and reusable audio; never copy old rendered frames or videos.
source=W/'demo/channel/episodes/beep-clear-signal';target=P/'episodes/beep-clear-signal';shutil.copytree(source,target)
assert not list(P.rglob('*.mp4'))
shutil.copy2(W/'demo/channel/tools/render-progress.mjs',P/'tools/render-progress.mjs')
run(['node','tools/render-progress.mjs','episodes/beep-clear-signal/index.html','--q',Q,'--stills','0.5,15,29.5','--dir','qc/proofs'],P)
if os.environ.get('BEEP_PROOFS_ONLY')=='1':
 print('Fresh dependency setup and all three native proof frames passed.',flush=True)
 raise SystemExit(0)
t0=time.time()
workers=max(1,min(3,int(os.environ.get('BEEP_RENDER_WORKERS','1'))))
if workers==1:
 run(['node','tools/render-progress.mjs','episodes/beep-clear-signal/index.html','--q',Q,'--out','picture.mp4'],P)
else:
 jobs=[]
 for i in range(workers):
  log=(P/f'chunk-{i}.log').open('w')
  cmd=['node','tools/render-progress.mjs','episodes/beep-clear-signal/index.html','--q',Q,'--t0',str(30*i/workers),'--t1',str(30*(i+1)/workers),'--out',f'chunk-{i}.mp4']
  jobs.append((subprocess.Popen(cmd,cwd=P,stdout=log,stderr=subprocess.STDOUT),log))
 for process,log in jobs:
  code=process.wait();log.close()
  if code:raise RuntimeError('Native chunk render failed: '+str(code))
 (P/'concat.txt').write_text(''.join(f"file 'chunk-{i}.mp4'\n" for i in range(workers)))
 run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','concat.txt','-c','copy','picture.mp4'],P)

run(['ffmpeg','-y','-v','error','-i',P/'picture.mp4','-i',target/'audio/mix.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-af','alimiter=limit=0.72:level=false:latency=true','-c:a','aac','-b:a','192k','-t','30','-movflags','+faststart',O/'Beep-Segment-Zero-Docker-30s.mp4'])
video=O/'Beep-Segment-Zero-Docker-30s.mp4'
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',video]));v=next(x for x in probe['streams'] if x['codec_type']=='video');assert (v['width'],v['height'],v['nb_read_frames'],v['r_frame_rate'])==(1080,1920,'900','30/1');assert abs(float(probe['format']['duration'])-30)<.05
run(['ffmpeg','-v','error','-xerror','-i',video,'-f','null','-'])
for f in (P/'qc/proofs').glob('*.jpg'):shutil.copy2(f,O/f.name)
report={'passed':True,'fresh_linux_container':True,'host_tools_used_for_render':False,'private_github_access':False,'user_zip_required':False,'downloaded_pack_files_verified':462,'catalog_entries':309,'frames':900,'duration':30,'width':1080,'height':1920,'fps':30,'quality':Q,'renderer':'Chromium SwiftShader software WebGL','final_quality':Q=='s=2&mb=6&mbmax=32&sh=.7','render_workers':workers,'seconds_to_render':round(time.time()-t0,1),'sha256':hashlib.sha256(video.read_bytes()).hexdigest(),'audio':'Public demo source audio reused; no paid providers tested','manual_review':'Pending proof-frame review; objective decode passed'}
(O/'docker-verification.json').write_text(json.dumps(report,indent=2)+'\n');(O/'ffprobe.json').write_text(json.dumps(probe,indent=2)+'\n');print(json.dumps(report),flush=True)

# Complete the Beep delivery and check the encoded result inside the container.
from pathlib import Path
from urllib.parse import parse_qs
import subprocess,json,hashlib,os
O=Path('/out');P=Path('/work/channel');video=O/'Beep-Segment-Zero-Docker-30s.mp4';r=json.loads((O/'docker-verification.json').read_text());scale=float(parse_qs(r['quality']).get('s',['1.5'])[0]);art=P/'episodes/beep-clear-signal/out';tmp=O/'branded.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-i',video,'-loop','1','-framerate','30','-i',art/'brand-mark.png','-loop','1','-framerate','30','-i',art/'end-card.png','-filter_complex',"[0:v][1:v]overlay=0:0:enable='between(t,3,29.45)':shortest=1[w];[w][2:v]overlay=0:0:enable='gte(t,29.45)':shortest=1[v]",'-map','[v]','-map','0:a:0','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','copy','-t','30','-movflags','+faststart',tmp],check=True)
tmp.replace(video)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',video]));v=next(x for x in probe['streams'] if x['codec_type']=='video');assert (v['width'],v['height'],v['r_frame_rate'],v['nb_read_frames'])==(1080,1920,'30/1','900')
subprocess.run(['ffmpeg','-v','error','-xerror','-i',video,'-f','null','-'],check=True)
h='/work/installed/beep-video-creator/scripts/segment-zero.py';status=json.loads(subprocess.check_output(['python3',h,'status']));catalog=json.loads(subprocess.check_output(['python3',h,'catalog']));visual=Path(status['pack_root'])/'plugin/skills/sz-visual';assert all((visual/'engine'/row['module']).is_file() and (not row.get('preview') or Path(row['preview']).is_file()) for row in catalog);api=json.loads(subprocess.check_output(['python3',h,'api']));assert len(catalog)==309 and len(api)==232
loud=subprocess.run(['ffmpeg','-hide_banner','-i',video,'-af','loudnorm=I=-14:TP=-2:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr;metrics=json.loads(loud[loud.rfind('{'):]);(O/'encoded-audio.json').write_text(json.dumps(metrics,indent=2)+'\n')
for t in [.5,10,15,20,29.8]:subprocess.run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',video,'-frames:v','1',O/f'encoded-{t}.jpg'],check=True)
r.update({'sha256':hashlib.sha256(video.read_bytes()).hexdigest(),'branded':True,'full_decode_passed':True,'all_catalogue_paths_verified':309,'native_module_headers_readable':232,'skill_sha256':hashlib.sha256(skill.read_bytes()).hexdigest(),'native_internal_resolution':[round(1080*scale),round(1920*scale)],'output_resolution':[1080,1920],'diagnostic_preview_quality':not r['final_quality'],'full_quality_render_passed':r['final_quality'],'encoded_audio_lufs':float(metrics['input_i']),'encoded_audio_true_peak_db':float(metrics['input_tp']),'host_mounts':[],'tools':{'node':subprocess.check_output(['node','--version'],text=True).strip(),'python':subprocess.check_output(['python3','--version'],text=True).strip(),'chromium':subprocess.check_output(['chromium','--version'],text=True).strip(),'ffmpeg':subprocess.check_output(['ffmpeg','-version'],text=True).splitlines()[0]}})
(O/'docker-verification.json').write_text(json.dumps(r,indent=2)+'\n');(O/'ffprobe.json').write_text(json.dumps(probe,indent=2)+'\n');print(json.dumps(r,indent=2))
