from functools import cache
Q=1<<96
@cache
def f(n):return 1 if n==0 else f(n-1)*((Q**n-1)//(Q-1))
@cache
def B(n,j):return 0 if not 0<=j<=n else f(n)//(f(n-j)*f(j))
@cache
def A(i,m):return f(2*i)*f(2*m)//(f(m)*f(i)*f(m+i))
def pos(x):return x>=0 and not (x & ((Q**(1+x.bit_length()//96)-1)//(Q-1)*(Q//2)))
def row(h,s,T,m):
 N=2*h-T
 for b in range(-T,(h-T)//2+1):
  # b = N/2 - y, z = x-y, t=i-b; 2i-t=i+b
  yield sum(A(i,m)*A(h-i,m)*B(s,i-b)*B(s,T-i+b)*B(N,i+b) for i in range(h+1))
if __name__=='__main__':
 for m in range(5):
  bad=[]
  for h in range(1,9):
   for s in range(0,9):
    for T in range(min(2*h,2*s)+1):
     z=list(row(h,s,T,m))
     for b in range(1,len(z)):
      if not pos(z[b]-Q**(2*(h+T-2*b+1))*z[b-1]):bad.append((h,s,T,b))
  print(m,len(bad),bad[:15])
