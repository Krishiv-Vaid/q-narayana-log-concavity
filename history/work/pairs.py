from inner import *
def pairs(h,U,N,m,t,y):
 def e(a,y):
  i=(h-U+y)//2+a
  return A(i,m)*A(h-i,m)*B(U,a)*B(N,(N-U)//2+a+y) if 0<=i<=h else 0
 return e(t,y)+e(U-t,y)-e(t,y+2)-e(U-t,y+2)
for g in range(0,10):
 bad=[]
 for U in range(11):
  N=U+2*g
  for h in range(U+g,U+g+4):
   for t in range(U//2+1):
    for y in range((h-U)%2,U+g+1,2):
     if not pos(pairs(h,U,N,0,t,y)):
      bad.append((U,h-U-g,t,y))
 print(g,len(bad),bad[:6])
