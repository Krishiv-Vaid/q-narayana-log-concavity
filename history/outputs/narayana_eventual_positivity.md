# Eventual coefficientwise log-concavity for the q-m-Narayana numbers

**Research note and partial result on Conjecture 2 of [Rodelet-Causse and Tevlin](https://arxiv.org/abs/2505.09821).** This is a proposed proof of an asymptotic theorem. It does not supply the numerical threshold required to settle the full conjecture.

## Statement

Write $[j]=(1-q^j)/(1-q)$, $B(a,b)=\genfrac{[}{]}{0pt}{}{a}{b}_q$, $r=n-m$, and

$$
N_k=\frac{B(2m,m)B(n,k)B(n,k+m)}{B(n,m)},\qquad
D_k=N_k^2-N_{k-1}N_{k+1}.
$$

**Theorem.** There exists an absolute $n_0$ such that, for all $n\ge n_0$, $0\le m\le n$ and $1\le k<r$, every coefficient of $D_k$ is nonnegative.

Equivalently, at most finitely many triples can violate the conjecture. The proof is by excluding a sequence of violations, without a numerical value for $n_0$. It is independent of the earlier finite certificate calculation.

We use [Warnaar and Zudilin, Proposition 2](https://arxiv.org/abs/1003.1999) for nonnegativity of the super Catalan polynomials $T_i$ and the positive expansion (117) from [Rodelet-Causse and Tevlin, pp. 22–24](https://arxiv.org/pdf/2505.09821). With $f(a)=[a]!$, these are

$$
T_i=\frac{f(2m)f(2i)}{f(m)f(i)f(m+i)},\qquad
N_b=\sum_{i=0}^{\min(b,r-b)}q^{i(m+i)}T_i B(r,b+i)B(b+i,2i).
\tag{1}
$$

The argument needs no unimodality theorem for $T_i$.

**Proof outline.** Shift or reverse the polynomial so that a proposed negative coefficient is in the lower half. Section 1 shows that the new index $s$ is at least $n/3$. Choose a positive radius making $s$ the mean for $N_k^2$ on that circle. The rational multiplier that produces the difference is well behaved near the positive real point, but it can have poles elsewhere. Section 3 controls the integral there using (1) for the individual polynomials. Section 4 obtains a strictly positive leading term, with a separate limiting density for long rows at fixed $k$.

## 1. Two coefficient extractions

By symmetry let $k\le l=r-k$. Throughout, products indexed by the list $\mathcal A=(k,l,m+k,m+l)$ retain repeated entries. Put $P=N_k^2$, $Q=N_{k-1}N_{k+1}$. Cancelling factorials gives

$$
N_k=B(2m,m)\prod_{j=1}^k
\frac{(1-q^{l+j})(1-q^{m+l+j})}{(1-q^j)(1-q^{m+j})},
\qquad R=Q/P=\prod_{a\in\mathcal A}\frac{[a]}{[a+1]}.
\tag{2}
$$

The degrees of the palindromic polynomials $P,Q$ are $2d,2d-4$ with $d=m^2+2kl$. Thus the coefficients of $D_k$ below degree $k$ vanish, and any negative coefficient would give a negative coefficient at some $0\le s\le d$ in one of

$$
F=P H,\qquad H=H_-:=q^{-k}(1-R)
\quad\text{or}\quad H=H_+:=1-q^4R.
\tag{3}
$$

Use the first for degrees $k$ through $d$ and the second by reversal for degrees above $d$. In both cases $F$ is a polynomial. The telescoping formulas, with $b\prec a$ meaning earlier occurrences in the list, are

$$
H_-=\sum_a\frac{q^{a-k}}{[a+1]}\prod_{b\prec a}\frac{[b]}{[b+1]},
\qquad
H_+=\sum_a\frac{1}{[a+1]}\prod_{b\prec a}\frac{q[b]}{[b+1]}.
\tag{4}
$$

Suppose there is a sequence of violations with $n\to\infty$. We freely pass to subsequences, choosing one of (3) and keeping bounded integer parameters constant. All asymptotic estimates below are along such sequences. The notation $\asymp$ means upper and lower bounds by positive constant multiples.

**An exact bound at both ends.** All coefficients in (3) at $0\le s<\max(l,m)$ are nonnegative. Work modulo $q^{s+1}$ and put $E_b=\prod_{j=1}^b(1-q^j)$, including the formal version $E_\infty$.

* If $s<l$, then $P=B(2m,m)^2/(E_k^2\prod_{j=1}^k(1-q^{m+j})^2)$ to this precision. In (4) each summand has a factor $1-q$ from $1/[a+1]$. Numerator factors $1-q^l,1-q^{m+l}$ from preceding ratios may be replaced by 1. There is at most one factor each of $1-q^k,1-q^{m+k}$ left besides $1-q$. Cancel them against the displayed denominators, accounting for multiplicity even for $k=1$ or $m=0$.
* If $s<m$, then $P=B(r,k)^2/E_\infty^2$ to this precision. In (4) numerator factors to cancel can include $1-q,1-q^k,1-q^l$. If $k=l=1$ the last two could coincide with the first. In this single case $D_k=N_1^2-N_0^2$ is already nonnegative by (1), since $r=2$ and $N_1$ dominates $N_0$ coefficientwise. In every other case the two copies of $E_\infty$ suffice.

The uncancelled denominators expand into nonnegative geometric series. In particular a violation requires $s\ge\max(l,m)\ge n/3$, so $s\to\infty$.

## 2. Radius and scales

Choose $t=e^{-\lambda}$ with $\lambda\ge0$ by the equation
$\mu_P(t)=tP'(t)/P(t)=s$. For a nonnegative polynomial $G$, write

$$
\phi_G(\theta)=G(te^{i\theta})/G(t),\qquad
V_G=(t\,d/dt)^2\log G(t).
$$

These are the characteristic function and variance of the probability distribution proportional to $[q^j]G\,t^j$. The mean for $P$ increases continuously from 0 to $d$, strictly by positive variance. Moreover $\lambda\to0$ since (2) bounds $\mu_P$ for $\lambda\ge\epsilon>0$ by $6\sum_{j\ge1}j/(e^{\epsilon j}-1)$, independently of all sizes.

Define

$$
J=1/\lambda,\quad K=\min(k,J),\quad L=\min(l,J),\quad M=\min(m,J),\quad S=\max(M,L).
$$

Use $J=\infty$ at $\lambda=0$. At least one of $M,L$ tends to infinity after taking subsequences. For $\sigma^2=V_P$ we have

$$
\sigma^2\asymp M^3+KL^2,\qquad
\log\phi_P(\theta)-is\theta=-\tfrac12\sigma^2\theta^2+
O((M^3+KL^2)S|\theta|^3)\quad (|\theta|\le c/S).
\tag{5}
$$

Here and below $c,C$ denote positive constants that can change between occurrences. The logarithm near zero is chosen continuously, taking value zero at $\theta=0$.

**Verification.** Each pair $(1-q^u)/(1-q^v)$ in (2), including the pairs $(m+j,j)$ for $B(2m,m)$, has $u\ge v$. Its contribution to variance at $\lambda>0$ is $J^2(g(v/J)-g(u/J))$ where $g(x)=(x/(2\sinh(x/2)))^2$. At zero tilt take the limit $(u^2-v^2)/12$. The function $g$ decreases strictly, with $-g'(x)/x$ continuous and strictly positive on $[0,2]$ after extension. In the central binomial use the first $\lceil M/2\rceil$ smaller indices, comparing $v=j$ to $j+M$. In the first product block use the first $\lceil K/2\rceil$ indices, comparing $j$ to $j+L$. This gives the lower bound for diverging scales. For a bounded positive index count one can use $j=1$ if needed.

For clarity, derivatives of orders $p=2,3$ of the logarithm of any pair, with respect to $w=\lambda-i\theta$, are bounded on the indicated segment by $C_p\min(u,J)^p$ for $u\le J$ or $v\le J$, and by $C_p J^p e^{-v/(2J)}$ if $v>J$. Indeed, for $a\le J$ use
$\log(1-e^{-aw})=\log(aw)+\log((1-e^{-aw})/(aw))$.
The second term has derivatives bounded by $C_pa^p$ since $a\le 3S$ when $a\le J$ for the indices in question, and the logarithm after removing the zero is analytic on a fixed neighborhood of $[0,1]$ for sufficiently small $c$. The first terms cancel in a small pair, or have derivatives $O(J^p)$ in a mixed pair. For $a>J$ use the exponential series directly. At zero tilt use the removable pair singularity. Summing gives $O(M^{p+1}+K S^p)$, using geometric decay if a block has more than $J$ entries. Since $K\le L$, this is $O((M^3+K L^2)S^{p-2})$. Taylor expansion proves (5), in particular

$$
|\phi_P(\theta)|\le e^{-c\sigma^2\theta^2}\quad (|\theta|\le c_0/S)
\tag{6}
$$

for a sufficiently small fixed $c_0$.

### The extra factors

From (4) we have $H(t)\ge1/[k+1]_t\gg1/K$. Uniformly for $|\theta|\le c_0/S$,

$$
H(te^{i\theta})/H(t)=1+O(S|\theta|).
\tag{7}
$$

To see this, $[a+1]_{te^{i\theta}}/[a+1]_t$ is a characteristic function with mean at most $\min(a,1/(e^\lambda-1))\le 3S$. It stays bounded away from zero in this range. This applies to every bracket, and products and reciprocals give the stated error. In $H_-$ the monomial $q^{a-k}$ needs care if $a>S$. Its absolute change is at most $t^{a-k}(a-k)|\theta|$, with $t^{a-k}(a-k)=O(S)$ since either $a\le 3S$ or $S=J$. Also $1/[a+1]_t\le1/[k+1]_t$ and each real preceding ratio is at most one.

On the entire circle, with $z=te^{i\theta}$, we use

$$
\frac{|F(z)|}{F(t)}\le
\begin{cases}
C K\big(|\phi_P(\theta)|+|\phi_Q(\theta)|\big),&\lambda k\le1,\\
C(1+K|\theta|)|\phi_P(\theta)|,&\lambda k>1.
\end{cases}
\tag{8}
$$

The first uses (3), $t^{-k}\le e$ and $Q(t)\le P(t)$. The second uses (4) since every $|1-z^{a+1}|\ge1-e^{-1}$ and $|1-z|\le\lambda+|\theta|$, with $K=J$ in that case.

## 3. Tail estimates

The next arguments control the part outside (6). They are included to keep the estimates uniform when one parameter grows much faster than the others.

### 3.1 Gaussian binomials

Let $G=B(a,b)$, $0<b<a$, $A=\min(a,J)$, $B_*=\min(b,a-b,J)$. For each fixed $\eta>0$, as $B_*\to\infty$,

$$
\sup_{\eta/A\le|\theta|\le\pi}|\phi_G(\theta)|\le C_\eta e^{-c_\eta B_*}.
\tag{9}
$$

Here is a proof. Choose independent Bernoulli variables $X_j$ for $0\le j<a$ with odds $x t^j$, choosing $x>0$ so $\sum p_j=b$ where $p_j=\Pr(X_j=1)$. Conditional on $\sum X_j=b$, the distribution of $\sum jX_j$ has characteristic function equal to $\phi_G$ up to a phase, by the finite binomial theorem.

Write $v_j=p_j(1-p_j)$. We have $\sum v_j\asymp B_*$, with a consecutive block of length $\gg A$ on which $v_j\gg B_*/A$. Indeed, the upper bounds $b,a-b$ are immediate, and for finite $J$ the logistic variances are bounded by $e^{-|j-J\log x|/J}$, with sum $O(J)$ for $J\ge1$. If $a\le J$, all odds are comparable and the claim follows from their mean probability. If $a>J$ and the odds cross 1 in the index interval, a block of length $\gg J$ has odds bounded above and below. If all odds are at most one, the first $\lfloor J\rfloor$ probabilities are comparable to $p_0$, and $b=O(Jp_0)$ by geometric decay. For all odds at least one, reverse and complement.

The probability of the conditioning event is $\asymp B_*^{-1/2}$. For completeness, with $V=\sum v_j$, the modulus of the characteristic function of the count is at most $\exp(-2V\sin^2(u/2))$. On setting $u=w/\sqrt V$ its centered version tends to $e^{-w^2/2}$ since the log remainder is $O(V|u|^3)$, by Taylor expansion of each centered Bernoulli factor. Fourier inversion and dominated convergence prove the assertion at the integer mean.

For the joint characteristic function the modulus is bounded by
$\exp(-2\sum v_j\sin^2((u+j\theta)/2))$.
On a block of length $a'\gg A$ the unweighted sine-square sum is at least

$$
\frac12\left(a'-\left|\frac{\sin(a'\theta/2)}{\sin(\theta/2)}\right|\right)\gg_\eta a'
\quad (|\theta|\ge\eta/A).
$$

