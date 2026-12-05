#!/usr/bin/env python3
"""Search existing Beep styles and all new public recipes together."""
from pathlib import Path
from urllib.parse import urlencode
import argparse,json,re
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('query',nargs='?',default='');p.add_argument('--community',action='store_true');p.add_argument('--archived',action='store_true');p.add_argument('--source');p.add_argument('--limit',type=int,default=12);p.add_argument('--inventory',action='store_true');a=p.parse_args()
old=json.loads((ROOT/'references/gallery-catalogue.json').read_text(encoding='utf-8'));new=json.loads((ROOT/'references/integrated-catalogue.json').read_text(encoding='utf-8'))
rows=[{**r,'id':r['uid'],'role':r.get('production_role','film-direction'),'selection_link':'https://magnitudecontact-eng.github.io/beep-video-styles/?'+urlencode({'view':'selected','ids':r['uid']})} for r in old]
rows += [{**r,'selection_link':'https://magnitudecontact-eng.github.io/beep-video-styles/extensions/?'+urlencode({'view':'tools' if r['role']=='editing-tool' else 'community' if r['role']=='external-discovery' else 'styles','ids':r['id']})} for r in new['entries']]
local=ROOT/'references/segment-zero-catalogue.json'
if local.exists():rows+=json.loads(local.read_text(encoding='utf-8'))
if a.archived:rows+=new.get('archived_entries',[])
if a.inventory:
 print(json.dumps({'existing_beep':len(old),'new_active_styles_and_variants':171,'editing_tools':42,'community_projects':564,'archived_compatibility_demos':len(new.get('archived_entries',[])),'segment_zero_assets':len(json.loads(local.read_text(encoding='utf-8'))) if local.exists() else 0,'total_active_indexed':len(rows)},indent=2));raise SystemExit
if not a.community:rows=[r for r in rows if r['role']!='external-discovery']
if a.source:rows=[r for r in rows if r['source']==a.source]
terms=set(re.findall(r'\w+',a.query.casefold()))-{'a','the','video','for','from','with','and','create','make'}
product=bool(re.search('product|screen recording|saas|walkthrough|keyframes',a.query,re.I));people=bool(re.search('talking.?head|presenter|interview|speaker',a.query,re.I))
def score(r):
 text=json.dumps(r,ensure_ascii=False).casefold();name=r['name'].casefold();value=sum(5 if t in name else 1 for t in terms if t in text)
 if r['id']==a.query:value+=1000
 if product and r['id']=='keyframes/product-demo':value+=65
 if product and r['source']=='video-shotcraft':value+=10
 if people and r['source'] in ['people-treatment','edit-pack']:value+=35
 if r['role'] in ['technique','shot-recipe'] and not re.search('camera|motion|move|recipe|transition',a.query,re.I):value-=4
 return value
ranked=sorted(rows,key=lambda r:(-score(r),r['id']));print(json.dumps([{**r,'score':score(r)} for r in ranked[:max(1,min(a.limit,2000))]],ensure_ascii=False,indent=2))
