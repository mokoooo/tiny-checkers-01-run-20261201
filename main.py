import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("?")
F="abcdefgh"
N=[[]for _ in range(32)];J=[[]for _ in range(32)]
for s in range(32):
 r,k=s//4,s%4;f=2*k+(r&1)
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:
   t=x*4+(y-(x&1))//2;N[s].append(t)
   c,d=r+2*a,f+2*b
   if 0<=c<8 and 0<=d<8 and (c+d)%2==0:J[s].append((t,c*4+(d-(c&1))//2))
A=[4,3,6,10,15,21,29,0]
T={};C=[0];L=15000;D=11
def n(s):
 r,k=s//4,s%4;return F[2*k+(r&1)]+str(r+1)
def p(z):
 B=W=K=0
 for i,c in enumerate(z.split()[0]):
  if c=='b':B|=1<<i
  elif c=='B':B|=1<<i;K|=1<<i
  elif c=='w':W|=1<<i
  elif c=='W':W|=1<<i;K|=1<<i
 return B,W,K
def e(B,W,K):
 s=0
 for P,g in((B,1),(W,-1)):
  x=P&~K
  while x:
   b=x&-x;i=b.bit_length()-1;s+=g*(100+A[i//4 if g>0 else 7-i//4]);x^=b
  x=P&K
  while x:
   b=x&-x;i=b.bit_length()-1;r,k=i//4,i%4;s+=g*(150+2*(3-max(abs(r-3),abs(2*k+(r&1)-3))));x^=b
 return s
def g(B,W,K,t):
 o=B if t==0 else W;O=B|W;f=1 if t==0 else -1;l=7 if t==0 else 0;C=[];S=[]
 def ap(b,w,k,q,r,m,kg,cr):
  if t==0:
   b^=(1<<q)|(1<<r)
   if m is not None:w^=1<<m
  else:
   w^=(1<<q)|(1<<r)
   if m is not None:b^=1<<m
  if m is not None:k&=~(1<<m)
  if kg:k^=(1<<q)|(1<<r)
  elif cr:k|=1<<r
  return b,w,k
 def df(q,b,w,k,pa,tk,kg):
  mv=0;ol=w if t==0 else b
  for m,r in J[q]:
   if (m//4-q//4)!=f and not kg:continue
   if (ol>>m)&1 and not((b|w)>>r)&1:
    mv=1;cr=(not kg)and(r//4==l);x,y,z=ap(b,w,k,q,r,m,kg,cr)
    if cr:C.append((x,y,z,pa+(r,),len(tk)+1,1))
    else:df(r,x,y,z,pa+(r,),tk+(m,),kg)
  if not mv and len(pa)>1:C.append((b,w,k,pa,len(tk),0))
 p=o
 while p:
  b=p&-p;q=b.bit_length()-1;p^=b;df(q,B,W,K,(q,),(),(K>>q)&1)
 if C:return C,S
 while o:
  b=o&-o;q=b.bit_length()-1;o^=b;kg=(K>>q)&1
  for a in N[q]:
   if (a//4-q//4)!=f and not kg:continue
   if not(O>>a)&1:
    cr=(not kg)and(a//4==l);x,y,z=ap(B,W,K,q,a,None,kg,cr);S.append((x,y,z,(q,a),0,cr))
 return C,S
def h(B,W,K,t,d,a,b):
 C[0]+=1
 if C[0]>L:raise StopIteration
 if d<=0:return q(B,W,K,t,a,b,12)
 c,s=g(B,W,K,t);m=c+s
 if not m:return -99999
 k=(B,W,K,t,d);z=T.get(k)
 if z:
  v,f=z
  if f==0:return v
  if f==1 and v>=b:return v
  if f==2 and v<=a:return v
 m.sort(key=lambda x:(-x[4],not x[5]));o=a;bs=-100000
 for x,y,z,_p,_n,_c in m:
  sc=-h(x,y,z,1-t,d-1,-b,-a)
  if sc>bs:bs=sc
  if bs>a:a=bs
  if a>=b:break
 T[k]=(bs,2 if bs<=o else(1 if a>=b else 0))
 return bs
def q(B,W,K,t,a,b,d):
 C[0]+=1
 if C[0]>L:raise StopIteration
 c,s=g(B,W,K,t)
 if not c and not s:return -99999
 v=e(B,W,K)*(1 if t==0 else -1)+3*(len(c)+len(s))
 if v>=b:return b
 if v>a:a=v
 if d<=0 or not c:return a
 c.sort(key=lambda x:(-x[4],not x[5]))
 for x,y,z,_p,_n,_c in c:
  sc=-q(x,y,z,1-t,-b,-a,d-1)
  if sc>a:a=sc
  if a>=b:break
 return a
def bm(B,W,K,t,lg):
 c,s=g(B,W,K,t);m=c+s
 if not m:return lg[0]
 bs=m[0];C[0]=0;T.clear()
 for d in range(2,D+1):
  try:
   cu=None;bv=-100000
   for mv in sorted(m,key=lambda x:(-x[4],not x[5])):
    sc=-h(mv[0],mv[1],mv[2],1-t,d-1,-100000,100000)
    if sc>bv:bv,cu=sc,mv
   bs=cu
  except StopIteration:break
 return "".join(n(x) for x in bs[3])
def po(pa,bo):
 r=u.Request(E+pa,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as ex:sys.exit(f"{pa}: {ex}")
while 1:
 G=po("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  B,W,K=p(G["position"]);t=0 if G["position"].split()[1]=="b" else 1
  G=po("/move",{"game":G["game"],"move":bm(B,W,K,t,G["legal_moves"])})
