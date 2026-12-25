#!/usr/bin/env python3
"""Supplementary scalar checks and an exact variance regression test."""
from flint import arb, ctx, fmpz_poly
ctx.prec = 160
a = arb
pi = a.pi()
def q(x):
    return a(str(x))
def check(name, x, bound):
    bound = q(bound)
    if not x < bound:
        raise ArithmeticError((name, x, bound))
    print(name, x, "<", bound)
w=q("0.844")
s=(w/2)/(w/2).sin()
check("short arc", q("1.6")/q("3.6").sqrt(), ".844")
check("compact J", a(1).sinh()**2/2, ".70")
check("inverse compact", (q(".032")*w*s*s).exp()/(w/2).cos(),"1.13")
check("inverse fixed", (1+(w/2)**2).sqrt()*(q(".06")*w*(1+(w/2)**2)).exp(),"1.16")
check("cube deficit", 1-(2*pi/w-q(".04")).tanh()**3,".0000023")
check("compact phase", q("2.1")*s*s/66,".034")
check("disk", (w/2).asin()/w, ".52")
check("numerator", 2*(-2*pi/w).exp()/w,".002")
y=(1+(1+4*q(".52")**2).sqrt())/2
check("second moment", q(".52")**2+3*y*(-2*y).exp(),".590")
check("flat tail",q("10.05")*a(-6).exp()/q(".06").sqrt(),".102")
check("phase quotient",q("1.102")/(pi**2*q(".979")**2*q(".694")),".17")
check("first series", a(2)/3/(1-8*(pi/4)**2/30),1)
check("Bernoulli variance deficit",q(".23")-1/(4*q(".225").cosh()**2),0)
check("minimization slope deficit",q(".119")-q(".23")*(2-pi/q("2.3"))+q(".53")*q(".225")**2,0)
check("negative minimum", a(6).log()-(1+q(".238").log())/2,"2.02")
check("numerator pair",sum((q(t).cosh()/q(t)).log() for t in [".73",".955"]),"1.02")
for name,ang,p,threshold in [("low",".54",".27",".756"),("mid",".2025",".045","1.52")]:
    check(name+" deficit",q(threshold)-(1+(q(ang).sin()/q(p).sinh())**2).log()/2,0)
check("log moment deficit",q(".24")-(1-q(".191")+q(".191")*q(".191").log())/2,0)
check("compact weights",(a(1)/2+a(1)/66)*a(1).exp()*(1+(a(4)/66).exp()),"2.90")
check("fixed weights",2*(1+a(1)/25)*a(2).exp(),"15.38")
check("long weights",8*q(".54")*q("1.136")**3/q(".864")**4,"11.4")
R=a(25)
check("general outer",(pi*R+2)*(2*R).sqrt()*16*R*a(-18).exp()*(R/66)**q("-2.6"),".04330")
j=a(32)
check("small outer",6*a(2).exp()*(j+2)*(j+1).sqrt()*(87+80*j)*(5-q(".9")*j).exp(),".00106")
# Independently form central Gaussian coefficients by Pascal recurrence.
row = [fmpz_poly([1])]
for n in range(1,81):
    row = [row[0]]+[row[k]+row[k-1].left_shift(n-k) for k in range(1,n)]+[row[0]]
    if n%2 == 0:
        m=n//2
        coeff=row[m].coeffs()
        moment=sum((2*i-m*m)**2*c for i,c in enumerate(coeff))
        if 3*moment != (2*m+1)*m*m*sum(coeff):
            raise ArithmeticError(("variance",m))
print("Central variance matches exact coefficients for m=1..40")
for H,expected in [(64,742576),(80,1791740)]:
    total=sum(((u+n)//2+1-(h-u)%2)//2
              for h in range(1,H+1) for u in range(h+1)
              for n in range(u+2,2*h-u+1,2) if u or n!=2*h)
    if total!=expected:
        raise ArithmeticError(("coverage",H,total))
    print("Parameter count through",H,"=",total)
