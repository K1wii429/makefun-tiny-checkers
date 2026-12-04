import json,os,random,urllib.request as U
M=2**32-1;A=0xE0E0E0E;H=A*8;I=30000;R=range(32);C=int.bit_count;L=lambda x:x.bit_length()-1
G={(i>>2,i%4*2+(i>>2&1)):i for i in R}
Q=[chr(97+f)+str(r+1)for r,f in G]
B=[r*4+3-abs(2*f-7)//2+(i<4)*(4,10,10,6)[i%4]for i,(r,f)in enumerate(G)]
P=(B,B[::-1]);K=[14-abs(2*r-7)-abs(2*f-7)for r,f in G];D=(14,7<<28)
S=[[0]*32,[0]*32];J=[[0]*32,[0]*32]
for i,(r,f)in enumerate(G):
 for p,d in(0,1),(1,-1):
  s=0;j=[]
  for e in-1,1:
   if(a:=G.get((r+d,f+e),99))<32:
    s|=1<<a
    if(b:=G.get((r+2*d,f+2*e),99))<32:j+=(1<<a,b,1<<b),
  S[p][i]=s;J[p][i]=j
S+=[[a|b for a,b in zip(*S)]];J+=[[a+b for a,b in zip(*J)]]
g=random.Random(0xC4EC4E5).getrandbits;Z=[[g(64)for _ in R]for _ in R[:3]];T=g(64)
def parse_pos(p):
 d,s,n=p.split();b=w=k=0
 for i,c in enumerate(d):b|=(c in"bB")<<i;w|=(c in"wW")<<i;k|=(c in"BW")<<i
 return(*((b,w,k,0),(w,b,k,1))[s>"b"],int(n))
def uh(h,s,a,b,c):
 h^=T
 for d,z in(a,Z[s]),(b,Z[s^1]),(c,Z[2]):
  while d:x=d&-d;h^=z[L(x)];d^=x
 return h
def jp(m,o,k,s):
 e=~(m|o)&M;u=m&k if s else m;d=m if s else m&k;p=e>>4;q=e<<4
 return u&(((e&A)>>5&o)>>4|(p&o&A)>>5|(p&o&H)>>3|((e&H)>>3&o)>>4)|d&(((e&A)<<3&o)<<4|(q&o&A)<<3|(q&o&H)<<5|((e&H)<<5&o)<<4)
def gen_moves(m,o,k,s):
 j=jp(m,o,k,s);p=15 if s else 15<<28;r=[];e=~(m|o)&M
 if j:
  while j:
   b=j&-j;j^=b;q=L(b);i=k&b;t=J[(s,2)[i>0]];f=e|b
   def E(q,c,a,n,z):
    y=0
    for u,v,w in t[q]:
     if c&u and f&w:
      y=1;d=a|u;x=z+Q[v]
      if not i and w&p:r.append((m^b^w,o^d,k&~d|w,n+1,x))
      else:E(v,c^u,d,n+1,x)
    if not y and a:w=1<<q;r.append((m^b^w,o^a,(k&~a)^(b^w if i else 0),n,z))
   E(q,o,0,0,Q[q])
  return r,1
 x=m
 while x:
  b=x&-x;x^=b;q=L(b);i=k&b;t=S[(s,2)[i>0]][q]&e
  while t:w=t&-t;t^=w;r+=(m^b^w,o,k^b^w if i else k|w&p,0,Q[q]+Q[L(w)]),
 return r,0
hs=lambda m,o,k,s:any(S[(s,2)[k>>i&1]][i]&~(m|o)for i in R if m>>i&1)
def ev(m,o,k,s):
 e=m&k;f=m^e;g=o&k;h=o^g;a,b,c,d=map(C,(f,e,h,g));y=(a-c)*100+(b-d)*155;v=y+5;w=~(m|o);t=a+b+c+d
 for x,p,u,q in(f,P[s],S[s],1),(h,P[s^1],S[s^1],-1),(e,K,S[2],1),(g,K,S[2],-1):
  while x:z=x&-x;i=L(z);v+=q*(p[i]+3*C(u[i]&w));x^=z
 return v+((h>0)*C(f&D[s])-(f>0)*C(h&D[s^1]))*6+(b-d)*(14-t)*3*(t<=12)+y*(24-t)//64
def search(pos,B=12000):
 m,o,k,s,nc=parse_pos(pos);r,_=gen_moves(m,o,k,s)
 if len(r)<2:return(r[0][4]if r else None),0,len(r)
 h0=uh((T,0)[s],s,m,o,k);tr=random.Random(int(os.getenv("MAKEFUN_TRIAL_SEED","1"),16)^h0);ti={x[4]:tr.random()for x in r}
 tt={};kl={};hi={};nd=st=0;lim=B
 def ab(m,o,k,s,n,d,a,b,p,h):
  nonlocal nd,st
  if n>=40:return 0
  nd+=1
  if nd>=lim:st=1;return 0
  if not(d or jp(m,o,k,s)):return ev(m,o,k,s)if hs(m,o,k,s)else p-I
  tm=0;oa=a
  if d and(en:=tt.get(h))and n+en[0]<40:
   q,f,v,tm=en
   if q>=d:
    if f&1:a=max(a,v)
    if f&2:b=min(b,v)
    if a>=b:return v
  ms,cp=gen_moves(m,o,k,s)
  if not ms:return p-I
  u,w=kl.get(p,(0,0))
  if cp or d:ms.sort(key=lambda x:(x[4]==tm,x[3]if cp else(x[4]==u)*9e9+(x[4]==w)*9e8+hi.get((s,x[4]),0)),reverse=1)
  bs=-I-1;bm=ms[0][4];q=max(0,d-1)
  for X,Y,Z,j,i in ms:
   v=-ab(Y,X,Z,s^1,0 if j else n+1,q,-b,-a,p+1,uh(h,s,m^X,o^Y,k^Z)if q else 0)
   if st:return 0
   if v>bs:bs,bm=v,i
   if v>a:a=v
   if a>=b:
    if d and not cp:
     if i!=u:kl[p]=i,u
     hi[s,i]=hi.get((s,i),0)+d*d
    break
  if d and n+d<40:tt[h]=(d,(bs>=b)|2*(bs<=oa)or 3,bs,bm)
  return bs
 bm=r[0][4];bs=-I
 for d in R[1:]:
  lim=(1e9,B)[d>1];cb,cs=bm,-I-1;a=-I
  r.sort(key=lambda x:(x[4]==bm,x[3],ti[x[4]]),reverse=1)
  for X,Y,Z,j,i in r:
   v=-ab(Y,X,Z,s^1,0 if j else nc+1,d-1,-I,-a,1,uh(h0,s,m^X,o^Y,k^Z))
   if st:break
   if v>cs:cs,cb=v,i
   a=max(a,v)
  if st:break
  bm,bs=cb,cs
  if abs(bs)>29900 or nd>=B:break
 return bm,bs,nd
choose=lambda p,l:m if len(l)>1 and(m:=search(p)[0])in l else l[0]
if __name__=="__main__":
 u=os.getenv("MAKEFUN_ENV_URL");F=lambda p,b:json.load(U.urlopen(U.Request(u+p,json.dumps(b).encode(),{"content-type":"application/json"})))
 while(g:=F("/game",{}))["status"]!="done":
  while g["status"]=="your_move":g=F("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
