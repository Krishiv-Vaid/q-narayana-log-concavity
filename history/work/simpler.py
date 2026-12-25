from inner import *
def M(h,t,v,m,b):
 return sum(A(i,m)*A(h-i,m)*B(t-2*v,i-b-v)*B(2*h-t,i+b) for i in range(h+1))
if __name__=='__main__':
 for m in [0,1,4,10]:
  bad=[]
  for h in range(1,10):
   for t in range(2*h+1):
    for v in range(t//2+1):
     for b in range(-t+1,(h-t)//2+1):
      if not pos(M(h,t,v,m,b)-Q**(2*(h-t-2*b+1))*M(h,t,v,m,b-1)):bad.append((h,t,v,b))
  print(len(bad),bad[:20])
