import json,os,sys,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
F="abcdefgh"
D=((1,1),(1,-1),(-1,1),(-1,-1))
A=[]
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4)%2
 A.append([(r+d)*4+((f+e)-(r+d)%2)//2 if 0<=r+d<8 and 0<=f+e<8 else -1 for d,e in D])
L=[[A[A[s][d]][d] if A[s][d]>=0 else -1 for d in range(4)] for s in range(32)]
N=[F[(s%4)*2+(s//4)%2]+str(s//4+1)for s in range(32)]
Rk=[15<<(4*r)for r in range(8)]
AD=[0,3,6,10,14,18,24,0]
C=6710784
INF=10**9;TT={};ND=[0];LIM=20000;BEST=[None];KL=[None]*64;H=[0]*2048
class AB(Exception):pass
def mv(bm,bk,wm,wk,sd,fr,to,cap,cr):
 if sd==0:a,b,c,d=bm,bk,wm,wk
 else:a,b,c,d=wm,wk,bm,bk
 if a>>fr&1:
  a^=1<<fr
  if cr:b|=1<<to
  else:a|=1<<to
 else:b^=(1<<fr)|(1<<to)
 c&=~cap;d&=~cap
 if sd==0:return a,b,c,d
 return c,d,a,b
def J(bm,bk,wm,wk,sd,s,k,p,cap,out,ds):
 oc=bm|bk|wm|wk;en=(wm|wk) if sd==0 else (bm|bk);f=0
 for d in ds:
  a=A[s][d];l=L[s][d]
  if a>=0 and l>=0 and en>>a&1 and not oc>>l&1:
   f=1;cr=0
   if not k:
    if sd==0 and l>=28:cr=1
    elif sd==1 and l<4:cr=1
   if cr:out.append((p+(l,),cap|(1<<a),1))
   else:
    nb,nk,nw,nq=mv(bm,bk,wm,wk,sd,s,l,1<<a,0)
    J(nb,nk,nw,nq,sd,l,k,p+(l,),cap|(1<<a),out,ds)
 if not f and len(p)>1:out.append((p,cap,0))
def gen(bm,bk,wm,wk,sd):
 if sd==0:mm,kk,em,ek,fw=bm,bk,wm,wk,(0,1)
 else:mm,kk,em,ek,fw=wm,wk,bm,bk,(2,3)
 oc=bm|bk|wm|wk;out=[];p=mm|kk
 while p:
  b=p&-p;s=b.bit_length()-1;p^=b;k=kk>>s&1
  J(bm,bk,wm,wk,sd,s,k,(s,),0,out,(0,1,2,3) if k else fw)
 if out:return out
 p=mm|kk
 while p:
  b=p&-p;s=b.bit_length()-1;p^=b;k=kk>>s&1
  for d in((0,1,2,3) if k else fw):
   t=A[s][d]
   if t>=0 and not oc>>t&1:
    cr=0
    if not k:
     if sd==0 and t>=28:cr=1
     elif sd==1 and t<4:cr=1
    out.append(((s,t),0,cr))
 return out
def ev(bm,bk,wm,wk,sd):
 nb=bm.bit_count();nk=bk.bit_count();nw=wm.bit_count();nq=wk.bit_count()
 m=100*(nb-nw)+300*(nk-nq);s=m
 for r in range(8):
  s+=AD[r]*((bm&Rk[r]).bit_count()-(wm&Rk[7-r]).bit_count())
 s+=8*((bm&Rk[0]).bit_count()-(wm&Rk[7]).bit_count())
 s+=4*((bk&C).bit_count()-(wk&C).bit_count())
 s+=m*(24-nb-nk-nw-nq)//96
 return s if sd==0 else -s
def sr(bm,bk,wm,wk,sd,dep,al,be,pl):
 ND[0]+=1
 if ND[0]>LIM:raise AB
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return -99999+pl
 if dep<=0:
  if not ms[0][1]:return ev(bm,bk,wm,wk,sd)
  if dep<=-12:return ev(bm,bk,wm,wk,sd)
 key=(bm,bk,wm,wk,sd);e=TT.get(key);ao=al
 if e and e[0]>=dep:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 if e and e[3]:ms.sort(key=lambda m:(m!=e[3],m!=KL[pl],-m[1].bit_count(),-H[sd*1024+m[0][0]*32+m[0][-1]]))
 else:ms.sort(key=lambda m:(m!=KL[pl],-m[1].bit_count(),-H[sd*1024+m[0][0]*32+m[0][-1]]))
 bs=-INF;bmv=None
 for m in ms:
  nb,nk,nw,nq=mv(bm,bk,wm,wk,sd,m[0][0],m[0][-1],m[1],m[2])
  sc=-sr(nb,nk,nw,nq,1-sd,dep-1,-be,-al,pl+1)
  if sc>bs:bs=sc;bmv=m
  if bs>al:al=bs
  if al>=be:
   if not m[1]:KL[pl]=m;H[sd*1024+m[0][0]*32+m[0][-1]]+=dep*dep
   break
 fl=1 if bs>=be else(2 if bs<=ao else 0)
 TT[key]=(dep,bs,fl,bmv)
 if pl==0:BEST[0]=bmv
 return bs
def post(p,b):
 r=R.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(f"{p}: {e}")
def parse(pos):
 f=pos.split();b=[0,0,0,0]
 for i,c in enumerate(f[0]):
  if c!='.':b['bBwW'.index(c)]|=1<<i
 return b[0],b[1],b[2],b[3],0 if f[1]=='b' else 1
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bm,bk,wm,wk,sd=parse(g["position"])
  ms0=gen(bm,bk,wm,wk,sd)
  if len(ms0)==1:m=ms0[0]
  else:
   TT.clear();ND[0]=0;BEST[0]=None;KL=[None]*64;H=[0]*2048
   for dep in range(1,16):
    try:sr(bm,bk,wm,wk,sd,dep,-INF,INF,0)
    except AB:break
   m=BEST[0]
  s=''.join(N[x] for x in m[0]) if m else g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":s})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
