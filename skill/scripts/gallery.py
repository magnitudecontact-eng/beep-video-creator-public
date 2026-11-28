#!/usr/bin/env python3
"""Print a filterable hosted style-picker link. No upload or production action."""
import argparse,json,webbrowser,sys
from pathlib import Path
from urllib.parse import urlencode
root=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('--extensions',action='store_true');a.add_argument('--open',action='store_true',help='Open the gallery in this host’s default browser');a.add_argument('--query');a.add_argument('--category');a.add_argument('--ids',nargs='+');a.add_argument('--tests',action='store_true');a.add_argument('--fresh-tests',action='store_true');opts=a.parse_args()
cfg=json.loads((root/'references/gallery.json').read_text())
if cfg['publication_status']!='verified-live':a.error('Hosted gallery has not been verified live. Use the local gallery while publication is pending.')
params={}
if opts.query:params['q']=opts.query
if opts.category:params['category']=opts.category
if opts.tests:params['view']='tests'
if opts.fresh_tests:params['view']='fresh'
if opts.ids and not opts.extensions:
 if opts.tests:a.error('--ids and --tests are separate views')
 params['view']='selected'
 cat=root/'references/unified-styles.json'
 if not cat.exists() and (root/'references/style-ids.json').exists():
  known=set(json.loads((root/'references/style-ids.json').read_text()))
  known.update(x['uid'] for x in json.loads((root/'references/fresh-video-tests.json').read_text()))
  bad=set(opts.ids)-known
  if bad:a.error('Unknown style IDs: '+', '.join(sorted(bad)))
 if cat.exists():
  known={x['uid'] for x in json.loads(cat.read_text())}
  ids_file=root/'references/style-ids.json'
  if ids_file.exists():known.update(json.loads(ids_file.read_text()))
  tests=root/'references/fresh-video-tests.json'
  if tests.exists():known.update(x['uid'] for x in json.loads(tests.read_text()))
  bad=set(opts.ids)-known
  if bad:a.error('Unknown style IDs: '+', '.join(sorted(bad)))
 params['ids']=','.join(dict.fromkeys(opts.ids))
if opts.extensions:
 known={r['id'] for r in json.loads((root/'references/integrated-catalogue.json').read_text(encoding='utf-8'))['entries']}
 if opts.ids:
  bad=set(opts.ids)-known
  if bad:a.error('Unknown extension IDs: '+', '.join(sorted(bad)))
  params['ids']=','.join(dict.fromkeys(opts.ids))
 cfg['url']=cfg['url'].rstrip('/')+'/extensions/'
url=cfg['url']+('?' + urlencode(params) if params else '')
print(url)
if opts.open and not webbrowser.open(url):print('Open the printed link in a browser to choose styles.',file=sys.stderr)
