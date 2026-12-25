"""Exact checks for Rodelet-Causse and Tevlin's Conjecture 2. Python 3.10+.
Run with python3 verify_narayana.py 60 18. No third-party modules.
The optional second argument sets the bound for the refined inequality.
"""
from functools import cache
import sys


def change(p, numer, denom):
    """Multiply p by products of (1-q^s) then divide exactly at constant term."""
    p = p.copy()
    for step in numer:
        p.extend([0]*step)
        for i in range(len(p)-1, step-1, -1):
            p[i] -= p[i-step]
    for step in denom:
        for i in range(step, len(p)):
            p[i] += p[i-step]
        if any(p[-step:]):
            raise ArithmeticError("nonzero remainder")
        del p[-step:]
    return p


def direct(bound):
    # N_0^2 = Gaussian(2m,m)^2. For a fixed r=n-m, move from N_{k-1}^2
    # to N_k^2 by the square of the adjacent ratio. Compute N_{k-1} N_{k+1}
    # directly from N_k^2 using the four consecutive-factor ratios.
    base = [1]
    count = 0
    for m in range(bound-1):
        if m:
            base = change(base, [2*m-1,2*m]*2, [m]*4)
        for r in range(2,bound-m+1):
            square = base
            for k in range(1,r//2+1):
                b = r-k
                square = change(square,[b+1,b+m+1]*2,[k,k+m]*2)
                nums = [k,k+m,b,b+m]
                other = change(square,nums,[s+1 for s in nums])
                if len(square)!=2*m*m+4*k*b+1 or len(other)!=len(square)-4:
                    raise ArithmeticError("degree mismatch")
                if min(square)<0 or any(x<y for x,y in zip(square,other)):
                    raise ArithmeticError(("counterexample",r+m,m,k))
                count += 1 if k==b else 2
    print(f"Ordinary inequality, n <= {bound}: {count} triples including reflections",flush=True)


def refined(bound):
    # Independent evaluation of (117) by Kronecker substitution.
    # Each nonnegative summand has coefficient sum <= N_k(1) <= 4^n:
    # binom(n,k)/binom(m+k,k) <= binom(r,k), by the product formula.
    # Thus every coefficient of either product sum is <= 16^n.
    width = (4*bound+9)//8
    Q = 1 << (8*width)

    @cache
    def f(n):
        return 1 if n==0 else f(n-1)*((Q**n-1)//(Q-1))

    def terms(r,m,k):
        row = []
        for i in range(min(k,r-k)+1):
            p, rem = divmod(f(r)*f(2*m),f(m)*f(i)*f(i+m)*f(k-i)*f(r-k-i))
            if rem:
                raise ArithmeticError("non-polynomial summand")
            row.append(p * Q**(i*(i+m)))
        return row

    def product_at(a,b,h):
        return sum(a[i]*b[h-i] for i in range(max(0,h+1-len(b)),min(h+1,len(a))))

    count = 0
    for n in range(2,bound+1):
        for m in range(n-1):
            r = n-m
            rows = [terms(r,m,k) for k in range(r//2+1)]
            for k in range(1,r//2+1):
                a,b,c = rows[k-1],rows[k],rows[min(k+1,r-k-1)]
                for h in range(2*k+1):
                    val = product_at(b,b,h) - product_at(a,c,h)
                    # A negative coefficient produces a high bit at the first
                    # negative digit. The guard bit prevents false positives.
                    if val<0 or any(x>=128 for x in val.to_bytes((val.bit_length()+7)//8,'little')[width-1::width]):
                        raise ArithmeticError(("refined counterexample",n,m,k,h))
                    count += 1 if k==r-k else 2
    print(f"Refined inequality, n <= {bound}: {count} quadruples including reflections")


if __name__ == "__main__":
    direct(int(sys.argv[1]) if len(sys.argv)>1 else 60)
    refined(int(sys.argv[2]) if len(sys.argv)>2 else 18)

