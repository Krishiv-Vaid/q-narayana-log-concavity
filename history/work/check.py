from functools import cache
from random import randrange,seed
seed(127)
for q in (2,3,7):
 @cache
 def f(n):return 1 if n==0 else (q**n-1)//(q-1)*f(n-1)
 @cache
 def B(n,k):return f(n)//(f(k)*f(n-k)) if 0<=k<=n else 0
 @cache
 def T(m,i):return f(2*m)*f(2*i)//(f(m)*f(i)*f(m+i))
 for _ in range(300):
  m=randrange(0,6);r=randrange(2,20);k=randrange(1,r//2+1);h=randrange(0,2*k+1)
  p=2*k+h
  def t(i,k):return q**(i*i)*T(m,i)*B(r,k+i)*B(k+i,2*i)
  for e in [0,-1]:
   left=sum(t(i,k+e)*t(h-i,k-e) for i in range(h+1))
   right=0
   for s in range(max(0,p-r),p//2+1):
    for c in range(max(0,2*h-p+2*s),min(2*s,2*h)+1):
     N=2*h-c
     b=p-2*s-N
     for v in range(max(0,c-s),c//2+1):
      U=c-2*v
      for y in range(-b-2,b+3,2):
       if (h*h+N*(2*s-c)+y*y)%2:raise ValueError()
       E=s*(r-p+s)+v*(s-c+v)+(h*h+N*(2*s-c)+y*y)//2
       W=sum(T(m,i)*T(m,h-i)*B(U,(U+2*i-h-y)//2)*B(N,(N+2*i-h+y)//2) for i in range(h+1))
       right+=q**E*B(r,p-s)*B(p-s,s)*B(p-2*s,N)*B(s,c-v)*B(c-v,v)*B(b,(b-y)//2+e)*W
   assert left==right,(m,r,k,h,e,left,right)
print('passed')
