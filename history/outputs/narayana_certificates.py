"""Finite certificates for the comparisons in Section 4 of the proof note.
All calculations use lists of integer coefficients, lowest power first.
No positive integer m or row length r is sampled in this verification.
"""
from functools import cache


def add(p, q, scale=1):
    r = list(p)+[0]*max(0,len(q)-len(p))
    for i,c in enumerate(q):
        r[i] += scale*c
    while r and not r[-1]:
        r.pop()
    return tuple(r)


def prod(*args):
    r = (1,)
    for a in args:
        z = [0]*(len(r)+len(a)-1)
        for i,x in enumerate(r):
            for j,y in enumerate(a):
                z[i+j] += x*y
        r = tuple(z)
    return r


def divide(p, q):
    """Exact division by a polynomial with constant term 1."""
    if q[0]!=1:
        raise ArithmeticError("bad divisor")
    out = list(p)
    for i in range(len(p)):
        for j in range(1,min(i+1,len(q))):
            out[i] -= out[i-j]*q[j]
    out = tuple(out[:len(p)-len(q)+1])
    if prod(out,q)!=p:
        raise ArithmeticError("division was not exact")
    return out


def u(n):
    return (1,)*n


def binom1(n):
    return (1,)+(0,)*(n-1)+(1,)


@cache
def B(n,k):
    if k==0 or k==n:
        return (1,)
    return add(B(n-1,k-1),(0,)*k+B(n-1,k))


# Each row gives (i,j,n,y,z,U,V, list of d values in order of s).
cases = [
    (1,1,4,2,0,u(1),u(1),[2]),
    (2,1,7,3,1,u(3),u(1),[1,1]),
    (2,2,8,4,2,u(1),u(1),[3,4,4]),
    (3,2,11,5,3,u(5),u(3),[4,1,1,1]),
    (3,3,12,6,4,u(1),u(1),[2,6,6,5,2]),
    (2,2,10,4,3,B(6,2),u(6),[1,1,1,4]),
    (3,1,10,3,2,u(6),u(1),[2,1,2]),
]


def verify():
    count=0
    for i,j,n,y,z,U,V,ds in cases:
        if not (i>=j>=1 and 0<=z<=y<=n//2 and len(ds)==z+1):
            raise ValueError("invalid comparison")
        for s,d in enumerate(ds):
            a = prod(U,B(n-s,s),B(n-2*s,y-s))
            w = prod(V,B(n-s,s),B(n-2*s,z-s))
            N = len(w)-1+2*(i-j+1)
            if len(a)-1<N:
                raise ArithmeticError("center comparison failed")
            p = add(prod(u(d),a), divide(prod(u(d),w,binom1(i+1),u(2*i+1)),
                                         prod(binom1(j),u(2*j-1))),-1)
            if any(c<0 for c in p):
                raise ArithmeticError("negative coefficient")
            if d>1:
                p += (0,)*max(0,N+1-len(p))
                for x in range(N+1):
                    for w0 in range(x):
                        if x+w0<N and p[x]<p[w0]:
                            raise ArithmeticError("interval test failed")
            count += 1
    print(f"Verified {count} polynomial certificates in {len(cases)} comparisons.")


if __name__=="__main__":
    verify()

