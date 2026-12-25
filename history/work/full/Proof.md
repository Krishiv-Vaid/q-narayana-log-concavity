# Coefficientwise log-concavity of the q-m-Narayana numbers

**Proposed computer-assisted proof of Conjecture 2 of [Rodelet–Causse and Tevlin](https://arxiv.org/abs/2505.09821).** This research draft includes its numerical certificates. It has not been independently refereed or formalized. All decimals in inequalities denote exact rationals.

## Theorem and strategy

Use $[a]=(1-q^a)/(1-q)$, $f(a)=[a]!$, $B(a,b)=f(a)/(f(b)f(a-b))$ with zero extension in the lower index, and write $\succeq$ for coefficientwise order. For $m\ge0$, $r=n-m\ge2$, let

$$
 N_k=B(2m,m) B(n,k) B(n,k+m)/B(n,m).
$$

**Theorem.** For each $1\le k<r$ one has $D_k=N_k^2-N_{k-1}N_{k+1}\succeq0$.

We use the positive expansion (117) in the cited paper and [Qin, Theorem 1.1](https://arxiv.org/abs/2611.38062) on unimodality of the super Catalan polynomials. The Appendix gives a finite algebraic certificate simultaneous in $m,r$ for the first 32 positions and an initial segment of coefficients at every position. The main proof treats every remaining coefficient by a contour integral. The use of a tilted contour and a positive expansion to estimate complex moduli was motivated by Qin’s proof for the super Catalan polynomials. The quantitative feature is that the contour can be bent at scaled angle 4. Only the short central part needs an estimate of the argument. The outer part is estimated on a circle strictly inside the unit disk.

For reproduction, extract the accompanying archive and run `sh run.sh` on a platform with IEEE binary64 and a C++17 compiler supporting checked 128-bit integer arithmetic. Sections 5–8 describe the interval tests, their mathematical justification and the rounding allowances. The Appendix explains the separate integer verifier.

## 1. Reduction to the coefficient range used in the integral

Let $l=r-k$ and suppose $k\le l$ by symmetry. By the Appendix we may assume $k\ge33$, and $D_k$ has nonnegative coefficients below $65m+2113$. Set $P=N_k^2$, $Q=N_{k-1}N_{k+1}$ and $d=m^2+2kl$. The polynomials $P,Q$ are palindromic of degrees $2d,2d-4$. With the ordered list $\mathcal A=(k,l,m+k,m+l)$, retaining repetitions,

$$
 N_k=B(2m,m)\prod_{j=1}^k\frac{[l+j][m+l+j]}{[j][m+j]},
 \qquad Q/P=\prod_{a\in\mathcal A}\frac{[a]}{[a+1]}=:E .
\tag{1}
$$

Test the following two polynomials $F=P H$ through degree $d$, using the first for the lower half and the second for the reversed upper half. Here $j(a)$ counts occurrences preceding the indicated occurrence of $a$.

$$
\begin{aligned}
 H_- &= q^{-k}(1-E)=\sum_a\frac{q^{a-k}}{[a+1]}\prod_{b\prec a}\frac{[b]}{[b+1]},\\
 H_+ &= 1-q^4E=\sum_a\frac{q^{j(a)}}{[a+1]}\prod_{b\prec a}\frac{[b]}{[b+1]} .
\end{aligned}
\tag{2}
$$

These are telescoping identities. In particular $D_k$ vanishes below $k$. It suffices to test $1056\le s\le d$ in $F$. Indeed if $s<1056$ and $k\le1056$, $s+k<2113$. If $s<1056<k$, work modulo $q^{s+1}$ in (2). Then $H_-=(1-q)(1+q^{l-k})(1+q^m)$ and the product in (1) after $B(2m,m)$ reduces to $\prod_{j=1}^k((1-q^j)(1-q^{m+j}))^{-1}$, so $1-q$ cancels. For $H_+$ use $F=(1-q^4)P+q^4D_k$. Each summand of (A1) in the Appendix is symmetric unimodal after its shift with center $(m^2+kl+ni)/2$. Hence $P$ is increasing through $m^2+kl\ge1089$.

Choose $t=e^{-\lambda}$, $\lambda\ge0$, such that $tP'(t)/P(t)=s$. The mean increases continuously from 0 to $d$ since its derivative in $\log t$ is the variance. The denominator exponents of $N_k$ are the two prefixes $1,\ldots,k$ and $1,\ldots,m+k$. Thus if $\lambda>0$,

$$
 s\le4\sum_{j\ge1}\frac{j}{e^{j\lambda}-1}\le\frac{2\pi^2}{3\lambda^2}
$$

by decreasing integral comparison. Use the scale and coordinates

$$
 R=\min(\max(2m,n),2/\lambda),\qquad x=R\lambda,\qquad h=1/R,\qquad
 a=m/R,\quad b=k/R,\quad c=l/R.
$$

Take $2/0=\infty$. We have $R\ge25$, $0\le x\le2$, $c\ge b$, and $\max(2a,a+b+c)\ge1$. Call the case $R=\max(2m,n)$ compact. Here $R\ge66$ and all indices in (1) divided by $R$ are at most 1. Otherwise $x=2$.

## 2. Integral estimates needed

Put $z=t e^{iw/R}$, $V=R^{-2}(t\,d/dt)^2\log P(t)$, $u=w\sqrt V$ and $\Phi(w)=e^{-isw/R}P(z)/P(t)$. We establish the following bounds in Sections 4–7.

$$
\begin{aligned}
 &3.6\le V\le 2R,\\
 &|\Phi(w)|\le\exp(-\min(.32Vw^2,5.5+.03V)) &&(0\le w\le4),\\
 &|\Phi(w)|\ge e^{-.63Vw^2},\qquad
 |\arg \Phi(w)|\le .33 Vw^3 &&(0\le w\le .9).
\end{aligned}
\tag{3}
$$

The argument is taken continuously from zero. Integrate $F(z)z^{-s}$ on the circle of radius $t$ up to $w=4$. Continue radially to radius $e^{-2/R}$ and then along that circle to angle $\pi$. Complete the contour by conjugation. The radial part has zero length unless the parameters are compact. We normalize by $F(t)t^{-s}$, positive by (2), and use the logarithmic differential $R\sqrt V\, dz/(iz)$, equal to $du$ on the circular parts. By Cauchy's formula it suffices that the real part of the normalized upper path integral be positive. Section 7 bounds the absolute contribution after $w=4$, including the radial segment, by **0.06**.

## 3. The multiplier and the central integral

Divide each summand in (2) at $z$ by its value at $t$. Their weighted mean with the positive real weights from (2) is $H(z)/H(t)$. Write $S(w)=(w/2)/\sin(w/2)$ with $S(0)=1$. For $0\le w\le4$ each normalized summand has modulus bounded by

$$
 A(w)=\max\{1.18 S(w)e^{.032 w S(w)^2},\
 \sqrt{1+w^2/4}\,e^{.06w(1+w^2/4)}\}.
\tag{4}
$$

The following estimates justify this bound. The normalized inverse of a bracket of length $pR$ has modulus at most $\sqrt{1+w^2/4}$ at $x=2$, using $|1-z|/(1-t)\le\sqrt{1+w^2/4}$ and $|1-z^{pR}|\ge1-t^{pR}$. In the compact case use
$\sinh(xp/2)/(xp/2)\le\sinh(1)<1.18$ and $\sin(wp/2)/(wp/2)\ge1/S(w)$ in the squared modulus formula
$|1-e^{-p(x-iw)}|^2=4e^{-px}(\sinh^2(px/2)+\sin^2(pw/2))$.
For consecutive bracket ratios, the log of the normalized ratio in absolute complex value is bounded by $hw$ times the supremum of $|J'|$, $J(y)=y/(e^y-1)$, along $y=p(x-iw')$ for intermediate $p$ and $0\le w'\le w$. This follows by differentiating the logarithm first in $p$, then in $w'$. The derivative numerator is $-y^2\int_0^1 v e^{vy}\,dv$. For real $y\ge0$, $|J'(y)|\le1/2$ by $\sinh y\ge y$. Comparison with this real bound yields $\frac12(1+w^2/4)$ at $x=2$ and $.70 S(w)^2$ in the compact case by the same squared modulus formula. Limits apply at zero. There are at most three preceding ratios, which proves (4).

For $w\le1.6/\sqrt{3.6}<.844$, each modulus lies in $[.999,1.2]$. For the upper bound, in the compact case the inverse bracket is at most $\sec(w/2)$ by projection, and at $x=2$ use (4)'s second expression. For the lower bound the inverse is at least 1. Normalized consecutive ratios have modulus at least 1 while the larger length $pR$ satisfies $pw\le2\pi$, since $|\sin(pw/2)|/\sinh(px/2)$ decreases up to that point. Beyond it $x=2$ and each ratio is at least $\tanh(2\pi/.844-h)$ by the same modulus formula, sufficient even after cubing.

The weighted root mean square of the arguments of the normalized summands is at most $1.04w$. To verify this, in the compact case the argument of a bracket of length $a'+1$ lies between 0 and $a'w/(2R)$ by pairing the decreasing weights. The shift of $H_-$ thus gives absolute argument at most $w$ before the preceding ratios, whose contribution is at most $3(.70)S(.844)^2w/66<.034w$. The shift of $H_+$ is at most $3hw$. At $x=2$ the bracket normalized at $t$ is within $w/2$ of 1 by the mean of a truncated geometric variable. Its argument is at most $.52w$ in absolute value and nonnegative. For the sign this is immediate up to $pw=\pi$ by summing sines. Beyond that, the argument of $1/(1-z)$ is at least $.4w$ by the arctangent formula ($h\le.04$), whereas the numerator has argument at most $\arcsin(e^{-2\pi/w})$. The preceding ratios contribute at most $.071w$. For $H_+$ this suffices. For $H_-$ write $d'=(a'-k)/R$. Before the preceding ratios the absolute argument is at most $\max(d',.52)w$. Each weight relative to the first is at most $e^{-2d'}$, so the squared mean divided by $w^2$ is bounded by
$.52^2+3\sup_{y\ge0}(y^2-.52^2)_+e^{-2y}<.68$.
Adding $.071$ to the root gives the claimed estimate.