Indeed for $a'|\theta|$ large use $|\sin(\theta/2)|\ge|\theta|/\pi$, and on the remaining compact range use $|\sin w|<|w|$ away from zero. Integrate in $u$ to select the count, then divide by its probability. This proves (9).

We will also need a bound with the correct integration scale for very large $A$. When $b^2/A=o(1)$, let
$\psi(\theta)=\sum_{j=0}^{a-1}t^je^{ij\theta}/\sum_{j=0}^{a-1}t^j$.
Drawing $b$ times independently with these weights, conditional on no repeated index, gives the same subset distribution. The largest single probability is $O(1/A)$ and the chance of any collision is $O(b^2/A)$. Therefore

$$
|\phi_G(\theta)|\le |\psi(\theta)|^b+O(b^2/A),\qquad
|\psi(\theta)|\le\min(1,C/(A|\theta|)).
\tag{10}
$$

The last bound is a geometric sum. Also $\sup_{|\theta|\ge\eta/A}|\psi|\le1-c_\eta$ for large $A$, since a fixed positive fraction of the probability is a uniform distribution on the first $\lfloor A\rfloor$ indices, whose characteristic function is bounded by the same sine ratio as above.

### 3.2 Using the positive expansion

Suppose first that $k\to\infty$, so $K\to\infty$. For each $b=k,k-1,k+1$ and fixed $\eta>0$,

