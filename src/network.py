import json,math,random,collections,functools
random.seed(467)
d=json.load(open('tdata'));a=d['airports'];r=d['routes'];codes=a['code'];j=json.load(open('routesnew'))
db={k:[a['city'][i].split('–')[0].strip(),d['countries'][a['country'][i]],a['name'][i].replace('"','’'),a['lat'][i],a['lon'][i],[]] for i,k in enumerate(codes)}
other={(k,v['iata']) for k,m in j.items() for v in m['routes'] if v.get('carriers')}
allEdges=collections.defaultdict(set);verified=set()
for k,v in other:
 if v in j:allEdges[k].add(v)
for i,(x,y) in enumerate(zip(r['a'],r['b'])):
 for u,v,vol in [(codes[x],codes[y],r['ab'][i]),(codes[y],codes[x],r['ba'][i])]:
  allEdges[u].add(v)
  if vol and r['al'][i] and not r['s'][i] and (u,v) in other:
   verified.add((u,v));db[u][5].append(v)
coords={k:tuple(map(math.radians,v[3:5])) for k,v in db.items()}
for k,v in j.items():
 if k not in coords and v['latitude'] is not None:coords[k]=(math.radians(float(v['latitude'])),math.radians(float(v['longitude'])))
def dist(k,v):
 a,b=coords[k];c,e=coords[v]
 return 12742*math.asin(math.sqrt(min(1,math.sin((c-a)/2)**2+math.cos(a)*math.cos(c)*math.sin((e-b)/2)**2)))
edges={k:[(v,dist(k,v),(k,v) in verified) for v in vs if v in coords] for k,vs in allEdges.items() if k in coords}
ranked=sorted((k for k,v in db.items() if v[5] and v[0] and len(v[0])<=17 and len(v[1])<29 and k.isalpha() and len(k)==3),key=lambda k:-len(db[k][5]))
print(len(verified),len(ranked),flush=True)
json.dump(db,open('current.json','w'))
reference={};pools=[[],[],[],[]]
for n in range(1,5):
 candidates=ranked[:[0,135,640,1850,4200][n]]
 if n==4:candidates=[k for k in candidates if len(db[k][5])<=7]
 targets=set(candidates)
 random.shuffle(candidates)
 for origin in candidates:
  visited=set();layer={origin:(0,True)}
  for depth in range(n+1):
   visited.update(layer);nxt={}
   for k,(length,ok) in layer.items():
    for v,km,verifiedLeg in edges.get(k,()):
     if v in visited:continue
     value=length+km
     if v not in nxt or value<nxt[v][0]:nxt[v]=(value,ok and verifiedLeg)
   layer=nxt
  opts=[]
  for t,(km,ok) in layer.items():
   if not ok or t not in targets or db[origin][1]==db[t][1]:continue
   direct=dist(origin,t)
   if 2200<direct<15500 and km/direct<1.28:opts.append(origin+'-'+t);reference[origin+'-'+t]=km
  pools[n-1]+=random.sample(opts,min(25,len(opts)))
  if len(pools[n-1])>=5200:break
 print(n,len(pools[n-1]),pools[n-1][:3],flush=True)
 json.dump(pools,open('bank.json','w'))

json.dump({k:reference[k] for pool in pools for k in pool},open('reference.json','w'))