Using $\cos v\ge1-v^2/2$ and the triangle inequality in weighted quadratic mean, the contribution through $u=1.6$ is at least

$$
\int_0^{1.6}\left(.999 e^{-.63u^2}
-\frac{.6}{3.6}e^{-.32u^2}(.33u^3+1.04u)^2\right)du>.705.
$$

The absolute contribution from there through $w=4$ is at most

$$
\int_{1.6}^\infty A(\min(u/\sqrt{3.6},4))e^{-.32u^2}\,du
+\sqrt V e^{-5.5-.03V}\int_0^4 A(w)\,dw
<.420+.102 .
$$

The program **integrate.cpp** bounds these integrals by endpoint rectangles of width $.001$, using monotonicity of the individual factors. The first tail after 15 is less than $10^{-25}$ by Gaussian integration. The maximum of $\sqrt V e^{-5.5-.03V}$ is $e^{-6}/\sqrt{.06}$. With the outer bound this gives a positive margin of at least $.705-.420-.102-.060=.123$. It remains to prove the estimates used above.


## 4. Local estimates for short factors

The following signed sum includes the mesh factor $h$. For $p$ running through positive multiples of $h$, write $[u,v]_h f=h\sum_{u<p\le v}f(p)$ and

$$
 \mathcal D f=[0,b]_h f+[0,a+b]_h f-[a,2a]_h f
 -[c,c+b]_h f-[a+c,a+c+b]_h f .
\tag{5}
$$

The positive intervals correspond to denominator indices of (1). Each factor has an ordered pairing of denominator and numerator, with the latter at least the former. In scaled units the pairs are $(p,p+a)$ for $0<p\le a$, and $(p,p+c),(a+p,a+p+c)$ for $0<p\le b$.

For $x=2$ put
$$
 v(p)=\frac{p^2}{4\sinh^2 p},\quad
 G(p,w)=\frac12\log\left(1+\frac{\sin^2(pw/2)}{\sinh^2p}\right),\quad
 J_0(p,w)=\sum_{j\ge1}\frac{e^{-2jp}}{j}(jpw-\sin(jpw)).
$$

Then $V=2\mathcal D v/h$, $-\log|\Phi|=2\mathcal D G/h$ and the absolute centered argument is $2|\mathcal D J_0|/h$ by expanding logarithms. In particular $V\le 4R\int_0^\infty v(p)dp=R\pi^2/6$ by monotonicity and geometric expansion. For compact parameters $V$ is at most its value at $x=0$, as proved next. This is at most $2R$ by summing the pair variance $(p_{\rm upper}^2-p_{\rm lower}^2)/12$ with multiplicity two over at most $2R$ pairs.

Here is an elementary alternative for all pairs contained in $[0,1]$ and all $0\le x\le2$. Use the product for $\sinh z/z$ over its imaginary zeros. With $\xi=x-iw$, the centered bracket quotient log, up to constant and linear terms, is a sum over $j\ge1$ of integrals of

$$
 B_t(\xi)=\frac{\xi^2}{1+t\xi^2}
$$

