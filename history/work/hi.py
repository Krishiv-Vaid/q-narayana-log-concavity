from math import *
def L(x):return log(1/tanh(x))
def I(x):return x*(1-log(x))+x**3/9-7*x**5/450 if x>0 else 0
def C(x):return x*(1-log(x))+x**3/6-x**5/60+x**7/315 if x>0 else 0
def prefix(x,h,T):
 return max(0,(I(x+h)-I(1/T+h))*.5)+x**3/20
def diff(a,b,c,h,T):return (prefix(b,h,T)+prefix(a+b,h,T)-C(2*a)+C(a)-C(c+b)+C(c)-C(c+a+b)+C(c+a))
if __name__=='__main__':
 for t in [20,40,80,150,1000000]:
  for a in [0,.02,.05,.1,.2,.3,.4,.5]:
   b0=(1-a)/2
   print(t,a, [round(diff(a,b,1-a-b,b/33,t)/(b+a**3),2) for b in [.01,.05,.1,.2,b0]])