$$
\int_{\eta/L\le|\theta|\le\pi}|\phi_{N_b}(\theta)|^2\,d\theta
=o\left(\frac1{K^{3/2}L}\right).
\tag{11}
$$

In (1) use the summands at $t$ divided by $N_b(t)$ as probability weights. By positivity we may bound the modulus by the corresponding weighted average of the moduli for $B(r,b+i)$ alone. For $l>2k$ every such factor has $A\asymp L$, $B_*\asymp K$ for large $k$. For $l\le2k$ keep $i\le0.9k$, where the same bounds hold. The discarded total weight is $O(e^{-ck})$. In fact the ratio of consecutive weights is

$$
t^{m+2i+1}\frac{[b-i]_t[r-b-i]_t}{[i+1]_t[m+i+1]_t}
\le \frac{(b-i)(r-b-i)}{(i+1)(m+i+1)}.
$$

It is at most $1/2$ for $i\ge0.8k$ and all sufficiently large $k$ in the stated range.

For $L\le K^7$, (9) proves (11). For $L>K^7$ we have $K=k$, $l>2k$, $b+i\asymp k$. Apply (10) with subset size $b+i$. The integral of $|\psi|^2$ is $O(1/L)$ by (10), and the remaining power gives exponential decay on the specified arc. The integrated square of the error is $O(K^4/L^2)=o(K^{-3/2}/L)$. Averaging the squared bounds proves (11).

