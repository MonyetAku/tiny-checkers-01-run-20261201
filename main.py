import os,json,random,urllib.request as u
R=(1,1,-1,-1);F=(-1,1,-1,1)
S=[[-1]*4 for _ in range(32)];J=[x[:] for x in S]
for q in range(32):
 r,f=q//4,(q%4)*2+(q//4)%2
 for d in range(4):
  for k,T in((1,S),(2,J)):
   a,b=r+k*R[d],f+k*F[d]
   if 0<=a<8 and 0<=b<8:T[q][d]=a*4+b//2
def dr(p,sd):return (0,3) if p in(2,4) else((0,1) if sd==0 else(2,3))
def mt(p):return ''.join('abcdefgh'[(x%4)*2+(x//4)%2]+str(x//4+1) for x in p)
def pp(s):
 f=s.split();return ['.bBwW'.index(c) for c in f[0]],f[1]!='b'
def cr(p,s):return (p==1 and s>=28) or (p==3 and s<4)
def jd(B,sd,sq,pa,ca,ou):
 p=B[sq];a,b=dr(p,sd);g=False
 for d in range(a,b+1):
  m=S[sq][d];l=J[sq][d]
  if m<0 or l<0 or B[l] or not(v:=B[m]) or (v-1)//2==sd:continue
  g=True;B[m],B[sq],B[l]=0,0,p;pa.append(l);ca.append((m,v))
  if cr(p,l):ou.append((tuple(pa),tuple(ca)))
  else:jd(B,sd,l,pa,ca,ou)
  pa.pop();B[l],B[sq],B[m]=0,p,v;ca.pop()
 if not g and len(pa)>1:ou.append((tuple(pa),tuple(ca)))
def gm(B,sd):
 c=[];m=[]
 for q in range(32):
  p=B[q]
  if p and (p-1)//2==sd:
   jd(B,sd,q,[q],[],c)
   a,b=dr(p,sd)
   for d in range(a,b+1):
    t=S[q][d]
    if t>=0 and not B[t]:m.append(((q,t),()))
 return c or m
def mm(B,mv):
 pa,ca=mv;p=B[pa[0]]
 for mid,_ in ca:B[mid]=0
 B[pa[0]]=0;e=pa[-1];c=cr(p,e);B[e]=p+c
 return (pa,ca,c)
def um(B,un):
 pa,ca,c=un;p=B[pa[-1]]-c
 B[pa[-1]]=0;B[pa[0]]=p
 for mid,v in ca:B[mid]=v
r=random.Random(0x9E3779B9)
Z=[[r.getrandbits(64) for _ in range(32)] for _ in range(5)]
ZS=r.getrandbits(64)
def fh(B,sd):
 h=ZS if sd else 0
 for q,p in enumerate(B):h^=Z[p][q] if p else 0
 return h
def mh(B,mv,h,sd):
 pa,ca=mv;p=B[pa[0]];e=pa[-1];n=p+1 if cr(p,e) else p
 h^=Z[p][pa[0]]^Z[n][e]
 for mid,v in ca:h^=Z[v][mid]
 return h^ZS
def ev(B,sd):
 s=0
 for q,p in enumerate(B):
  if p:
   v=300 if p in(2,4) else 100+2*(q//4 if p==1 else 7-q//4)
   s+=v if p<3 else -v
 return s if sd==0 else -s
M=100000
class A(Exception):pass
class C:
 def __init__(self,b,s,g):
  self.b=b;self.s=s;self.g=g;self.N=0;self.t={}
 def o(self,mv,tm):
  pa,ca=mv
  if tm is not None and pa==tm:return 1000000
  if ca:return 50000+sum((v in(2,4))*200+100 for _,v in ca)+300*cr(self.b[pa[0]],pa[-1])
  return 0
 def od(self,ms,tm):
  ms.sort(key=lambda m:-self.o(m,tm));return ms
 def n(self,sd,dp,a,be,pl,h):
  self.N+=1
  if self.N>=self.g:raise A()
  B=self.b
  if dp<=0:return ev(B,sd)
  ao=a;tm=None;e=self.t.get(h)
  if e and e[0]>=dp:
   tm=e[3]
   if e[1]==0:return e[2]
   if e[1]==1:a=max(a,e[2])
   elif e[1]==2:be=min(be,e[2])
   if a>=be:return e[2]
  ms=gm(B,sd)
  if not ms:return -M+pl
  bp=None;bs=-M-1
  for mv in self.od(ms,tm):
   nh=mh(B,mv,h,sd);un=mm(B,mv)
   try:sc=-self.n(1-sd,dp-1,-be,-a,pl+1,nh)
   finally:um(B,un)
   if sc>bs:bs, bp = sc, mv[0]
   a=max(a,bs)
   if a>=be:break
  self.t[h]=(dp,2 if bs<=ao else(1 if bs>=be else 0),bs,bp)
  return bs
 def r(self,ms,rh):
  bp=ms[0][0];a,be=-M-1,M+1
  for dp in range(1,65):
   e=self.t.get(rh);tm=e[3] if e else None
   od=self.od(ms,tm);cb=None;cs=-M-1;x=a
   try:
    for mv in od:
     nh=mh(self.b,mv,rh,self.s);un=mm(self.b,mv)
     try:sc=-self.n(1-self.s,dp-1,-be,-x,1,nh)
     finally:um(self.b,un)
     if sc>cs:cs,cb=sc,mv[0]
     x=max(x,sc)
   except A:break
   bp=cb
   if self.N>=self.g:break
   if abs(cs)>M-1000:break
  return bp
def ch(B,sd,lm,nd=20000,seed=0):
 nd=nd or 20000
 B=list(B);om=gm(B,sd);ot=[mt(m[0]) for m in om]
 et=[mt(m[0]) if type(m)==tuple else m for m in lm] or ot
 if len(et)<2 or not om:return et[0] if et else ''
 rm=om[:]
 if seed:random.Random(seed).shuffle(rm)
 bt=mt(C(B,sd,nd).r(rm,fh(B,sd)))
 return bt if bt in et else et[0]
def po(b,p,o={}):return json.load(u.urlopen(b+p,json.dumps(o).encode()))
if __name__=='__main__':
 b=os.getenv('MAKEFUN_ENV_URL').rstrip('/');nd=int(os.getenv('NODES') or 20000);se=int(os.getenv('MAKEFUN_TRIAL_SEED') or 0)
 while 1:
  g=po(b,'/game')
  if g['status']=='done':break
  while g['status']=='your_move':
   B,sd=pp(g['position']);lg=g.get('legal_moves') or []
   g=po(b,'/move',{'game':g['game'],'move':ch(B,sd,lg,nd,se)})
