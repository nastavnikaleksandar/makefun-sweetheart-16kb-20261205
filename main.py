import json
from pathlib import Path

P={'happy':'glad you are here','sad':'sorry; be gentle with yourself','tired':'rest first; one small step is enough','anxious':'breathe; one steady step is enough','angry':'that sounds unfair; we can vent here','excited':'that is thrilling; tell me the best part','lonely':'we can stay together in this moment','bored':'let us make a small puzzle of it'}

def words(s):
 a=[]; b=''
 for c in s:
  if c.isalnum(): b+=c
  elif b: a.append(b); b=''
 if b: a.append(b)
 return a

def names(s): return [w for w in words(s) if w!='I' and w[0].isupper()]

def solve(d):
 name,mood,msg=d['name'],d['mood'].lower(),d['message']; hist=d.get('history',[])
 shared={w.lower() for w in words(msg) if len(w)>=3}; need=[]
 for line in hist:
  if line.startswith('user: '):
   s=line[6:]; ws=words(s)
   if any(len(w)>=3 and w.lower() in shared for w in ws):
    for w in names(s):
     if w not in need: need.append(w)
 a={'happy':'glad','sad':'sorry','tired':'rest','anxious':'steady','angry':'vent','excited':'thrilling','lonely':'together','bored':'puzzle'}.get(mood,'glad'); b={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'rant','excited':'hype','lonely':'alone','bored':'game'}.get(mood,'yay'); d=' '+' '.join(need) if need else ''
 r=name+', '+P.get(mood,P['happy']); t='; i remember '+', '.join(need) if need else '; i am here with you'; r+=t
 c=len(r)>400
 if c: r=name+' '+a+d
 prev=next((x[11:] for x in hist[::-1] if x.startswith('companion: ')), '')
 # <=394 reserves room to append " again" (6 chars); above that, swap to a shorter same-mood anchor to stay <=400
 if prev and [w.lower() for w in words(r)]==[w.lower() for w in words(prev)]:
  if len(r)<=394: r+=' again'
  elif c: r=name+' '+b+d
  else: r=name+', '+P.get(mood,P['happy']).replace(a,b,1)+t
 ns=list(dict.fromkeys(names(msg))); rem=[]; cur=''
 for w in ns:
  t=(cur+' ' if cur else '')+w
  if len(t)>100:
   if cur: rem.append(cur)
   cur=w
  else: cur=t
 if cur: rem.append(cur)
 return {'reply':r,'remember':rem}

Path('/output').mkdir(exist_ok=True)
for p in Path('/input').glob('*.in'):
 d=json.loads(p.read_text(encoding='utf-8'))
 (Path('/output')/(p.stem+'.out')).write_text(json.dumps(solve(d),ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
