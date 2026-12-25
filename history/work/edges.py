from random import Random
def series(na,da,t):
 z=[1]+[0]*(t-1)
 for n in na:
  for j in range(t-1,n-1,-1):z[j]-=z[j-n]
 for n in da:
  for j in range(n,t):z[j]+=z[j-n]
 return z
def check(m,k,l):
 L=max(m,l)
 def prod(i,j):
  a=[];b=[]
  for u in (k+i,k+j):
   v=k+l-u
   for x,y,z in [(m,m,0),(u,v,0),(u,v,m)]:
    a+=list(range(z+y+1,z+y+x+1))
    b+=list(range(z+1,z+x+1))
  return series(a,b,L+k)
 p=prod(0,0); q=prod(-1,1)
 assert p[:k]==q[:k]
 for rev in (False,True):
  true=[p[i]-(q[i-4] if i>=4 else 0) for i in range(L)] if rev else [p[i+k]-q[i+k] for i in range(L)]
  assert min(true)>=0
  pred=[0]*L
  for j,a in enumerate([k,l,m+k,m+l]):
   shift=j if rev else a-k
   if shift>=L: continue
   r=series([1]+[k,l,m+k,m+l][:j],[a+1]+[k+1,l+1,m+k+1,m+l+1][:j],L-shift)
   for b,x in enumerate(r):
    if x:
     for h in range(L-shift-b):pred[shift+b+h]+=x*p[h]
  assert true==pred
rng=Random(40)
cases=[(m,k,l) for m in range(15) for k in range(1,11) for l in range(k,17)]
for i in range(180):
 k=rng.randrange(1,100);l=rng.randrange(k,230);m=rng.randrange(0,220)
 cases.append((m,k,l))
for c in cases: check(*c)
print('Verified both shifted edges:',len(cases),'triples')
