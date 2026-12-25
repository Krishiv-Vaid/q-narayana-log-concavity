from math import *
def pairs(k,l,m):
 for j in range(1,m+1):yield j,m+j
 for j in range(1,k+1):
  yield j,l+j
  yield m+j,m+l+j
def g(v,x,w):return .5*log(1+(sin(w*v/2)/sinh(x*v/2))**2)
def V(v,x):
 if not x:return -v*v/12
 return (v/(2*sinh(x*v/2)))**2
def loss(k,l,m,R,x,w):
 h=lambda v: g(v,2,w)+x*log(sinh(v)/v)
 return sum(h(v/R)-h(u/R) for v,u in pairs(k,l,m))
def var(k,l,m,R,x):
 return 2*sum(V(v/R,x)-V(u/R,x) for v,u in pairs(k,l,m))
if __name__=='__main__':
 for k,l,m in [(33,33,0),(33,33,10),(33,33,20),(33,33,33),(33,33,50),(33,33,66),(33,33,100),(33,1000,0),(33,100,70),(33,10000,1000),(33,80,30)]:
  R=max(2*m,m+k+l)
  print(k,l,m,R,round(var(k,l,m,R,2),2),[round(loss(k,l,m,R,1,w),1) for w in [2.7,3,3.5,4,6,8,10,15,20,30]])
