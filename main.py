import json,os,sys,urllib.request as u,urllib.error as e
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
N=20000
T={}
n=0
class A(Exception):pass
def q(r,f):
 return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
def I(t):
 f=ord(t[0])-97;r=int(t[1])-1;return r*4+(f-(r&1))//2
def O(i):
 r=i//4;return F[(i%4)*2+(r&1)]+str(r+1)
D=[(-1,-1),(-1,1),(1,-1),(1,1)]
J=[[] for _ in range(32)];S=[[] for _ in range(32)]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 for a,b in D:
  m=q(r+a,f+b)
  if m>=0:S[i].append((m,a))
  l=q(r+2*a,f+2*b)
  if m>=0 and l>=0:J[i].append((m,l,a))
M={}
for i in range(32):
 for m,l,a in J[i]:M[i*32+l]=m
def j(b,i,p,s,P,C,o):
 v=0
 for m,l,a in J[i]:
  t=b[m]
  if t and (t-1)//2!=s and not b[l] and (p&1==0 or (a==1)==(s==0)):
   r=l//4
   if p&1 and r==7-7*s:o.append((P+(l,),C+(m,)));v=1
   else:
    b[m]=0;b[i]=0;b[l]=p;j(b,l,p,s,P+(l,),C+(m,),o);b[m]=t;b[i]=p;b[l]=0;v=1
 if not v and C:o.append((P,C))
def g(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:j(b,i,p,s,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   for d,a in S[i]:
    if not b[d] and (p&1==0 or (a==1)==(s==0)):o.append(((i,d),()))
 return o
def mk(b,m,s):
 P,C=m;p=b[P[0]];b[P[0]]=0;t=[b[c] for c in C]
 for c in C:b[c]=0
 r=P[-1]//4
 b[P[-1]]=p+1 if p&1 and r==7-7*s else p
 return p,t
def uk(b,m,z):
 P,C=m;p,t=z;b[P[-1]]=0
 for c,x in zip(C,t):b[c]=x
 b[P[0]]=p
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=(i%4)*2+(r&1)
   if p&1:w=100+(r if p<3 else 7-r)*5+(4 if 2<=f<=5 else 0)+(6 if (p<3 and r==0) or (p>2 and r==7) else 0)
   else:w=306-abs(r-3)-abs(f-3)
   t+=w if (p-1)//2==s else -w
 return t
def h(b,s,d,a,z,c,y):
 global n
 n+=1
 if n>=N:raise A
 if c>=40:return 0
 k=(bytes(b),s,d,c);t=T.get(k);m=None
 if t:
  if t[0]>=d and (t[2]==0 or t[2]==1 and t[1]>=z or t[2]==2 and t[1]<=a):return t[1]
  m=t[3]
 o=g(b,s)
 if not o:return -10000+y
 if d<=0 and not o[0][1]:return ev(b,s)
 if m:
  try:o.remove(m);o.insert(0,m)
  except ValueError:pass
 o.sort(key=lambda x:(-len(x[1])*10-(1 if b[x[0][0]]&1 and x[0][-1]//4==7-7*s else 0)))
 B=-100000;M=o[0];w=a
 for K,x in enumerate(o):
  z_=mk(b,x,s);c2=0 if x[1] else c+1
  if K:
   v=-h(b,1-s,d-1,-w-1,-w,c2,y+1)
   if w<v<z:v=-h(b,1-s,d-1,-z,-w,c2,y+1)
  else:v=-h(b,1-s,d-1,-z,-w,c2,y+1)
  uk(b,x,z_)
  if v>B:B=v;M=x
  if v>w:w=v
  if w>=z:break
 T[k]=(d,B,2 if B<=a else 1 if B>=z else 0,M)
 return B
def ch(b,s,L,c):
 global n
 if len(L)==1:return L[0]
 P=[tuple(I(mv[i:i+2]) for i in range(0,len(mv),2)) for mv in L]
 R=[(p,tuple(M[a*32+d] for a,d in zip(p,p[1:]) if abs(d//4-a//4)==2)) for p in P]
 R.sort(key=lambda x:(-len(x[1]),x[0]))
 B=R[0]
 if len(T)>300000:T.clear()
 n=0
 for D_ in range(1,13):
  try:
   W=[];a=-100000
   for x in R:
    z_=mk(b,x,s);v=-h(b,1-s,D_-1,-100000,-a,0 if x[1] else c+1,1);uk(b,x,z_);W.append((v,x))
    if v>a:a=v
   W.sort(key=lambda t:-t[0]);B=W[0][1];R=[x for _,x in W]
  except A:break
 return "".join(O(i) for i in B[0])
def post(p,y):
 r=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as s:return json.load(s)
 except e.HTTPError as x:sys.exit(x.code)
def gd(b,s,L):
 def k(m):
  p=[I(m[i:i+2]) for i in range(0,len(m),2)]
  j=sum(1 for a,d in zip(p,p[1:]) if abs(d//4-a//4)==2)
  return (-j,not(b[p[0]]&1 and p[-1]//4==7-7*s))
 return min(L,key=k)
def main():
 while 1:
  G=post("/game",{})
  if G["status"]=="done":break
  while G["status"]=="your_move":
   t=G["position"].split();b=[".bBwW".index(c) for c in t[0]];s=0 if t[1]=="b" else 1
   try:m=ch(b,s,G["legal_moves"],int(t[2]))
   except Exception:m=gd(b,s,G["legal_moves"])
   G=post("/move",{"game":G["game"],"move":m})
  print(f"game {G['game']}: {G['outcome']} by {G['reason']}",file=sys.stderr)
 print(f"done: {G.get('wins')} won, {G.get('draws')} drawn, {G.get('losses')} lost",file=sys.stderr)
main()
