# Coefficientwise log-concavity of the q-m-Narayana numbers

## A reduction and a partial proof of Conjecture 2

Write $f(a)=[a]_q!$, $[a]=(1-q^a)/(1-q)$, and $B(a,b)=f(a)/(f(b)f(a-b))$ for $0\le b\le a$, with zero value outside this range. Use $\succeq$ for coefficientwise comparison. Set $r=n-m$, $\ell=r-k$, and

$$
N_k=\frac{B(2m,m)B(n,k)B(n,k+m)}{B(n,m)},\qquad
D_k=N_k^2-N_{k-1}N_{k+1}.
$$

**Partial theorem.** For every $m\ge0$ and $1\le k<r$, we have $D_k\succeq0$ whenever $m=0$, $\min(k,\ell)\le32$, or $|k-\ell|\le1$. This covers every row with $r\le67$. For arbitrary indices the coefficients of $D_k$ in degrees less than $65m+2113$ are nonnegative. Also $B(2r,r)D_k\succeq0$ for all indices.

The distance bound is computer-assisted. The proof uses Qin's unimodality theorem for the $q$-super Catalan polynomials as an external input. The unbounded assertion without the Gaussian factor remains unproved here. Section 3 gives a sufficient inequality with no row length parameter.

## 1. Ingredients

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
\tag{1}
$$

