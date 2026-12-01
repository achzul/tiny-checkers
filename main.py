import os,json,urllib.request
U=os.environ['MAKEFUN_ENV_URL']
KV=300;AD=3;PG=0
D=((-1,-1),(-1,1),(1,-1),(1,1))
ST=[];JM=[]
for i in range(32):
 r=i//4;f=(i&3)*2+(r&1);s=[];j=[]
 for a,b in D:
  x=r+a;y=f+b
  s.append(4*x+y//2 if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1)
  x=r+2*a;y=f+2*b
  j.append((s[-1],4*x+y//2 if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1))
 ST.append(s);JM.append(j)
PB=[0]*32;PW=[0]*32
for i in range(32):
 r=i//4
 PB[i]=AD*r+(10 if r==0 else 0)
 PW[i]=AD*(7-r)+(10 if r==7 else 0)
def ni(s):return ((ord(s[1])-49)<<2)+((ord(s[0])-97)>>1)
def ds(p,t):return range(4) if p.isupper() else (2,3) if t=='b' else (0,1)
def ju(b,t,i,q):
 p=b[i];d=ds(p,t);o=[]
 for x in d:
  m,l=JM[i][x]
  if m>=0 and l>=0 and b[l]=='.' and b[m]!='.' and b[m].lower()!=t:
   c=b[:];c[i]='.';c[m]='.';c[l]=p;r=l//4
   if (t=='b' and r==7) or (t=='w' and r==0):
    c[l]=p.upper();o.append(q+[l])
   else:o+=ju(c,t,l,q+[l])
 return o or [q]
def gn(b,t,c=0):
 p=[]
 for i,x in enumerate(b):
  if x!='.' and x.lower()==t:
   for q in ju(b,t,i,[i]):
    if len(q)>1:p.append(q)
 if p:return p
 if c:return []
 o=[]
 for i,x in enumerate(b):
  if x!='.' and x.lower()==t:
   d=ds(x,t)
   for y in d:
    z=ST[i][y]
    if z>=0 and b[z]=='.':o.append([i,z])
 return o
def hv(b,t):
 for i,x in enumerate(b):
  if x!='.' and x.lower()==t:
   d=ds(x,t)
   for y in d:
    z=ST[i][y]
    if z>=0 and b[z]=='.':return 1
 return 0
def ap(b,m):
 q=b[:];p=q[m[0]]
 for a,c in zip(m,m[1:]):
  q[a]='.'
  if abs(a//4-c//4)==2:
   r=a//4;f=(a&3)*2+(r&1);s=c//4;g=(c&3)*2+(s&1)
   q[((r+s)//2)*4+((f+g)//2)//2]='.'
 q[m[-1]]=p.upper() if (p=='b' and m[-1]//4==7) or (p=='w' and m[-1]//4==0) else p
 return q
def ev(b,t):
 v=0;m=0;n=0
 for i,p in enumerate(b):
  if p!='.':
   n+=1;u=100 if p.islower() else KV;m+=u if p.lower()==t else -u
   u+=PB[i] if p=='b' else PW[i] if p=='w' else 0
   v+=u if p.lower()==t else -u
 return v+m*(24-n)*PG//100
TT={};N=0;LM=30000;KL=[0]*16
class X(Exception):pass
def qs(b,t,a,e,pl):
 global N;N+=1
 if N>LM:raise X
 m=gn(b,t,1)
 if not m:return -99999+pl if not hv(b,t) else ev(b,t)
 v=ev(b,t)
 if v>=e:return v
 if v>a:a=v
 if pl>20:return a
 for x in m:
  v=-qs(ap(b,x),'w' if t=='b' else 'b',-e,-a,pl+1)
  if v>=e:return v
  if v>a:a=v
 return a
def ab(b,t,d,a,e,pl):
 global N;N+=1
 if N>LM:raise X
 if d<=0:return qs(b,t,a,e,0)
 k=(''.join(b),t);u=TT.get(k);ao=a;bo=e
 if u:
  v,f,mv,dd=u
  if dd>=d:
   if f==0:return v
   if f==1:a=max(a,v)
   else:e=min(e,v)
   if a>=e:return v
 ms=gn(b,t)
 if not ms:return -99999+pl
 o='w' if t=='b' else 'b';bv=-99999;bm=ms[0]
 def ky(m):
  v=0
  if abs(m[0]//4-m[1]//4)==2:
   r=m[0]//4;f=(m[0]&3)*2+(r&1);s=m[1]//4;g=(m[1]&3)*2+(s&1)
   q=b[((r+s)//2)*4+((f+g)//2)//2]
   v=100 if q.islower() else KV
  if (t=='b' and m[-1]//4==7) or (t=='w' and m[-1]//4==0):v+=50
  if KL[pl]==m:v+=40
  return -v
 ms.sort(key=ky)
 if u and u[2] in ms:ms.remove(u[2]);ms.insert(0,u[2])
 for m in ms:
  v=-ab(ap(b,m),o,d-1,-e,-a,pl+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=e:
   if len(m)==2:KL[pl]=m
   break
 TT[k]=(bv,0 if ao<bv<bo else 1 if bv>=bo else 2,bm,d)
 return bv
def rt(b,t,d,ms,sc):
 a=-99999;bm=ms[0];o='w' if t=='b' else 'b'
 for m in sorted(ms,key=lambda m:-sc[m]):
  q=[ni(m[i:i+2]) for i in range(0,len(m),2)]
  v=-ab(ap(b,q),o,d-1,-99999,-a,0)
  sc[m]=v
  if v>a:a=v;bm=m
 return a,bm
def ch(g):
 ms=g['legal_moves']
 if len(ms)==1:return ms[0]
 b=list(g['position'][:32]);t=g['position'][33]
 global N;N=0
 best=ms[0];sc={m:0 for m in ms}
 for d in range(2,13,2):
  try:v,mv=rt(b,t,d,ms,sc)
  except X:break
  best=mv
  if v>90000:break
 if len(TT)>99999:TT.clear()
 return best
def ps(p,o):
 q=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.load(urllib.request.urlopen(q))
def mn():
 while 1:
  g=ps('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   try:m=ch(g)
   except Exception:m=g['legal_moves'][0]
   g=ps('/move',{'game':g['game'],'move':m})
if __name__=='__main__':mn()
