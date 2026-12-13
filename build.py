"""Build the standalone game using only Python 3.9+ standard library modules."""
import base64, json, os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent / 'src')
a=json.load(open('current.json'))
for v in a.values():
 if not v[0]:v[0]=v[2].removesuffix(' Airport')
bank=json.load(open('bank.json'))
libs=['d3-array','d3-geo','topojson-client']
def get(f):return open(f).read()
src=get('index.html')
for k,v in dict(BANK=json.dumps(bank,separators=(',',':')),DATA=json.dumps(a,separators=(',',':')),LOW=get('map110'),HIGH=get('map50'),BODY=base64.b64encode(open('body','rb').read()).decode(),LIB='\n;'.join(get(f) for f in libs),LICENSE=get('license2')+'\n'+'\n'.join(get(f+'.license') for f in libs)).items():src=src.replace('@'+k+'@',v)
open('../index.html','w').write(src)