The two Gaussian factors equal $B(r,2i)B(r-2i,b-i)$ for valid indices. Hence the rows are symmetric and coefficientwise increasing up to the middle by the comparison lemma, as also proved in [Tevlin, Corollary 2](https://arxiv.org/abs/2611.15811). This gives the middle case or cases by multiplication. Assume $k\le\ell$ from now on.

Group the products $N_{k+e}N_{k-e}$ in (1) by $h=i+j$. Denote a group's contribution by $P_h(e)$ and put $D_{k,h}=P_h(0)-P_h(-1)$. Only $0\le h\le2k$ occur.

## 2. A comparison valid at all indices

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
\tag{2}
$$

The sum is coefficientwise maximal at $e=0$. Indeed, each of the three sequences is a sum of indicators of centered lattice intervals weighted by nonnegative polynomials, by successive differences. At zero shift the three intervals are nested, so the intersection attains its maximum possible cardinality. After multiplication by $B(2r,r)$ the prefactor in (2) becomes a monomial times a Gaussian multinomial. This proves $B(2r,r)D_{k,h}\succeq0$ uniformly. When $2h=r$ or $h=\ell-k$, the original prefactor is already a monomial times a Gaussian binomial, so $D_{k,h}\succeq0$ in those cases. Cancellation of a general positive factor is invalid in coefficientwise order.

## 3. A sufficient inequality without denominators

Take $U,N\ge0$ with $U+N$ even and at most $2h$. For $y\equiv h-U\pmod2$ put

$$
M_y=\sum_{i=0}^h T_i T_{h-i}
 B\left(U,\frac{U+2i-h-y}{2}\right)
 B\left(N,\frac{N+2i-h+y}{2}\right).
\tag{3}
$$

The **remaining sufficient inequality** is

$$
M_y\succeq M_{y+2}\qquad (0\le y<(U+N)/2).
\tag{4}
$$

The substitution $i\mapsto h-i$ gives symmetry in $y$ and thus also invariance under exchange of $U,N$. Outside $|y|\le(U+N)/2$ the sum vanishes. Every nonzero summand has the same degree

$$
L_y=2m^2-mh+(2h^2+U^2+N^2-2y^2)/4.
$$

Hence $M_y$ is symmetric unimodal. Reversing (4) gives $M_y\succeq q^{2y+2}M_{y+2}$.

**Two cases of (4) for arbitrary size.** If $U=N$, fix $i$ and denote the two lower indices by $a,c$ at $y$. For nonzero terms the ratio at $y+2$ to that at $y$ is $[a][N-c]/([c+1][U-a+1])$. Both denominator arguments exceed their respective numerator arguments by $y+1$. An index valid at $y+2$ is valid at $y$. Apply the comparison lemma term by term. If $U=0,N=2h$, the only possible $i$ is $(h+y)/2$ and the ratio is the unshifted $W$ ratio from Section 2. This proves the second case.

### Why (4) suffices

Use the following form of the Gaussian Vandermonde identity for $p=x+x'$.

$$
B(r,x)B(r,x')=\sum_s q^{s(r-p+s)}
 B(r,p-s) B(p-s,s) B(p-2s,x-s).
\tag{5}
$$

To verify it, combine the first three Gaussian factors on the right into $B(r,x)B(x,s)B(r-x,x'-s)$ by factorial cancellation and sum by Vandermonde.

Apply (5) to $x=k+e+i$, $x'=k-e+j$, so $p=2k+h$. Split the next factor by

$$
B(x,2i)=\sum_t q^{(2i-t)(s-t)} B(s,t) B(x-s,2i-t)
$$

and likewise for $x',j,u$. Set $c=t+u$, $N=2h-c$, $b=p-2s-N$. The product
$B(p-2s,x-s)B(x-s,2i-t)B(x'-s,2j-u)$ equals
$B(p-2s,N)B(N,2i-t)B(b,x-s-2i+t)$.
Apply (5) again to $B(s,t)B(s,u)$ with summation variable $v$. Put $U=c-2v$ and $y=2i-h-2t+c$. Then

$$
i^2+j^2+(2i-t)(s-t)+(2j-u)(s-u)
=\frac{h^2+N(2s-c)+y^2}{2}.
$$

Combining gives the exact expansion

$$
\begin{aligned}
P_h(e)&=\sum_{s,c,v} q^{mh+s(r-p+s)+v(s-c+v)}
 B(r,p-s)B(p-s,s)B(p-2s,N)B(s,c-v)B(c-v,v)\\
 &\qquad\cdot\sum_{y\equiv h-U\ (2)}
 q^{(h^2+N(2s-c)+y^2)/2}M_y
 B\left(b,\frac{b-y}{2}+e\right).
\end{aligned}
\tag{6}
$$

Here $\max(0,p-r)\le s\le\lfloor p/2\rfloor$,
$\max(0,2h-p+2s)\le c\le\min(2s,2h)$ and
$\max(0,c-s)\le v\le\lfloor c/2\rfloor$.
Sum over the entire indicated parity class, including shifted endpoints. The exponent in the inner sum is a nonnegative integer by parity. The two factors depending on $y$ are symmetric decreasing sequences at $e=0$ by the reversed comparison following (4) and Gaussian unimodality in the lower index. The interval argument of Section 2 proves the claim.

## 4. Certificates simultaneous in m

For an integer $a$ let $\mathcal C(a)$ consist of formal series $G=\sum_{x\ge0}g_x q^x$ with $g_x\ge0$ and $g_x\ge g_w$ whenever $0\le w<x$ and $w+x<a$. At index $x$ only $w=\min(x-1,a-x-1)$ needs to be tested if nonnegative, since all earlier eligible indices are in the increasing part.

If $X$ is symmetric unimodal of degree $d$ and $G\in\mathcal C(a)$ then $(1-q)GX$ has nonnegative coefficients through $(a+d)/2$. For a centered string $q^t[1+d-2t]$ in $X$, the coefficient at $u$ is $g_{u-t}-g_{u-d+t-1}$ with negative indices read as zero. The two indices sum to $2u-d-1<a$ in this range.

Put $I=\lceil h/2\rceil$, $j=h-i$, $X_i=T_iT_j$, $d_i=i^2+j^2$, $M=2m^2-mh$ and $D=L_y-M$. Write $M_y-M_{y+2}=\sum_{i=I}^h X_i P_i$, where $P_i$ combines the signed Gaussian products from (3) for the distinct indices in $\{i,j\}$. Let $n_i=D-d_i$. For $i<h$ define

$$
v_i=i-j+1,\qquad
R_i=\frac{(1+q^{i+1})(1-q^{2i+1})}{(1+q^j)(1-q^{2j-1})}.
$$

We have $X_{i+1}/X_i=R_i[m+j]/[m+i+1]$. Seek polynomials $W_I=W_{h+1}=0$ and intermediate $W_i$ satisfying

$$
W_i\in\mathcal C(n_i-2(j+1)),\qquad
G_i=\frac{P_i+W_i-R_i W_{i+1}}{1-q}\in\mathcal C(n_i).
\tag{7}
$$

Use zero for $R_h W_{h+1}$. Direct telescoping gives

$$
M_y-M_{y+2}
=\sum_{i=I}^h (1-q)X_i G_i+
\sum_{i=I}^{h-1} X_{i+1}W_{i+1}
 \frac{q^{m+j}[v_i]}{[m+j]}.
$$

The first sum is nonnegative through $(M+D)/2$ by the string argument. For the second, write $1/[m+j]=(1-q)\sum_{u\ge0}q^{u(m+j)}$. The bound in (7) for $W_{i+1}$ is $n_{i+1}-2j$. Thus $(1-q)X_{i+1}W_{i+1}$ is nonnegative through $(M+D)/2-j$, and the shift $m+j$ suffices. The zero case is automatic if the right member of (4) vanishes. Otherwise the comparison extends to all degrees by reflection as in Section 1, since $L_y-L_{y+2}=2y+2$.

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

The run returned **742,576 verified certificates**. The loops cover $1\le h\le64$, $0\le U\le h$, $U\le N\le2h-U$ of the same parity as $U$, and $0\le y<(U+N)/2$ of parity $h-U$, omitting exactly the two analytic cases from Section 3. The case $h=0$ is immediate.

## 5. Consequences and limit of the proof

Equation (6) now gives $D_{k,h}\succeq0$ for all $h\le64$ with no bound on $m,k,\ell$. When $k\le32$ this exhausts $0\le h\le2k$. Symmetry and the middle cases give the stated row bound. In all other rows, every term with $h\ge65$ starts at degree at least $mh+\lceil h^2/2\rceil\ge65m+2113$, which proves the coefficient bound.

A proof of (4) for unbounded $h$ would complete the argument. The finite run does not establish that the construction always succeeds, and (4) is only a sufficient condition. A failure of that construction alone would not disprove the original conjecture.