### 3.3 A large super Catalan parameter

If $M\to\infty$ and $k=o(M)$, uniformly for $0\le i\le k+1$,

$$
|\phi_{T_i}(\theta)|\le
\begin{cases}
e^{-cM^3\theta^2},&|\theta|\le\delta/M,\\
C e^{-cM},&\delta/M\le|\theta|\le\pi
\end{cases}
\tag{12}
$$

for a fixed small $\delta>0$. The local assertion follows as in (5) from

$$
T_i=B(2m,m)\prod_{j=1}^i\frac{1-q^{i+j}}{1-q^{m+j}}.
$$

The $i$ extra pairs change the variance by $O(iM^2)=o(M^3)$ and have total third derivative $O(iM^3)$.

For $\lambda m\ge\epsilon>0$ formula (9) applied to $B(2m,m)$ gives $C_\delta e^{-c_\delta M}$ on the outer arc, independently of $\epsilon$. The normalized product of extra factors has modulus at most $(C_\epsilon M/i)^i$ for $i>0$. Indeed $1-t^{m+j}$ is bounded below and $1-t^{i+j}\gg_\epsilon i/M$. This costs $\exp(o(M))$.

To include arbitrarily small tilts, use the maximum modulus principle on the closed annular sector
$e^{-\epsilon/m}\le|z|\le e^{\epsilon/m}$, $\delta/m\le\arg z\le2\pi-\delta/m$,
for the analytic function
$z^{-\deg T_i}T_i(z)^2/T_i(1)^2$.
The modulus is invariant under inversion by reciprocity and conjugation. For real $0\le u\le\epsilon/m$,

