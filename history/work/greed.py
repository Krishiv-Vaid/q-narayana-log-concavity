from functools import cache
@cache
def B(n,k):
 if k<0 or k>n:return ()
 if not k or k==n:return (1,)
 return tuple(add(B(n-1,k-1),[0]*k+list(B(n-1,k))))
def add(a,b,c=1):
 r=list(a)+[0]*max(0,len(b)-len(a))
 for t,x in enumerate(b):r[t]+=c*x
 while r and not r[-1]:r.pop()
 return r
def mult(a,b):
 r=[0]*(len(a)+len(b)-1)
 for t,x in enumerate(a):
  if x:
   for s,y in enumerate(b):r[s+t]+=x*y
 return r
def cert(h,U,N,y,echo=False):
 D=(2*h*h+U*U+N*N-2*y*y)//4
 w=[]
 for i in range(h,(h+1)//2-1,-1):
  j=h-i
  if j==0 and w:return False
  v=i+1-j
  n=D-i*i-j*j
  p=[]
  for l in {i,j}:
   for Y in [y,y+2]:
    p=add(p,mult(B(U,(U+2*l-h-Y)//2),B(N,(N+2*l-h+Y)//2)),1 if Y==y else -1)
  if not p and not w:continue
  a=max(len(p),len(w)+3*v,n+1)+2*j*(2*j-1)+2
  z=w+[0]*(a-len(w))
  if w:
   for t in range(a-1,-1,-1):
    if t>=2*i+1:z[t]-=z[t-2*i-1]
   for t in range(a-1,i,-1):z[t]+=z[t-i-1]
   for t in range(j,a):z[t]-=z[t-j]
   for t in range(2*j-1,a):z[t]+=z[t-2*j+1]
  w=[];g=[];S=0
  for t in range(a):
   S+=(p[t] if t<len(p) else 0)-z[t]
   d=min(t-1,n-1-t)
   e=min(t-1,n-2*j-3-t)
   w.append(max(w[e] if e>=0 else 0,(g[d] if d>=0 else 0)-S))
   S+=w[-1]
   g.append(S)
  w=add(w,[])
  if echo:print(i,j,n,'w',w[:24],len(w),'g',g[:20])
 return not w
if __name__=='__main__':
 for h in range(1,17):
  bad=[]
  for U in range(h+1):
   for N in range(U,2*h-U+1,2):
    for y in range((h-U)%2,(U+N)//2,2):
     if not cert(h,U,N,y):bad.append((h,U,N,y))
  print(h,len(bad),bad[:6],flush=True)