in $t$ from $(p_{\rm lower}/(2\pi j))^2$ to $(p_{\rm upper}/(2\pi j))^2$. This follows by differentiating $\log(1+t\xi^2)$ in $t$. Differentiation and summation are valid by uniform convergence on the compact domain in use. Write $A=tx^2$, $B=tw^2$, $D_0=(1+A-B)^2+4AB$. The variance integrand $B_t''(x)=2(1-3A)/(1+A)^3$ decreases with $x$. The ratio
$$
 \frac{\Re(B_t(x)-B_t(x-iw))}{w^2 B_t''(x)/2}
 =\frac{(1-3A-B)(1+A)^2}{(1-3A)D_0}
$$
is at least $.64$ up to $w=4$. Indeed $A\le.102$, $B\le.406$, so it is at least $(1-B/.694)/(1-1.47B+B^2)\ge.64$. Up to $w=.9$ it is at most $1/(1-B)^2<1.26$. The centered imaginary part divided in modulus by $w^3 B_t''(x)$ is
$$
 \frac{xt|2-2A-B|(1+A)}{D_0(1-3A)}<.33\qquad(0\le w\le .9).
$$
These give (3) in the compact case once the variance lower bound has been tested at $x=2$. They also apply separately to the central Gaussian block when $2a\le1$.

## 5. Local interval certificate at x = 2

The program **local.cpp** checks lower bounds on the signed sum (5). It treats real scales, including the small variations allowed by the discrete endpoints. It checks the following tests, in order.

| Mode | Function tested by $\mathcal D$ | Required lower bound |
|---|---|---|
| 0 | $v$ | $1.8h$ |
| 1 and 2 | $.33v\mp J_0/w^3$ | $0$ through $.9$ |
| 3 | $.63v-G/w^2$ | $0$ through $.9$ |
| 4 | $G/w^2-.32v$ | $0$ through $4$, or mode 5 succeeds |
| 5 | $G-.03v$ | $2.75h$ |

Thus mode 4 with its alternative gives exactly the minimum in (3). In particular the factor of two in the conversion $-\log|\Phi|=2\mathcal D G/h$ turns $2.75h$ into $5.5$. All quotients at zero use limits.

### Cell bounds

Take $D=2048$, and divide the scaled index into cells $[p,q]$ of length $1/D$, with angular intervals $[w,W]$ of length $1/40$. Write $v_-=v(q)$ and $v_+=v(p)$. The function $s(y)=\sin(y)/y$ decreases up to $\pi$. Beyond that the code bounds $|s|$ by using the Lipschitz bound 1 for sine about the midpoint of $[pw/2,qW/2]$, and dividing by the endpoint bounds for the argument. With $s_-,s_+$ bounds for $|s|$, the lower and upper bounds for $G/w^2$ over the cell are

$$
 \frac{\log(1+W^2v_-s_-^2)}{2W^2},
 \qquad \frac{\log(1+w^2v_+s_+^2)}{2w^2}.
$$

For the phase define $T_j(p)=p^j\sum_{d\ge1}d^{j-1}e^{-2dp}/j!$. The global alternating Taylor bounds for sine give
$T_3-W^2 T_5\le J_0/w_{\rm actual}^3\le T_3-w^2T_5+W^4 T_7$.
The formulas used for $T_3,T_5,T_7$ follow by differentiating a geometric series. They are $v^{j/2}$ times, respectively,

$$
 \frac{\cosh p}{3},\quad
 \frac{2\cosh(3p)+22\cosh p}{120},\quad
 \frac{2\cosh(5p)+114\cosh(3p)+604\cosh p}{5040}.
$$

These positive increasing factors are bounded separately from the decreasing powers of $v$.

### Summation and subdivisions

Use integer box endpoints $a_0,A_0,b_0,B_0$ in units $1/D$ for $a,b$. Cap each variable at 16, with the last cell also representing all larger values. For a box,
$$
 h\le h_0=\min(.04,B_0/(33D)),\qquad
 c\ge c_0=\begin{cases}
 b_0/D & A_0\ge D/2,\\
 \max(b_0,D-A_0-B_0)/D& A_0<D/2 .
 \end{cases}
$$

Choose the first of $1,3,6,10,15,20,25,30,36,42,50,60,70,82$ at least $Dh_0$, denoted $H$. A mesh sum is the integral over the same interval of the function evaluated at the next mesh endpoint. Consequently lower and upper step functions for it are obtained by taking the minimum and maximum of the cell bounds over the current cell and the next $H$ cells. Their prefix integrals are **pl** and **pu**. For intervals starting at $c$ and $a+c$, use the nonnegative decreasing upper envelope over all cells to the right (**env**). This permits substitution of the smallest possible start and the largest possible length.

Use the minimum lower prefix over the possible ends, and the maximum upper prefix at $2a$ minus the minimum upper prefix at $a$. For boxes wider than 32 cells the shortcuts use the bounds $-1/4\le f\le1$ for the test functions, immediate from the cell formulas (in particular $J_0/w^3\le T_3\le1/24$). The outer intervals beyond 16 have negligible mass. For $p\ge16$, $v\le1.001p^2e^{-2p}$, $G\le2.001e^{-2p}$, $G/w^2\le v/2$, $T_3\le .168p^3 e^{-2p}$. All test functions there are smaller than $10^{-9}$ in modulus, with total absolute right sum beyond 16 below $10^{-9}$ per interval by decreasing integral comparison. The envelope has a $10^{-9}$ floor. For a clipped start at 16 the omitted part has the same tail bound.

For $a\le460/D$ and $b\le92/D$ use Section 4 for the central block. In the other two blocks each lower argument is at most $552/D$ and each upper one is at least $1496/D$. The program uses the first 553 cells and the envelope from cell 1495, with indices starting at zero. It verifies that each pair difference is at least $3.6/132$ for mode 0 and is nonnegative in the other tests, allowing alternatively a difference of at least $5.5/132$ in mode 5. There are $2k\ge66$ such pairs. Both blocks use the same alternative. The central block also satisfies the auxiliary inequality for mode 5 whenever $.32w^2\ge.03$. For smaller $w$ use mode 4, since the mode 5 pair bound would be impossible ($G\le w^2/8$).

All other boxes are bisected on the longer side until the required inequalities hold with a margin exceeding $10^{-5}$ or a failure is reported. The margin concerns the sums including $h$, except for the small-box test where it concerns each pair. No assertion about larger indices is inferred by extrapolation.


## 6. The outer bound for individual factors

