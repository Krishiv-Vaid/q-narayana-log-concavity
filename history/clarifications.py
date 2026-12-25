"""Apply the coefficient and notation clarifications after the byline edit."""
from pathlib import Path
p=Path("outputs/narayana-paper.tex")
s=p.read_text()
def edit(start,end,t):
    global s
    i=s.index(start)
    j=s.index(end,i)
    s=s[:i]+t+s[j:]

edit("More explicitly, if",r"\subsection{Background}",r'''We interpret the phrase \emph{positive coefficients} in
\cite[Conjecture~2]{RCT} as coefficientwise nonnegativity.
Indeed, $D_k(0)=1-1=0$. By reflection take $k\le\ell=r-k$ and
put $d=m^2+2k\ell$. Then $[q^j]D_k=0$ outside $[k,2d]$, and
both endpoints occur. By \eqref{eq:2}, $q^{-k}D_k$ is regular at zero
and its constant term counts the occurrences of $k$ in
$(k,\ell,m+k,m+\ell)$, since all brackets and $N_k$ have constant
term one. At the other end $N_k^2$ is monic of degree $2d$, whereas
$N_{k-1}N_{k+1}$ has degree $2d-4$. Thus $[q^{2d}]D_k=1$.

Strict positivity throughout this interval would be a stronger assertion.
For $33\le k\le\ell$, the normalized lower bound $0.123$ in
Section~\ref{sec:transfer} gives strict positivity in the analytic range
\[
 [q^j]D_k>0\qquad(k+1056\le j\le 2d-1056).
\]

In terms of $n_{k,j}=[q^j]N_k$, Theorem~\ref{main} asserts that
\[
 \sum_{j=0}^{s}n_{k,j}\,n_{k,s-j}
 \ \ge\ \sum_{j=0}^{s}n_{k-1,j}\,n_{k+1,s-j}.
\]
Summing over $s$ gives ordinary log-concavity at $q=1$.

''')
edit(r'\lead{Low degrees}',r'\lead{Choice of radius}', r'''\lead{Low degrees}
We justify restricting both tests to $1056\le s\le d$.
Let $0\le s\le1055$, taking coefficients at negative indices to be zero.
For $F_-$, if $k\le1056$ then $s+k\le2111<65m+2113$,
so Lemma~\ref{lem:boundary} applies.

If $k>1056$, work modulo $q^{s+1}$. Every entry of $\mathcal A$
exceeds $s$, so \eqref{eq:2} gives
$H_-\equiv(1-q)(1+q^{\ell-k})(1+q^m)$.
In \eqref{eq:1} the numerator factors $1-q^{\ell+j}$ and
$1-q^{m+\ell+j}$ are congruent to one. Apply this reduction to
one copy of $N_k$ in $F_-=N_k^2H_-$. The factor $1-q$ cancels
the $j=1$ denominator in the first product, leaving
\[
 F_-\equiv
 N_k B(2m,m)(1+q^{\ell-k})(1+q^m)
 \prod_{j=2}^{k}\frac{1}{1-q^j}
 \prod_{j=1}^{k}\frac{1}{1-q^{m+j}} .
\]
The polynomial prefactor has nonnegative coefficients by \eqref{eq:A1}
and Gaussian positivity. Each reciprocal expands as
$(1-q^a)^{-1}=\sum_{u\ge0}q^{au}$ for $a\ge1$, so $[q^s]F_-\ge0$.

For $F_+=(1-q^4)P+q^4D_k$, each shifted summand of \eqref{eq:A1}
for $N_k$ is symmetric unimodal with center $(m^2+k\ell+ni)/2$.
Products of two such summands are symmetric unimodal with centers
at least $m^2+k\ell$ by Appendix~A.1. Hence $P$ is nondecreasing
through that degree. Since $s\le1055<1089\le m^2+k\ell$,
\[
 [q^s](1-q^4)P=[q^s]P-[q^{s-4}]P\ge0.
\]
Also $s-4\le1051<65m+2113$, so
$[q^s]q^4D_k=[q^{s-4}]D_k\ge0$ by Lemma~\ref{lem:boundary}.

''')
edit('For the phase define the functions', 'The global alternating Taylor',r'''
For the phase, put
\[
 \widetilde{T}_j(p)=\frac{p^j}{j!}\sum_{d\ge1}d^{j-1}e^{-2dp}
 \qquad (j=3,5,7),
\]
with the value at $p=0$ defined by continuity. Write
$\widetilde{T}_j=\widetilde{T}_j(p)$ when the argument is fixed.
''')
i=s.index(r'\section{Local interval certificate')
j=s.index(r'\section{Outer estimates',i)
s=s[:i]+s[i:j].replace('T_',r'\widetilde{T}_')+s[j:]
edit('Chebyshev puts at least',r'Write $p_j=\mathbb P',r'''Chebyshev's inequality puts at least $3/4$ of the mass within
$\sqrt{2m}$ of $m$, an interval containing at most $2\sqrt{2m}+1$
integers. The maximum occurs at $m$. Here $aw>2.3$ and $a=m/R$
(so $m\ge1$), whence
\[
 \mathbb P(C_0=m)\ge\frac{0.75}{2\sqrt{2m}+1}
 \ge\frac{0.75}{(2\sqrt{2}+1)\sqrt m}>\frac{1}{6\sqrt m},
\]
since $2\sqrt{2}+1<4.5$.

''')
edit('Combining the last lemma with Section~4',r'\section{Numerical conventions',r'''Combining the last lemma with Section~4 gives the normalized margin
$.705-.420-.102-.060=.123$ in Table~\ref{tab:margin}.
For either $F=F_-$ or $F=F_+$, the normalization in
Section~\ref{sec:contour} therefore gives
\[
 [q^s]F\ge 0.123\,\frac{F(t)t^{-s}}{\pi R\sqrt V}>0
 \qquad(1056\le s\le d),
\]
because $F(t)>0$, $t,R>0$ and $V\ge3.6$.
The indices $s+k$ and $2d-s$ cover $[k+1056,d+k]$ and
$[d,2d-1056]$, respectively. Both intervals contain $d$ since
$d-k=m^2+k(2\ell-1)\ge33\cdot65>1056$.
This proves the strict inequality stated in Section~\ref{sec:intro},
subject to the finite verifications below.

% ----------------------------------------------------------------
''')
p.write_text(s)
