import os,json as S,http.client as H
D=((1,-1),(1,1),(-1,-1),(-1,1));A=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];g=range(32)
for s in g:
 r=s>>2;f=(s&3)*2+(r&1)
 for d,(a,b) in enumerate(D):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:A[s][d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[s][d]=x*4+(y>>1)
V=(0,3,7,12,18,25,34,40);Z=[[0]*32 for _ in range(5)]
for i in g:
 r=i>>2;f=(i&3)*2+(r&1);c=3-abs(f-3.5);e=int(c);w=int(2*c);Z[3][i]=100+V[r]+e+5*(r==0);Z[4][i]=200+w;Z[1][i]=-100-V[7-r]-e-5*(r==7);Z[0][i]=-200-w
N=0;L=40000;I=10**9;T={};K=[0]*32
def R(p):
 q=p.split();b=[(0,1,2,-1,-2)[".bBwW".index(x)] for x in q[0]]
 return b,1 if q[1]=="b" else -1,int(q[2])
def dr(p,s):return(0,1,2,3)if p*p>1 else(0,1)if s==1 else(2,3)
def C(B,s,p,d,a,o):
 f=0
 for k in dr(p,d):
  x=A[s][k];y=J[s][k]
  if x>=0 and y>=0 and B[x]*d<0 and B[y]==0:
   f=1;v=B[x];B[x]=0;B[s]=0;B[y]=p
   if p*p==1 and(y>27 if p>0 else y<4):o.append(a+(y,))
   else:C(B,y,p,d,a+(y,),o)
   B[x]=v;B[s]=p;B[y]=0
 if not f and len(a)>1:o.append(a)
def G(B,s):
 o=[];q=[]
 for i in g:
  p=B[i]
  if p*s>0:
   C(B,i,p,s,(i,),o)
   for k in dr(p,s):
    t=A[i][k]
    if t>=0 and B[t]==0:q.append((i,t))
 return o or q
def cp(v):return abs(v[1]-v[0])>6
def Do(B,v,s):
 p=B[v[0]];B[v[0]]=0;c=[]
 for a,b in zip(v,v[1:]):
  if abs(b-a)>6:
   z=A[a][J[a].index(b)];c.append((z,B[z]));B[z]=0
 w=p==1 and v[-1]>27 or p==-1 and v[-1]<4
 if w:p*=2
 B[v[-1]]=p;return c,w
def Un(B,v,s,c,w):
 p=B[v[-1]];B[v[-1]]=0
 if w:p//=2
 B[v[0]]=p
 for z,q in c:B[z]=q
def E(B):
 x=t=z=0;m=0
 for i,p in enumerate(B):
  if p:
   x+=Z[p+2][i];t+=p*100;z+=1
   for j in dr(p,p):
    y=A[i][j]
    if y>=0 and not B[y]:m+=p//abs(p);break
 x+=m*10
 if z<=10:
  x+=t//3
  if 2 in B and -2 in B:
   a=B.index(2);b=B.index(-2);d=abs((a>>2)-(b>>2))+abs((a&3)*2+((a>>2)&1)-(b&3)*2-((b>>2)&1))
   if x>60:x+=(12-d)*7
   elif x<-60:x-=(12-d)*7
 return x
def Q(B,s,a,b,pl,nc):
 global N;N+=1
 if N>L:raise TimeoutError
 if nc>=40:return 0
 z=s*E(B)+5
 if z>=b:return b
 if z>a:a=z
 o=[]
 for i in g:
  p=B[i]
  if p*s>0:C(B,i,p,s,(i,),o)
 if not o:return a if G(B,s) else -100000+pl
 o.sort(key=lambda v:-len(v))
 for v in o:
  c,w=Do(B,v,s)
  try:y=-Q(B,-s,-b,-a,pl+1,0)
  finally:Un(B,v,s,c,w)
  if y>=b:return b
  if y>a:a=y
 return a
def F(B,s,dp,a,b,pl,nc):
 global N;N+=1
 if N>L:raise TimeoutError
 if nc>=40:return 0
 if dp<=0:return Q(B,s,a,b,pl,nc)
 k=tm=None
 if nc<30:
  k=(tuple(B),s);e=T.get(k)
  if e:
   if e[0]>=dp and(e[2]==0 or(e[1]>=b if e[2]==1 else e[1]<=a)):return e[1]
   tm=e[3]
 v=G(B,s)
 if not v:return -100000+pl
 def ok(x):return-(x==tm)*1000-cp(x)*10*len(x)-(x==K[2*pl])*30-(x==K[2*pl+1])*20
 v.sort(key=ok);bs=-I;bm=v[0];al=a
 for ix,x in enumerate(v):
  c,w=Do(B,x,s)
  try:
   if ix==0:y=-F(B,-s,dp-1,-b,-al,pl+1,0 if cp(x) else nc+1)
   else:
    r=dp-1
    if r>=3 and ix>=3 and not cp(x) and x not in K[2*pl:2*pl+2]:r-=1
    y=-F(B,-s,r,-al-1,-al,pl+1,0 if cp(x) else nc+1)
    if y>al:y=-F(B,-s,dp-1,-b,-al,pl+1,0 if cp(x) else nc+1)
  finally:Un(B,x,s,c,w)
  if y>bs:bs=y;bm=x
  if y>al:al=y
  if al>=b:
   if not cp(x) and x!=K[2*pl]:K[2*pl+1]=K[2*pl];K[2*pl]=x
   break
 if k is not None:
  T[k]=(dp,bs,2 if bs<=a else 1 if bs>=b else 0,bm)
 return bs
def P(B,s,lg,nc):
 global N
 if len(lg)==1:return lg[0]
 lt=[tuple((int(x[j+1])-1)*4+((ord(x[j])-97)>>1) for j in range(0,len(x),2)) for x in lg]
 bs=lg[0];N=0
 try:
  for dp in range(1,13):
   vb=-I;mb=None;al=-I
   for ix,x in enumerate(lt):
    c,w=Do(B,x,s)
    try:y=-F(B,-s,dp-1,-I,-al,1,0 if cp(x) else nc+1)
    finally:Un(B,x,s,c,w)
    if y>vb:vb=y;mb=ix
    if y>al:al=y
   if mb is not None:bs=lg[mb]
 except TimeoutError:pass
 return bs
def Hh(c,p,b):
 c.request("POST",p,body=S.dumps(b))
 r=c.getresponse();d=r.read()
 return S.loads(d)
if __name__=="__main__":
 c=H.HTTPConnection(os.environ["MAKEFUN_ENV_URL"].split("://",1)[-1].split("/",1)[0])
 while(z:=Hh(c,"/game",{}))["status"]!="done":
  while z["status"]=="your_move":
   B,s,nc=R(z["position"]);z=Hh(c,"/move",{"game":z["game"],"move":P(B,s,z["legal_moves"],nc)})
