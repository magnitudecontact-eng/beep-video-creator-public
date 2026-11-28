#!/usr/bin/env python3
"""Inspect the actual encoded film; manual visual/audio/story review remains separate."""
import argparse,json,math,shutil,subprocess
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--video',required=True);p.add_argument('--width',type=int);p.add_argument('--height',type=int);p.add_argument('--fps',type=float);p.add_argument('--duration',type=float);p.add_argument('--audio',choices=['required','optional','silent'],default='optional');p.add_argument('--report',required=True);a=p.parse_args()
src=Path(a.video).expanduser().resolve();report={'video':str(src),'checks':[],'manual_review_required':['Story and factual accuracy','Visual hierarchy, readable text and glyphs','Natural motion, transitions and matte edges','Pronunciation, subjective mix and audiovisual sync','Safe framing and complete ending']}
def add(name,ok,detail):report['checks'].append({'check':name,'passed':bool(ok),'detail':detail})
add('input-file',src.is_file(),src.name)
tools=all(shutil.which(t) for t in ['ffmpeg','ffprobe']);add('measurement-tools',tools,'FFmpeg and FFprobe are required; use the portable Docker runtime when absent.')
if src.is_file() and tools:
 probe=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(src)],capture_output=True,text=True)
 add('readable-container',probe.returncode==0,probe.stderr[-500:])
 if probe.returncode==0:
  data=json.loads(probe.stdout);video=next((x for x in data['streams'] if x['codec_type']=='video'),None);audio=[x for x in data['streams'] if x['codec_type']=='audio'];add('video-stream',video is not None,'An encoded video stream must exist.')
  if video:
   den=video.get('avg_frame_rate','0/1').split('/');fps=float(den[0])/float(den[1]) if float(den[1]) else 0;duration=float(data.get('format',{}).get('duration',0));report['measured']={'width':video.get('width'),'height':video.get('height'),'fps':fps,'duration':duration,'audio_streams':len(audio)}
   add('positive-duration',math.isfinite(duration) and duration>0,duration)
   for key,wanted in [('width',a.width),('height',a.height)]:
    if wanted is not None:add(key,video.get(key)==wanted,{'expected':wanted,'actual':video.get(key)})
   if a.fps is not None:add('fps',abs(fps-a.fps)<.05,{'expected':a.fps,'actual':fps})
   if a.duration is not None:add('duration',abs(duration-a.duration)<=max(.1,1/max(fps,1)),{'expected':a.duration,'actual':duration})
   if a.audio!='optional':add('audio-contract',bool(audio) if a.audio=='required' else not audio,{'expected':a.audio,'streams':len(audio)})
   decoded=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(src),'-f','null','-'],capture_output=True,text=True)
   add('complete-decode',decoded.returncode==0 and not decoded.stderr.strip(),decoded.stderr[-1000:] or 'No decode errors.')
report['objective_checks_passed']=all(x['passed'] for x in report['checks']);report['production_approved']=False
dest=Path(a.report).expanduser();dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'objective_checks_passed':report['objective_checks_passed'],'production_approved':False,'report':str(dest)}));raise SystemExit(0 if report['objective_checks_passed'] else 1)