Here use (5) also for $N_{k'}$ with $k'=\min(j,r-j)$, $j=k,k-1,k+1$, so $k'\ge32$. Redefine $b=k'/R$, $c=(r-k')/R$ just in this section. Put
$$
 C(p)=\log(\sinh(p)/p),\qquad L(p)=\log\coth p,\qquad
 U(w)=h^{-1}\mathcal D(G(\cdot,w)+\epsilon C),
$$
where $\epsilon=1$ in the compact case, 0 otherwise. For $4\le w\le\pi R$ the bound we need is

$$
 U(w)\ge 9+1.3\log(R/66).
\tag{6}
$$

This holds except possibly in the small parameter box $a\le460/D$, $b\le92/D$, where we give a different estimate below.

### 6.1 Certificate for (6)

The program **proof.cpp** uses boxes as in Section 5, here capped at 12, with
$h\le h_0=H_0/D$, $H_0=\min(82,\lceil B_0/32\rceil)$.
It checks the lower bound $h_0(9+1.3\log(1/(66h_0)))+10^{-5}$ for the signed sum including $h$, sufficient since the target increases in $h$ on this interval. Beyond 12 the noncompact tail of $G$ is bounded by $L(p)<2.001 e^{-2p}$, giving total error below $10^{-8}$. Compact intervals end by 1. The compact domain has $a\le1/2$, $a+2b\le1$.

**Intermediate angles.** For $4\le w\le85$ subdivide at spacing $.025$ through 6 and $.25$ thereafter. For a slab $[w,W]$ and a mesh cell starting at $p$, use $q=p+(H+1)/D$ where $H$ rounds $H_0$ upward to the list in Section 5. The minimum of $|\sin(zy/2)|/\sinh y$ on $w\le z\le W$, $p\le y\le q$ occurs at a corner unless an interior zero is possible. Indeed in a single lobe absolute sine is concave and the denominator is positive convex in $y$. A ratio of this kind is bounded below by its endpoint minimum. Apply the same argument in $z$. At $p=0$ use the limit, with $qW/2<\pi$. Use the lower bound zero if the angular interval can meet a sine zero away from zero. This gives lower prefix integrals for $G$, adding $\epsilon C(p)$ in each cell.

For the subtracted intervals use the decreasing majorant
$$
 \tfrac12\log(1+(\sin(\min(\pi/2,Wy/2))/\sinh y)^2)+\epsilon C(y).
$$

Without $C$ this is decreasing by monotonicity of sinc on the first quadrant. With $C$ and $y\le\pi/W$ its square-exponential is
$(\sinh y/y)^2+(\sin(Wy/2)/y)^2$. The derivative of the first term is at most $y$ for $y\le\pi/4$ by its series. For $0\le z\le\pi/2$, $-(\sin z/z)'=\int_0^1 v\sin(vz)\,dv\ge2z/(3\pi)$, so the derivative of the second term is at most $-8(W/2)^4y/(3\pi^2)$. On the rest of $[0,1]$ the majorant is $\log(\cosh y/y)$, again decreasing. Thus one can use left rectangles, the smallest possible starts and largest lengths for the last two intervals of (5), and enlarge $[a,2a]$ to the box endpoints. Any extension beyond 1 for compact parameters only adds nonnegative terms to the upper bound.

**Large angles.** The following test applies for $w\ge T$, with $T=85$ for all boxes and $T=40$ on $a\ge550/D$ or $b\ge245/D$. The code runs additional trees starting at these two boundaries, so the intermediate test can stop at 40 on these subsets.

Let $\theta=w/R$. Concavity in $\sin^2(j\theta/2)$ gives
$$
 G(jh,w)\ge L(jh)\sin^2(j\theta/2).
$$
The infinite cosine sum obeys
$$
 h\sum_{j\ge1}L(jh)\cos(j\theta)\le\frac{\pi}{2w}.
\tag{7}
$$
Indeed expand $L(y)=2\sum_{d\ge1,\ d\ {\rm odd}}e^{-2dy}/d$. For $z>0$ and $0<\theta\le\pi$,
$$
 \Re\frac1{e^{z-i\theta}-1}\le\frac z{z^2+\theta^2}.
$$
After clearing denominators this requires
$(z^2+\theta^2)(\cos\theta-e^{-z})\le2z(\cosh z-\cos\theta)$.
When the left side is positive, $\theta<\pi/2$ and $1-\cos\theta\ge.4\theta^2$, giving $\theta^2<2.5z$. The left side is at most $z^3+z\theta^2-.4z^2\theta^2$, and the right side is at least $z^3+z\theta^2-z\theta^4/12$. Summing the resulting bounds gives (7) by
$\sum_{d>0,\ d\ {\rm odd}}1/(d^2+y^2)=\pi\tanh(\pi y/2)/(4y)$, obtained by logarithmic differentiation of the product for $\cosh$.

For a prefix ending at $p$, the omitted cosine tail has absolute scaled sum at most $h L(p)/(2\sin(\theta/2))$ by the geometric series in the expansion of $L$, using
$|1-\rho e^{i\theta}|\ge2\sqrt\rho\,\sin(\theta/2)$.
This is at most $L(p)(1/T+h/2)$, since $\csc z\le1/z+1$ on $(0,\pi/2]$. By convexity, the right sum for $L$ through $p$ is at least
$$
 \int_h^p L(y)\,dy+\frac h2(L(h)+L(p)).
$$
This expression decreases with $h$ and increases with $p\ge h$ for $h\le82/D$. For the latter use $-L'(p)/L(p)\le 2/(1-e^{-4p})\le 2+1/(2p)$ from its exponential expansion. Thus, if the lower box endpoint $p_0\ge h_0$, use half the nonnegative part of
$$
 \int_{h_0}^{p_0}L(y)\,dy+\frac{h_0}2(L(h_0)+L(p_0))
 -1.571/T-L(p_0)(1/T+h_0/2).
$$
Otherwise use zero. Add $\epsilon\int_0^{p_0} C(y)\,dy$ in either case. These lower integrals use right rectangles for $L$ and left rectangles for $C$.

For the negative intervals $[s,t]$ use the smaller of the two upper bounds
$$
 \int_s^t (L(y)+\epsilon C(y))\,dy,\quad
 \int_s^t\left(\tfrac12\log(1+.5/\sinh^2 y)+\epsilon C(y)\right)dy+
 \frac{1/T+h_0/2}{\cosh(2s)}.
$$
The second follows by the tangent line at sine-square $1/2$, whose oscillating term is $-\cos(j\theta)/(2\cosh(2jh))$, and summation by parts on that interval. Both integrands decrease on the range in use, as is seen directly by differentiation. Use left rectangles, with the first cell bounded by $(\log D+1.001)/D$ by integrating $-\log y+.001$. Interval starts and lengths are treated as in the intermediate test.

### 6.2 The small parameter box

In this box $a<.225$, $b<.045$, $c>.73$, $a+c>.955$. We claim
$$
 U(w)\ge .45 k'+.03ma^2-2.5
 +.32 k'\,\mathbf{1}_{w\ge85}\log\min(w/85,.045/b).
\tag{8}
$$

First consider just $B(2m,m)$. Its contribution to $U$ is at least $.03ma^2-2.5$. For $aw\le2.3$ use the pair calculation of Section 4, now with $A\le.021$, $B\le(4.6/(2\pi))^2<.537$. The real-part ratio is still at least $.64$, by substituting these bounds in the rational expression there. Indeed it is bounded below by $(1-B/.937)/(1-1.87B+B^2)$. The variance at $x=2$ is at least $.85$ times its value $(m+1)a^2/6$ at zero. The cost from $C$ is at most $(m+1)a^2/3$, by integrating that variance twice. These give the assertion since $w\ge4$.

For $aw>2.3$, take $2m$ independent Bernoulli variables with odds $\exp(-2(j-(2m-1)/2)/R)$ for $j=0,\ldots,2m-1$. Conditional on their sum being $m$, the characteristic function of the sum of their indices, up to a phase, equals the normalized Gaussian binomial at radius $e^{-2/R}$ by the finite binomial theorem. The count is symmetric unimodal by pairing opposite indices (each pair gives a symmetric unimodal three-term distribution). Its variance is at most $m/2$, so by Chebyshev its central probability is at least $.75/(2\sqrt{2m}+1)>1/(6\sqrt m)$.

Each Bernoulli variance is at least $.23$. Fourier inversion to select the count gives a modulus bound of
$$
 6\sqrt m\,\exp\{- .23(2m-1/\sin(\theta/2))\}.
$$
Indeed the joint modulus is bounded by $\exp(-.46\sum_j\sin^2((v+j\theta)/2))$ for every count angle $v$. Sum the cosines geometrically. Now $1/\sin(\theta/2)\le\pi m/2.3$. Subtracting $\log(6\sqrt m)$ and the same $C$ cost from $.23m(2-\pi/2.3)$ gives at least $.03ma^2-2.5$ by elementary minimization. The case $m=0$ is immediate.

For each pair of remaining numerator indices the cost is at most
$\log(\cosh(.73)/.73)+\log(\cosh(.955)/.955)<1.02$, also valid without $C$ using $L$. For $4\le w\le9$ both denominator terms have $G>.75$ since their arguments $p$ are at most $.27$ and $\sin(2p)/\sinh p$ is decreasing there. For $9\le w\le85$ the first alone has $G>1.49$ since $p\le.045$ and $\sin(wp/2)\ge\sin(9p/2)$.

For $w\ge85$ set $z=wb=k'\theta$. If $z\le\pi$ the first denominator average is at least $\log(w/\pi)-.001$ by $\sin y\ge2y/\pi$. Otherwise use
$$
 G(jh,w)\ge\sin^2(j\theta/2)\left(\log(1/b)+\log(k'/j)\right).
$$
For $\pi<z\le2\pi$ the average of the sine-squares is at least $1/2$ by the exact sum $k'/2+1/4-\sin((k'+1/2)\theta)/(4\sin(\theta/2))$ after dividing the sum by $k'$. For $z>2\pi$ it is at least $.42$ since every prefix of length $s$ has sum at least $(s-1/\theta)/2$ by the geometric formula and the cosecant bound above. Integrating this last prefix bound with weight $dy/y$ from 1 to $k'$ using $s=\lfloor y\rfloor$ shows that the average contribution of $\log(k'/j)$ is at least
$(1-e+e\log e)/2>.24$ where $e=1/k'+1/z$. These bounds give (8), using $\log(1/.045)>3.10$.


## 7. Transferring the outer estimates to the contour

In this section each $U$ uses its own reflected position as in Section 6, so $b$ in (8) is always that reflected position divided by $R$. For a polynomial $N_j$ of degree $d_j$, write its centered modulus as $|N_j(z)|\,|z|^{-d_j/2}$. On the outer circle, (1) gives exactly $e^{-U(w)}$ for the ratio of this centered modulus to the centered value on the positive axis at 1 in the compact case, and at $t$ otherwise. Indeed $G$ is the angular log change of a single Euler factor, and $C$ is the centered real log change of the corresponding unnormalized bracket numerator at radius $e^{-2/R}$ relative to radius 1. The factors common to all brackets cancel. The centered value on the positive axis at $t$ is at least that at 1 by symmetry and positivity.

On the compact radial segment the centered modulus is bounded by its value at the inner end. To see this, use the representation by $B_t$ from Section 4 with $w=4$ and real coordinate $y$ varying from $x$ to 2. For $t\le1/(4\pi^2)$,
$$
 \partial_y\Re B_t(y-4i)
 =\partial_t\frac{2yt(1+t(y^2+16))}{(1+t(y^2+16))^2-64t}\ge0 .
$$
In fact the numerator of the last derivative after removing $2y$ is $1+2tL_0+t^2 L_0(L_0-64)$ with $L_0=y^2+16\le20$, bounded below by $1-20\cdot64/(4\pi^2)^2>0$. Thus (6) or (8) at $w=4$ controls the entire radial segment.

Here is the normalization explicitly. Let $X$ be the current radial coordinate, so $x\le X\le2$. For $P$ the extra radial factor after dividing by $P(t)t^{-s}$ is $\exp((s-d)(X-x)/R)\le1$. For $Q$ the corresponding exponent uses $s-d+2$, with extra factor at most $e^{4/R}$, and $Q(t)/P(t)\le1$. The monomial $q^{-k}$ costs at most $e^{2k/R}$, while $q^4$ costs at most 1.

If $k\le R$ use (2) in the form $F=q^{-k}(P-Q)$ or $P-q^4Q$. By $1/H(t)\le[k+1]_t\le k+1$ and $2|uv|\le |u|^2+|v|^2$ for the factors of $Q$, the normalized modulus is bounded by a sum of squared attenuation factors $e^{-2U(w)}$ with nonnegative weights totaling at most
$$
 (k+1)e^{2k/R}(1+e^{4/R}).
$$
In the compact case $k/R\le1/2$. In the noncompact case $X=x=2$, so replace $e^{4/R}$ by 1. In both cases the bound is below $16R$.

If $k>R$ we are in the noncompact case. Use (2) term by term at radius $e^{-2/R}$, with $|1-z|\le2$, $|1-z^{a'+1}|\ge1-e^{-2}$ for $a'\in\mathcal A$, and $1/H(t)\le(1-e^{-2/R})^{-1}\le R/2+1$. Thus the multiplier costs at most
$$
 4\frac{2}{1-e^{-2}}\left(\frac{1+e^{-2}}{1-e^{-2}}\right)^3(R/2+1)<16R .
$$
Only $P$ occurs in this bound.

Consequently the contribution subject to (6), including the radial segment of scaled length at most 2 before multiplication by $\sqrt V$, is at most
$$
 (\pi R+2)\sqrt{2R}\,16R\,e^{-18}(R/66)^{-2.6}<.045
 \qquad(R\ge25).
$$

If a term uses (8), write $j=k'$ for its reflected position. Then $k\le j+1$, $j\ge32$, $k/R\le.045+1/R$ and the total weights in the estimate with $k\le R$ are below $2e^2(j+2)$. Also $V\le k+ma^2$ for the original $P$ in this case. Indeed the central contribution is at most $(m+1)a^2/3$ by the compact pair computation for $2a<1$. Each of the $2k$ remaining pairs contributes at most $1/4$ before doubling, by the formula for $v$ or the compact zero-tilt bound. Hence $\sqrt V e^{-.06ma^2}\le\sqrt{j+1}$. The integral of the extra power from (8) beyond 85 in the variable $w$ is at most
$$
 \frac{85}{.64j-1}+\pi R(.045/b)^{-.64j}<80j .
$$
This follows by splitting the minimum and using $R\ge j/.045$. Thus even allowing three terms the bound is
$$
 3\sup_{j\ge32} 2e^2(j+2)\sqrt{j+1}(87+80j)e^{5-.9j}<.002
$$
by monotonicity. Together these bounds are less than $.060$ as required. This closes the integral argument.

## 8. Numerical conventions and checks

The source files implement deterministic subdivisions. They can also be read as pseudocode in real arithmetic. The only tests that accept boxes require slack $10^{-5}$, with a separate tail allowance already described. Here are details of the arithmetic error budget to distinguish enclosure checks from floating-point samples.

* Use binary64, round to nearest, contraction off, as in **run.sh**. The input coordinate grids except the angles are dyadic. The slab endpoints in units of $1/40$ have absolute conversion error below $3\cdot10^{-14}$. The mesh ceilings are taken by integer comparisons. Standard operations and square root have relative error at most $2^{-53}$ on nonzero normal results. No subnormal values are needed. A minimum or maximum of approximate inputs inherits the largest absolute input error.
* **elementary.hpp** uses explicit series. Sine uses the nearest multiple of $\pi$ then degree 25 on $|y|\le1.571$. The absolute series remainder is at most $1.571^{27}/27!$. The argument before reduction is below 520, with reduction error below $10^{-12}$, including input rounding. The total sine error is below $2\cdot10^{-12}$ (Horner roundoff is bounded by $60\cdot2^{-53}\sinh(1.571)$). The zero crossing test widens the angular range by $10^{-10}$. When the first endpoint is zero the other endpoint is below 2. Exponential uses degree 20 on $[0,1]$ with remainder at most $e/21!$, followed by at most seven squarings and possibly one reciprocal. The initial relative error is below $5\cdot10^{-15}$, hence the final relative error is below $10^{-12}$. The direct odd series for $\sinh$ on $[0,1]$ avoids cancellation. Both hyperbolic functions have relative error below $4\cdot10^{-12}$ for the arguments used. Logarithm reduces to $2\operatorname{atanh}u$ with $0\le u\le1/3$, through degree 39, with error below $2(1/3)^{41}/(41(1-1/9))$ before rounding. Including rounding and the exponent times $\log 2$, its error on the supplied positive machine inputs is below $10^{-12}$.
* In the outer tables all nonzero arguments dividing a sine are at least $1/2048$ before taking $\sinh$. The derivative of $\tfrac12\log(1+y^2)$ is bounded by $1/2$, and a relative change in $y$ affects that expression by at most the corresponding absolute log change. Thus $10^{-8}$ per integrand value suffices. The compact cost and the far table functions use positive ratios and logs and have errors below $10^{-9}$. In the local tables the smallest nonzero argument in a sinc denominator is $1/(2048\cdot80)$, but when it is below $.01$ the sine routine needs no range reduction, so the sinc relative error there is below $10^{-12}$. For arguments at least $.01$ the absolute sinc error is below $3\cdot10^{-10}$. In evaluating $\log(1+y)/w^2$ the nonzero $w$ is at least $.025$ and the effect of rounding the sum and log is below $2\cdot10^{-9}$ after division. Changes in $v\,s^2$ are amplified by at most 1 for this quotient. The $T_j$ formulas involve only positive products with relative errors below $10^{-9}$ before the signed combinations. Their magnitudes on the cells are below 1, as follows also from $p^j\sum d^{j-1}e^{-2dp}/j!$ by comparison with the integral plus the maximum summand for $p\le1$ and the explicit hyperbolic formulas for $p\ge1$. The cell endpoint substitutions change each such positive product by a factor at most $e^{7/2048}$ relative to using a common endpoint. The local integrand error allowance $10^{-8}$ therefore suffices as well.
* Each prefix integrates at most 16 units of length. Accumulation of at most 32768 terms bounded by 10 before division by 2048 introduces absolute error below $10^{-9}$ per prefix, by the standard bound $Nu/(1-Nu)$ times the absolute sum, $u=2^{-53}$. Even 12 prefix errors of $16\cdot10^{-8}+10^{-9}$ plus the tail, elementary endpoint and comparison errors fit within $4\cdot10^{-6}$. The integration program only needs errors below $10^{-4}$ and uses a smaller argument range and no small divisors other than the removable sine ratio. The separate algebraic certificate uses integer arithmetic.

### Reproduction record

The run accompanying this draft gave the following cumulative counts and bounds.

| Program | Result |
|---|---|
| integrate.cpp | Main lower sum 0.70645360, Gaussian upper sum 0.41786774, envelope integral upper sum 10.02223380 |
| local.cpp | 63,921 visits through variance, 75,734,715 through mode 1, 79,435,620 through mode 2, 113,836,959 through mode 3, 161,594,748 through mode 4 with its alternative |
| proof.cpp | 2,412 and 148,340 through the two noncompact stages, 150,692 and 277,390 through the compact stages |
| verify_layers.cpp | 742,576 successful algebraic certificates |

These are subdivision visits or certificate counts, not counts of sampled conjecture instances.

## Appendix. Exact reduction for the first 32 positions

This appendix uses local notation, with $\ell=r-k$ in place of $l$. In particular $H$ and $h$ from the contour argument are no longer in use. We prove, simultaneously for all $m,r$, the claims needed in Section 1. The rest of the conjecture does not require the stronger auxiliary inequality (A4) beyond the range certified here.


### A.1. Ingredients

Call a nonnegative palindromic polynomial increasing up to its middle **symmetric unimodal**. Products preserve this property by expansion into centered strings $q^t[1+d-2t]$ of total degree parameter $d$. We use Gaussian unimodality and the theorem of [Qin, Theorem 1.1](https://arxiv.org/abs/2611.38062) that

$$
T_i=\frac{f(2m)f(2i)}{f(m)f(i)f(m+i)}
$$

is symmetric unimodal of degree $m^2+i^2-mi$.

**Comparison lemma.** Suppose $P,Q$ are symmetric unimodal with nonzero constant terms and
$Q/P=[a][b]/([a+c][b+d])$ for $a,b>0$, $c,d\ge0$. Then $P\succeq Q$ and $P\succeq q^{c+d}Q$. Indeed,

$$
P-Q=Pq^a\frac{[c]}{[a+c]}+Qq^b\frac{[d]}{[b]}.
$$

Through the middle of $Q$ both terms have nonnegative coefficients, using $1/[s]=(1-q)\sum_{u\ge0}q^{su}$. To extend a comparison through the middle of the smaller-degree polynomial to the whole range, reflect each higher index in its middle. The coefficient of the larger-degree polynomial can only increase on moving from the reflected index to the given index, by symmetry and unimodality. Finally reverse the whole comparison in degree $\deg P$.

For $m=0$, $N_k=B(n,k)^2$. Apply the lemma with $P=B(n,k)^2$, $Q=B(n,k-1)B(n,k+1)$ and ratio $[k][\ell]/([k+1][\ell+1])$. Then multiply $P-Q$ by $P+Q$.

By [Rodelet-Causse and Tevlin, (117)](https://arxiv.org/abs/2505.09821),

$$
N_b=\sum_{i\ge0}q^{mi+i^2}T_i B(r,b+i)B(b+i,2i).
\tag{A1}
$$

The two Gaussian factors equal $B(r,2i)B(r-2i,b-i)$ for valid indices. Hence the rows are symmetric and coefficientwise increasing up to the middle by the comparison lemma, as also proved in [Tevlin, Corollary 2](https://arxiv.org/abs/2611.15811). This gives the middle case or cases by multiplication. Assume $k\le\ell$ from now on.

Group the products $N_{k+e}N_{k-e}$ in (A1) by $h=i+j$. Denote a group's contribution by $P_h(e)$ and put $D_{k,h}=P_h(0)-P_h(-1)$. Only $0\le h\le2k$ occur.

### A.2. A comparison valid at all indices

Set $A=2k-h$, $C=2\ell-h$, $z=i-h/2$ and $j=h-i$. On the lattice $\mathbb Z-h/2$ define the following sequences, with zero extension outside their natural supports.

$$
W_z=q^{i^2+j^2}T_iT_j B(2h,2i),\quad
F_z=B(A,A/2-z),\quad G_z=B(C,C/2-z).
$$

All three are symmetric and coefficientwise decreasing as $z\ge0$ increases. For $W$, the unshifted part at $z+1$ divided by that at $z$ is $[j][m+j]/([i+1][m+i+1])$. The exponent increases by $2(i-j+1)$, exactly the degree loss in the comparison lemma. For $F,G$ use a single Gaussian ratio.

Cancelling factorials gives

$$
P_h(e)=q^{mh}\frac{f(r)^2}{f(2h)f(A)f(C)}
\sum_z W_z F_{z-e} G_{z+e}.
\tag{A2}
$$

The sum is coefficientwise maximal at $e=0$. Indeed, each of the three sequences is a sum of indicators of centered lattice intervals weighted by nonnegative polynomials, by successive differences. At zero shift the three intervals are nested, so the intersection attains its maximum possible cardinality. After multiplication by $B(2r,r)$ the prefactor in (A2) becomes a monomial times a Gaussian multinomial. This proves $B(2r,r)D_{k,h}\succeq0$ uniformly. When $2h=r$ or $h=\ell-k$, the original prefactor is already a monomial times a Gaussian binomial, so $D_{k,h}\succeq0$ in those cases. Cancellation of a general positive factor is invalid in coefficientwise order.

### A.3. A sufficient inequality without denominators

Take $U,N\ge0$ with $U+N$ even and at most $2h$. For $y\equiv h-U\pmod2$ put

$$
M_y=\sum_{i=0}^h T_i T_{h-i}
 B\left(U,\frac{U+2i-h-y}{2}\right)
 B\left(N,\frac{N+2i-h+y}{2}\right).
\tag{A3}
$$

The **auxiliary inequality** is

$$
M_y\succeq M_{y+2}\qquad (0\le y<(U+N)/2).
\tag{A4}
$$

The substitution $i\mapsto h-i$ gives symmetry in $y$ and thus also invariance under exchange of $U,N$. Outside $|y|\le(U+N)/2$ the sum vanishes. Every nonzero summand has the same degree

$$
L_y=2m^2-mh+(2h^2+U^2+N^2-2y^2)/4.
$$

Hence $M_y$ is symmetric unimodal. Reversing (A4) gives $M_y\succeq q^{2y+2}M_{y+2}$.

**Two cases of (A4) for arbitrary size.** If $U=N$, fix $i$ and denote the two lower indices by $a,c$ at $y$. For nonzero terms the ratio at $y+2$ to that at $y$ is $[a][N-c]/([c+1][U-a+1])$. Both denominator arguments exceed their respective numerator arguments by $y+1$. An index valid at $y+2$ is valid at $y$. Apply the comparison lemma term by term. If $U=0,N=2h$, the only possible $i$ is $(h+y)/2$ and the ratio is the unshifted $W$ ratio from Section A.2. This proves the second case.

### Why (A4) suffices

Use the following form of the Gaussian Vandermonde identity for $p=x+x'$.

$$
B(r,x)B(r,x')=\sum_s q^{s(r-p+s)}
 B(r,p-s) B(p-s,s) B(p-2s,x-s).
\tag{A5}
$$

To verify it, combine the first three Gaussian factors on the right into $B(r,x)B(x,s)B(r-x,x'-s)$ by factorial cancellation and sum by Vandermonde.

Apply (A5) to $x=k+e+i$, $x'=k-e+j$, so $p=2k+h$. Split the next factor by

$$
B(x,2i)=\sum_t q^{(2i-t)(s-t)} B(s,t) B(x-s,2i-t)
$$

and likewise for $x',j,u$. Set $c=t+u$, $N=2h-c$, $b=p-2s-N$. The product
$B(p-2s,x-s)B(x-s,2i-t)B(x'-s,2j-u)$ equals
$B(p-2s,N)B(N,2i-t)B(b,x-s-2i+t)$.
Apply (A5) again to $B(s,t)B(s,u)$ with summation variable $v$. Put $U=c-2v$ and $y=2i-h-2t+c$. Then

$$
i^2+j^2+(2i-t)(s-t)+(2j-u)(s-u)
=\frac{h^2+N(2s-c)+y^2}{2}.
$$

Combining gives the exact expansion

$$
\begin{aligned}
P_h(e)&=\sum_{s,c,v} q^{mh+s(r-p+s)+v(s-c+v)}
 B(r,p-s)B(p-s,s)B(p-2s,N)B(s,c-v)B(c-v,v)\\
 &\qquad\cdot\sum_{y\equiv h-U\ (A2)}
 q^{(h^2+N(2s-c)+y^2)/2}M_y
 B\left(b,\frac{b-y}{2}+e\right).
\end{aligned}
\tag{A6}
$$

Here $\max(0,p-r)\le s\le\lfloor p/2\rfloor$,
$\max(0,2h-p+2s)\le c\le\min(2s,2h)$ and
$\max(0,c-s)\le v\le\lfloor c/2\rfloor$.
Sum over the entire indicated parity class, including shifted endpoints. The exponent in the inner sum is a nonnegative integer by parity. The two factors depending on $y$ are symmetric decreasing sequences at $e=0$ by the reversed comparison following (A4) and Gaussian unimodality in the lower index. The interval argument of Section A.2 proves the claim.

### A.4. Certificates simultaneous in m

For an integer $a$ let $\mathcal C(a)$ consist of formal series $G=\sum_{x\ge0}g_x q^x$ with $g_x\ge0$ and $g_x\ge g_w$ whenever $0\le w<x$ and $w+x<a$. At index $x$ only $w=\min(x-1,a-x-1)$ needs to be tested if nonnegative, since all earlier eligible indices are in the increasing part.

If $X$ is symmetric unimodal of degree $d$ and $G\in\mathcal C(a)$ then $(1-q)GX$ has nonnegative coefficients through $(a+d)/2$. For a centered string $q^t[1+d-2t]$ in $X$, the coefficient at $u$ is $g_{u-t}-g_{u-d+t-1}$ with negative indices read as zero. The two indices sum to $2u-d-1<a$ in this range.

Put $I=\lceil h/2\rceil$, $j=h-i$, $X_i=T_iT_j$, $d_i=i^2+j^2$, $M=2m^2-mh$ and $D=L_y-M$. Write $M_y-M_{y+2}=\sum_{i=I}^h X_i P_i$, where $P_i$ combines the signed Gaussian products from (A3) for the distinct indices in $\{i,j\}$. Let $n_i=D-d_i$. For $i<h$ define

$$
v_i=i-j+1,\qquad
R_i=\frac{(1+q^{i+1})(1-q^{2i+1})}{(1+q^j)(1-q^{2j-1})}.
$$

We have $X_{i+1}/X_i=R_i[m+j]/[m+i+1]$. Seek polynomials $W_I=W_{h+1}=0$ and intermediate $W_i$ satisfying

$$
W_i\in\mathcal C(n_i-2(j+1)),\qquad
G_i=\frac{P_i+W_i-R_i W_{i+1}}{1-q}\in\mathcal C(n_i).
\tag{A7}
$$

Use zero for $R_h W_{h+1}$. Direct telescoping gives

$$
M_y-M_{y+2}
=\sum_{i=I}^h (1-q)X_i G_i+
\sum_{i=I}^{h-1} X_{i+1}W_{i+1}
 \frac{q^{m+j}[v_i]}{[m+j]}.
$$

The first sum is nonnegative through $(M+D)/2$ by the string argument. For the second, write $1/[m+j]=(1-q)\sum_{u\ge0}q^{u(m+j)}$. The bound in (A7) for $W_{i+1}$ is $n_{i+1}-2j$. Thus $(1-q)X_{i+1}W_{i+1}$ is nonnegative through $(M+D)/2-j$, and the shift $m+j$ suffices. The zero case is automatic if the right member of (A4) vanishes. Otherwise the comparison extends to all degrees by reflection as in Section A.1, since $L_y-L_{y+2}=2y+2$.

### Finite construction and reproducibility

The accompanying file `verify_layers.cpp` works downward in $i$ from $h$. For each degree $t$, let $S$ be the running sum of the coefficients of $P_i-R_i W_{i+1}$ through $t$, plus those of $W_i$ strictly before $t$. Define

$$
d=\min(t-1,n_i-1-t),\qquad
e=\min(t-1,n_i-2j-3-t).
$$

Write $w_t,g_t$ for the coefficients of $W_i,G_i$ and set $w_t=\max(w_e,g_d-S)$, $g_t=S+w_t$, again taking zero for negative indices. This enforces both tests. Success requires $W_I=0$.

The series $(P_i-R_iW_{i+1})/(1-q)$ is periodic beyond degree $\max(\deg P_i,\deg W_{i+1}+3v_i)$ with period $2j(2j-1)$ when $W_{i+1}\ne0$. Indeed, $1-q$ cancels in the numerator of $R_i$, and the relatively prime factors $1+q^j,1-q^{2j-1}$ both divide $1-q^{2j(2j-1)}$. Polynomial division gives the stated safe starting bound. If $W_{i+1}=0$, only an eventual constant remains. The program continues for at least one whole period beyond the bound and $n_i$, then sets subsequent $w_t=0$. Later values of $g_t$ are bounded below by the already tested values in their residue classes because the cumulative contribution of $W_i$ is nondecreasing. No pairwise comparison remains beyond $n_i$. The program also checks one further whole period with zero new coefficients of $W_i$.

The program uses signed 128-bit integers for coefficients with checked addition and subtraction. It computes adjacent Gaussian products by the factorial ratios, truncating only above the known degree of the resulting polynomial. Compile and run with

```sh
clang++ -std=c++17 -O3 -pthread verify_layers.cpp -o verify_layers
./verify_layers 64
```

The run returned **742,576 verified certificates**. The loops cover $1\le h\le64$, $0\le U\le h$, $U\le N\le2h-U$ of the same parity as $U$, and $0\le y<(U+N)/2$ of parity $h-U$, omitting exactly the two analytic cases from Section A.3. The case $h=0$ is immediate.

### A.5. Consequences

Equation (A6) now gives $D_{k,h}\succeq0$ for all $h\le64$ with no bound on $m,k,\ell$. When $k\le32$ this exhausts $0\le h\le2k$. Symmetry and the middle cases cover every row with $r\le67$. In all other rows, every term with $h\ge65$ starts at degree at least $mh+\lceil h^2/2\rceil\ge65m+2113$, which proves the coefficient bound.


Together with the contour argument in the main text, these results give the stated theorem.