$$
1\le \frac{e^{u\deg T_i/2}T_i(e^{-u})}{T_i(1)}
\le\exp(C\epsilon^2m)
$$

by symmetry, positivity and the variance bound $O(m^3)$ along that interval. On the circular boundaries use the already proved outer estimate at $\lambda m=\epsilon$, and on the radial boundaries use the local estimate at $|\theta|=\delta/m$. Both have exponential decay rates independent of sufficiently small fixed $\epsilon$ before the displayed transfer cost. Choose $\epsilon$ so that this cost leaves exponential decay. The lower bound in the display transfers the conclusion back to normalized characteristic functions throughout the sector. This completes (12). By (1), (12) also bounds $\phi_{N_b}$ for $b=k,k\pm1$ since $i\le k+1$ there.

## 4. Excluding violations by inversion

### Gaussian limit

Consider either $k\to\infty$, or fixed $k$ with $M^3/(KL^2)\to\infty$. In both cases $\sigma/S\to\infty$ by (5). At $|\theta|\le c_0/S$, (5)–(7) and dominated convergence with $u=\sigma\theta$ give

$$
\int_{|\theta|\le c_0/S} e^{-is\theta}\frac{F(te^{i\theta})}{F(t)}\,d\theta
=\frac{\sqrt{2\pi}+o(1)}{\sigma}.
\tag{13}
$$

We show the integral of the absolute value over the rest is $o(1/\sigma)$, taking subsequences to distinguish the following cases.

* If $M^3=O(KL^2)$, then $k\to\infty$, $S\asymp L$ and $\sigma\asymp\sqrt K L$. By (8) the tail is bounded by $CK$ times integrals of $|\phi_{N_b}|^2$ for $b=k,k\pm1$, using $2|xy|\le|x|^2+|y|^2$. Apply (11).
* If $M^3/(KL^2)\to\infty$, then $M/K\to\infty$ since $L\ge K$, so $K=k=o(M)$ and $\lambda k<1$ eventually. Here $\sigma\asymp M^{3/2}$. Use (8) and (12). The part with $|\theta|\ge\delta/M$ is $O(k e^{-cM})$. The remaining outer part is
$$
O\left(k M^{-3/2}\exp(-c M^3/S^2)\right)=o(1/\sigma),
$$
since $M^3/S^2=\min(M,M^3/L^2)$ grows faster than $k$.

Thus $[q^s]F$ is strictly positive by Fourier inversion, since the prefactor $F(t)t^{-s}/(2\pi)$ is positive.

### Fixed k, long row

It remains to treat $k$ fixed, $M^3=O(L^2)$. Necessarily $L\to\infty$, $m=M=O(L^{2/3})$ for large indices and $m/L\to0$. Pass to a subsequence with

$$
\lambda L\to\alpha,\qquad l/L\to\beta,\qquad
V_{B(2m,m)^2}/L^2\to v\ge0,
$$

where $0\le\alpha\le1$, $1\le\beta\le\infty$, and $\beta=\infty$ implies $\alpha=1$. The variance is bounded on this scale by (5)'s central binomial estimate. Let $X$ have density proportional to $e^{-\alpha x}$ on $[0,\beta]$, with the usual interpretation for $\beta=\infty$. Denote its characteristic function by $\chi$.

