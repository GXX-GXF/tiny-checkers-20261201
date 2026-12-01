import json,os,sys,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
S=[(r,k*2+r%2)for r in range(8)for k in range(4)];I={x:i for i,x in enumerate(S)}
D=[(-1,-1),(-1,1),(1,-1),(1,1)]
ST=[[I.get((r+a,c+b),-1)for a,b in D]for r,c in S];JU=[[(I.get((r+a,c+b),-1),I.get((r+2*a,c+2*b),-1))for a,b in D]for r,c in S]
def post(p,b):
 q=U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with U.urlopen(q)as x:return json.load(x)
def bits(x):
 while x:t=x&-x;yield t.bit_length()-1;x^=t
def dr(k,s):return(0,1,2,3)if k else((2,3)if s==1 else(0,1))
def mv1(st,i,j,k,s):
 b=list(st);q=0 if s==1 else 2;cr=(not k)and S[j][0]==(7 if s==1 else 0)
 b[q+(1 if k else 0)]&=~(1<<i);b[q+(1 if k or cr else 0)]|=1<<j;return tuple(b)
def capr(st,i,k,s,path,out):
 bm,bk,wm,wk=st;occ=bm|bk|wm|wk;foe=(wm|wk)if s==1 else(bm|bk)
 for d in dr(k,s):
  mid,land=JU[i][d]
  if mid<0 or land<0 or not(foe>>mid)&1 or(occ>>land)&1:continue
  t=1<<mid;nst=mv1(tuple(x&~t for x in st),i,land,k,s)
  cr=(not k)and S[land][0]==(7 if s==1 else 0);path.append(land)
  if cr:out.append(tuple(path))
  else:
   n=len(out);capr(nst,land,k,s,path,out)
   if len(out)==n:out.append(tuple(path))
  path.pop()
def caps(st,s):
 bm,bk,wm,wk=st;mm,mk=(bm,bk)if s==1 else(wm,wk);out=[]
 for i in bits(mm|mk):capr(st,i,bool((mk>>i)&1),s,[i],out)
 return out
def moves(st,s):
 c=caps(st,s)
 if c:return c
 bm,bk,wm,wk=st;occ=bm|bk|wm|wk;mm,mk=(bm,bk)if s==1 else(wm,wk);out=[]
 for i in bits(mm|mk):
  for d in dr(bool((mk>>i)&1),s):
   j=ST[i][d]
   if j>=0 and not(occ>>j)&1:out.append((i,j))
 return out
def apply(st,m,s):
 bm,bk,wm,wk=st;k=bool(((bk if s==1 else wk)>>m[0])&1);cap=False;cur=m[0]
 for nxt in m[1:]:
  if abs(S[nxt][0]-S[cur][0])==2:
   mid=I[((S[cur][0]+S[nxt][0])//2,(S[cur][1]+S[nxt][1])//2)];t=1<<mid
   st=mv1(tuple(x&~t for x in st),cur,nxt,k,s);cap=True
  else:st=mv1(st,cur,nxt,k,s)
  cur=nxt
 return st,cap
MP=[r*7+(5 if c in(3,4)else 0)+(4 if r==0 else 0)+(6 if r==6 else 0)for r,c in S]
KP=[8 if 2<=r<=5 and 2<=c<=5 else 0 for r,c in S]
WP=[(7-r)*7+(5 if c in(3,4)else 0)+(4 if r==7 else 0)+(6 if r==1 else 0)for r,c in S]
def ev(st):
 bm,bk,wm,wk=st;a,b,c,d=(x.bit_count()for x in st);mat=100*(a-c)+300*(b-d)
 sc=mat+sum(MP[i]for i in bits(bm))+sum(KP[i]for i in bits(bk))-sum(KP[i]for i in bits(wk))-sum(WP[i]for i in bits(wm))
 return sc+(mat//6 if a+b+c+d<=14 else 0)
INF=10**9;TT={};N=[0];CAP=12000
class Ab(Exception):pass
def od(mv,tm):return sorted(mv,key=lambda m:-((1000000 if m==tm else 0)+(10000+(len(m)-1)*1000 if abs(S[m[1]][0]-S[m[0]][0])==2 else 0)))
def sr(st,s,dep,a,b,nc,ply):
 if nc>=40:return 0
 N[0]+=1
 if N[0]>CAP:raise Ab
 mv=moves(st,s)
 if not mv:return-INF+ply
 if dep<=0 and abs(S[mv[0][1]][0]-S[mv[0][0]][0])!=2:return ev(st)*s
 key=(st,s);ent=TT.get(key);tm=ent[3]if ent else None
 if dep>0 and ent and ent[0]>=dep and ply>0:
  if ent[2]==0:return ent[1]
  if ent[2]==1 and ent[1]>=b:return ent[1]
  if ent[2]==2 and ent[1]<=a:return ent[1]
 best=-INF;bmv=mv[0];a0=a
 for m in od(mv,tm):
  nst,cap=apply(st,m,s);sc=-sr(nst,-s,dep-1,-b,-a,0 if cap else nc+1,ply+1)
  if sc>best:best=sc;bmv=m
  if sc>a:a=sc
  if a>=b:break
 if dep>0:TT[key]=(dep,best,0 if a0<best<b else(1 if best>=b else 2),bmv)
 return best
def choose(p,legal):
 a=p.split();b=[0,0,0,0]
 for i,ch in enumerate(a[0]):
  q="bBwW".find(ch)
  if q>=0:b[q]|=1<<i
 st=tuple(b);s=1 if a[1]=="b"else-1;nc=int(a[2])if len(a)>2 else 0;mv=moves(st,s)
 TT.clear();N[0]=0;best=od(mv,None)[0]
 for dep in range(1,17):
  try:
   al=-INF;cb=best;cs=-INF
   for m in od(mv,best):
    nst,cap=apply(st,m,s);sc=-sr(nst,-s,dep-1,-INF,-al,0 if cap else nc+1,1)
    if sc>cs:cs=sc;cb=m
    if sc>al:al=sc
   best=cb
   if abs(cs)>INF-1000:break
  except Ab:break
 x="".join("abcdefgh"[S[i][1]]+str(S[i][0]+1)for i in best)
 return x if x in legal else legal[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
