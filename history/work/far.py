from math import *
def test(a,b,c,h,T,compact):
 L=lambda x:log(1/tanh(x))
 f=lambda x: .5*log(1+.5/sinh(x)**2)+(log(sinh(x)/x) if compact else 0)
 z=lambda x:1/cosh(2*x)
 def val(x):return log(sinh(x)/x) if compact else 0
 def integ(l,r,fun):
  n=200
  return sum(fun(l+(i+.5)/n*(r-l)) for i in range(n))*(r-l)/n
 def prefix(p):
  if p==0:return 0
  return max(0,integ(h/2,p+h/2,L)/2- pi/4/T-L(p)*(.5/T+h/4))+integ(0,p,val)
 def upper(l,r):
  if l==r:return 0
  return min(integ(l,r,lambda x:L(x)+val(x)),integ(l,r,f)+z(l)*(1/T+h/2))
 return prefix(b)+prefix(a+b)-upper(a,2*a)-upper(c,c+b)-upper(c+a,c+a+b)
for T in [25,40,60,100,150]:
 for a in [0,.05,.15,.2,.25,.4,.5]:
  print(T,a,[round(test(a,b,1-a-b,b/32,T,True)*32/b,1) for b in [.01,.03,.05,.1,.15,.2,(1-a)/2]])