We claim that for almost every real $u$,

$$
e^{-isu/L}\frac{F(te^{iu/L})}{F(t)}
\longrightarrow e^{-vu^2/2}
\left(e^{-iu\mathbb E X}\chi(u)\right)^{4k}.
\tag{14}
$$

For the central binomial squared, after centering, this follows from the Taylor estimate with third derivative $O(m^4)$ since $m^4/L^3\to0$. In (2) write every other pair as a ratio of brackets. Each numerator bracket normalized at $t$ is the characteristic function of a truncated geometric variable on the scale $L$, converging to $\chi(u)$ by Riemann sums, including convergence of the scaled mean by exponential tail control if $\beta=\infty$. Each denominator index is $o(L)$, so its scaled variable tends to zero with its mean. There are $4k$ numerator brackets for $P$ apart from the central binomial squared, and the net mean is exactly $s$. Finally the two ratios in $R$ indexed by $l,m+l$ tend to 1 except possibly at the isolated zeros of $\chi$. Those for $k,m+k$ tend to their real-axis limits, passing to a subsequence with $m$ constant or divergent. Their product has limit at most $k/(k+1)$. Consequently $H(te^{iu/L})/H(t)\to1$ almost everywhere, proving (14).

The first bound of (8) suffices on bounded $u$-intervals. For the tails we give a detail needed when $k=1$ and $N_{k-1}$ has no Gaussian factor of growing size. For fixed $b\ge1$, (1) and (10) give

$$
|\phi_{N_b}(\theta)|\le C_b\left(\min(1,(L|\theta|)^{-b})+1/L\right).
$$

For $b=0$ simply use $|\phi_{N_0}|\le1$. If $k\ge2$ these estimates for $P,Q$ show that for $U\ge1$, the integral of the normalized modulus in the $u=L\theta$ variable over $U\le|u|\le\pi L$ is $O_k(1/U+1/L)$.

For $k=1$ use the slightly sharper bound for $b=2$.

 With $p_j=t^j/\sum_{a=0}^{r-1}t^a$, the collision contribution to the characteristic function for two independent draws is $\sum_j p_j^2 e^{2ij\theta}$. Its absolute integral in $\theta$ is $O(L^{-2}\log(2L))$ by the geometric sum bound $\ll L^{-2}\min(L,1/|\sin\theta|)$. The collision-free probability tends to one. Thus the $B(r,2)$ term obeys the needed tail estimate with an additional $o(1)$ in scaled integral.

For the terms with subset size $b+i\ge3$, the collision contribution is also $o(1)$ in scaled absolute integral. To see this, expand the indicator of distinct draws by inclusion-exclusion over the finitely many equalities of pairs. Each nontrivial equality pattern partitions the draws into blocks. A block of size $a$ contributes $\sum_j p_j^a e^{iaj\theta}$, with modulus at most 1. Any block of size $a\ge2$ alone has absolute integral $O_a(L^{-a}\log(2L))$ by the same geometric sum estimate. This controls the full pattern. Applying (1) gives tightness of the scaled integral for $Q$ also when $k=1$. The $P$ term already has the squared bound.

It follows by (14) and Fourier inversion that

$$
L\, [q^s]F\ \frac{t^s}{F(t)}
\longrightarrow f_Y(0),\qquad
Y=Z+\sum_{j=1}^{4k}(X_j-\mathbb E X),
$$

where $Z$ is a centered normal of variance $v$ (zero if $v=0$) and the $X_j$ are independent copies of $X$, independent of $Z$. The limiting density is continuous and strictly positive at zero. Indeed, $X$ has positive density on an open neighborhood of its mean, and convolution preserves positivity there. This again contradicts a negative coefficient.

## 5. Scope

The alternatives exhaust every possible sequence with $n\to\infty$. Hence the set of violating triples is finite. The proof does not show that the set is empty. In particular, no comparison between an unspecified asymptotic threshold and the earlier verified range is justified. A complete proof would need a bound overlapping a verified range or a separate argument for the possible exceptions.

