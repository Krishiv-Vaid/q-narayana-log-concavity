from pathlib import Path
f=Path("outputs/revision/narayana-revised.tex")
s=f.read_text()
def fix(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
fix(r'\lead{Normalization} Here is the normalization explicitly. ', '')
fix(r'\lead{Integration} Consequently',r'By the normalization lemma and $V\le 2R$,')
fix(r'\le3.1415926',r'<3.1415926')
fix(r'For the phase define $T_j(p)',r'For the phase define the functions $T_j(p)$ (distinct from the polynomials $T_i$ in Appendix~A) by $T_j(p)')
fix(r'\begin{lemma}[Short pairs]',r'\begin{lemma}[Short pairs]')
fix(r'Both give at least $.45$ after subtracting $1.02$.',r'The net bounds are $2(.756)-1.02=.492$ and $1.52-1.02=.50$, both above $.45$.')
fix('At $x=2$ a normalized bracket',r'At $x=2$ a normalized bracket')
fix(r'In the compact case each bracket argument',r'In the compact case each bracket argument')
fix(r'$e^{-U(w)}$ for',r'$e^{-U(w)}$ for')
fix(r'\begin{lemma}[Radial segment]',r'''For clarity, an Euler numerator of scaled length $p$ has centered
modulus $2|\sinh(p(2-iw)/2)|$. Dividing by $2\sinh p$ gives $e^G$.
Dividing the latter real value by its linear approximation $2p$ gives
$e^\gamma$. Equal numbers of numerators and denominators cancel
the common linear normalization. In \eqref{eq:5} denominator
indices carry positive signs, which produces the minus sign in $-U$.
For a symmetric nonnegative polynomial the centered real value is a
sum of nonnegative multiples of $\cosh$ at real arguments, minimized at zero tilt.
\begin{lemma}[Radial segment]''')
fix(r'\partial_\tau \frac{2y',r'\partial_\tau \frac{2y')
fix(r"B_0'",r"\Delta_{\rm rad}")
fix(r'The infinite cosine sum obeys',r'For $0<\theta\le\pi$ the infinite cosine sum obeys')
fix(r'The only shared numerical',r'The only shared numerical')
fix(r'At zero the integral sum',r'At zero the integral sum')
fix(r'\begin{lemma}[Mesh certificate]',r'''\begin{lemma}[Mesh certificate]''')
fix(r'The two lower bounds', r'The two lower bounds') if 'The two lower bounds' in s else None
a=s.index('For the subtracted intervals use the decreasing majorant')
b=s.index('When the numerator is concave',a)
c=s.index('Without $\\gamma$ the unsaturated',b)
s=s[:a]+s[b:c]+s[a:b]+s[c:]
fix('The minimum of $|',r'The minimum of $|')
fix(r'For a prefix ending at $p$',r'For a positive mesh prefix ending at $p$')
fix(r'$\eta \le \eta_0=H_0/\nu$, $H_0=\min(82,\lceil B_0/32\rceil)$.',r'''$\eta \le \eta_0=H_0/\nu$, $H_0=\min(82,\lceil B_0/32\rceil)$.
Indeed $\eta\le1/25<82/\nu$ and $k'\eta=b$ with $k'\ge32$.
If $b$ is clipped, $B_0=12\nu$ and only the first bound is needed.''')
fix(r'All decimals in inequalities stand for exact rational numbers.',r'All decimals in inequalities stand for exact rational numbers.')
fix(r'We need full unimodality for arbitrary $m$.',r'''For the link to Qin, put $(m,n)=(m,i)$ in the polynomial of
\cite[Theorem~1.1]{Qin}. Its factorial quotient is precisely $T_i$.
The reversal identity $[s](1/q)=q^{1-s}[s](q)$ gives degree
$\binom{2m}{2}+\binom{2i}{2}-\binom m2-\binom i2-\binom{m+i}2
=m^2+i^2-mi$ and symmetry. We need full unimodality for arbitrary $m$.''')
fix(r'We use the theorem as an external input.',r'''We use the theorem as an external input.
For the product assertion above, the coefficient of the string starting
at $t$ is the difference between coefficients at $t$ and $t-1$,
taking the coefficient at $-1$ to be zero. For $a\le b$ the coefficient of $q^u$
in $[a][b]$ counts $0\le x<a$ with $0\le u-x<b$, hence equals
$\min(u+1,a,a+b-1-u)$ for $0\le u\le a+b-2$.
Thus every string product increases to the common center of the product.''')
fix(r'\href{https://arxiv.org/abs/2505.09821}{arXiv:2505.09821} (2025).',r'''\emph{Advances in Applied Mathematics} \textbf{169} (2025), 102911.
\href{https://doi.org/10.1016/j.aam.2025.102911}{doi:10.1016/j.aam.2025.102911}.
Numbering follows \href{https://arxiv.org/abs/2505.09821}{arXiv:2505.09821}.''')
fix('The additional scalar and variance',r'The additional scalar and variance')
fix('are regression tests.',r'''are regression tests. The latter check uses the Gaussian Pascal recurrence
for $1\le m\le40$. Writing $b_j=[q^j]B(2m,m)$, it checks the integer equality
$3\sum_j(2j-m^2)^2 b_j=(2m+1)m^2\sum_j b_j$,
equivalent to the variance identity in Section~7.3.''')
fix('a positive margin','a positive margin') if 'a positive margin' in s else None
fix(r'The programs use real Arb balls',r'The programs use real Arb balls')
fix('the six modes\nin Table', 'the six modes\nin Table')
fix('The upper bound, here 80, can be increased\nto 100.', 'The program accepts upper bounds through 100 in this mode.')
fix(r'The program uses signed 128-bit',r'In the default build the program uses signed 128-bit')
fix('Krishiv Vaid', 'Krishiv Vaid')
fix(r'$\mathbb E(e^{i\theta Y_0}',r'$\mathbb E(e^{i\theta Y_0}') if r'$\mathbb E(e^{i\theta Y_0}' in s else None
fix(r'\mathbf{1}_{w\ge85}',r'\mathbf{1}_{w\ge85}')
fix('Supply acknowledgements, funding and contribution disclosures.', 'Acknowledgements, funding and AI contribution disclosure')
fix(r'This proves $B(2r,r)',r'This proves $B(2r,r)')
f.write_text(s)
fix(r'\begin{table}[htbp]\centering\small'+'\n'+r'\caption{Results',r'\begin{table}[htbp]\centering\small'+'\n'+r'\caption{Results')
i=s.index("The timed run took")
j=s.index(r"\lead{Independent polynomial checks}",i)
k=s.rindex(r"\end{table}",0,i)
s=s[:k]+r"""\par\medskip
\begin{minipage}{.93\linewidth}\footnotesize
"""+s[i:j]+r"""\end{minipage}
\end{table}
"""+s[j:]
fix('the comparison after','the comparison after')
fix(r'\lead{Independent polynomial checks}',r'\par\lead{Independent polynomial checks}')
fix('Computational record', 'Computational record') if 'Computational record' in s else None
fix('Set $P=N_k^2$', 'Set $P=N_k^2$')
fix(r'by decreasing integral comparison. For $\lambda>0$ put',r'''by decreasing integral comparison. Indeed the derivative of $u/(e^u-1)$
has numerator $e^u(1-u)-1$ with derivative $-ue^u\le0$ and value
zero at $u=0$. Expanding the integrand in exponentials gives
$\int_0^\infty u/(e^u-1)\,du=\sum_{j\ge1}j^{-2}=\pi^2/6$.
For $\lambda>0$ put''')
fix(r'\begin{lemma}[Euler factors]',r'\begin{lemma}[Euler factors]')
fix('the negative term','the negative term') if 'the negative term' in s else None
fix(r'These are telescoping identities.',r'''Indeed $1-[a]/[a+1]=q^a/[a+1]$ and
$1-q[a]/[a+1]=1/[a+1]$. Expanding one minus each four-factor
product by successive differences gives both identities.''')
fix(r'$\deg Q=2d-4$',r'$\deg Q=2d-4$')
fix(r'Each summand of \eqref{eq:A1}',r'Each summand of \eqref{eq:A1}')
fix('Together with the contour argument in the main text, these results give the stated theorem.',r'''For clarity, the bound follows by minimizing
$i^2+(h-i)^2=h^2/2+2(i-h/2)^2$ over integral $i$, with minimum
$\lceil h^2/2\rceil$. Together with the contour argument this gives
Theorem~\ref{main}.''')
f.write_text(s)
