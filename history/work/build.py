from pathlib import Path
import re
base=Path('outputs/revision')
s=Path('outputs/stage1/narayana-stage1.tex').read_text().splitlines()
t=re.sub(r'^@@(\d+):(\d+)$',lambda m:'\n'.join(s[int(m[1])-1:int(m[2])]),Path('work/expand').read_text(),flags=re.M)
def fix(u,v):
    global t
    assert u in t,u
    t=t.replace(u,v)
fix(r'\TODO{Author name and order}',r'\textbf{Krishiv Vaid}')
fix(r'\newtheorem*{comparison}',r'''\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{conjecture}[theorem]{Conjecture}
\newtheorem*{comparison}''')
fix("OpenAI's Codex reran the supplied C++ programs with notation changes. The earlier extended-precision run changed the numerical routines and acceptance margin but reused the subdivision logic. Neither run is an independent implementation of the analytic argument.",r"""OpenAI's Codex reran the original numerical routines and ported the three numerical programs to FLINT balls, retaining their subdivision logic. Codex ran the port and the checked integer verifier. These runs share the analytic design. No independent human reproduction of the full verification is claimed.""")
fix(r'The case $h=0$ is immediate.',r'At $h=0$ the constraint $U+N\le0$ forces $U=N=0$, leaving no $y$ to test.')
fix('Use a C++17 compiler and a POSIX shell','Use FLINT 3 with its development headers, GMP, MPFR, a C++17 compiler and a POSIX shell')
fix('the six rows of estimates','the six modes')
fix('the second derivative here, meaning','the derivative of the second term, namely')
fix(r'\begin{lemma}[Amplitude]',r'\begin{lemma}[Amplitude]')
fix('%%TABLE%%',r'''\begin{table}[htbp]\centering\small
\caption{Results from \texttt{run.sh}. Integral bounds are rounded outward.
Times are elapsed seconds per executable.}\label{record}
\begin{tabular}{@{}llrr@{}}
\toprule Program & Test & Bound or count & Seconds\\\midrule
\texttt{integrate.cpp} & Main lower sum & $>.70645359$ & $.031$\\
 & Gaussian through 15 & $<.41786774$ & \\
 & Envelope & $<10.02223381$ & \\\midrule
\texttt{local.cpp}& Variance & $63\,921$ & $267.131$\\
 & Mode 1 & $75\,734\,715$ & \\
 & Mode 2 & $79\,435\,620$ & \\
 & Mode 3 & $113\,836\,959$ & \\
 & Mode 4 with alternative & $161\,594\,748$ & \\\midrule
\texttt{proof.cpp}& Noncompact, large & $2\,412$ & $35.729$\\
 & Noncompact, intermediate & $148\,340$ & \\
 & Compact, large & $150\,692$ & \\
 & Compact, intermediate & $277\,390$ & \\\midrule
\texttt{verify\_layers.cpp}& $1\le h\le64$ & $742\,576$ & $32$\\
\bottomrule
\end{tabular}
\end{table}
The timed run took 339 seconds including compilation on an Apple
Silicon Mac (arm64, macOS 26.5.2, Apple Clang 21.0.0, FLINT 3.6.0,
three angle workers and six integer workers). The integer and total
times use whole-second clock readings. Other verification jobs ran
concurrently for part of this measurement. The optional extension
below is excluded from this total.
''')
fix('%%EXTRA%%',r'''\begin{remark}[A possible algebraic proof]
Since $D_k=\sum_{h=0}^{2k}D_{k,h}$, the comparison after \eqref{eq:A6}
would give the entire theorem without the contour argument if
\eqref{eq:A4} held at all layers. An additional run of
\texttt{verify\_layers.cpp} with $H=80$ verified $1\,791\,740$
certificates through that layer. It uses checked signed 256-bit
coefficients represented by two 128-bit limbs. This extension is
evidence for the next conjecture and is not used above.
\end{remark}
\begin{conjecture}
For every $m,h\ge0$ and $U,N\ge0$ with $U+N$ even and at most $2h$,
the polynomials \eqref{eq:A3} satisfy $M_y\succeq M_{y+2}$
whenever $0\le y<(U+N)/2$ and $y\equiv h-U\pmod 2$.
\end{conjecture}
To reproduce the extension, use the following commands.
\begin{verbatim}
c++ -std=c++17 -O3 -pthread -DWIDE verify_layers.cpp -o layers
./layers 80
\end{verbatim}
The second argument to the shell command, here 80, can be increased
to 100. We report no result beyond 80. An overflow aborts the program
and cannot count as a failed inequality or a successful certificate.''')
fix(r'\clearpage',r'\bigskip')
fix(r'The second argument to the shell command, here 80',r'The upper bound, here 80')
fix('The integral kills every nonzero integer frequency.',r'The integral of $e^{ilv}$ over $[-\pi,\pi]$ is $2\sin(l\pi)/l=0$ for each nonzero integer $l$.')
fix('The zero case is automatic if the right member of',r'If the right member of')
fix(r'vanishes. Otherwise the comparison',r'vanishes, $M_y\succeq0$ follows from the defining sum. Otherwise the comparison')
fix(r'Let $\omega_j$ be the normalized positive weights,',r'Let $\omega_j$ be the normalized positive weights,')
fix(r'Here $j(a)$ counts',r'Here $j(a)$ counts')
fix('Both blocks use the same alternative.', 'The code takes the minimum lower and maximum upper values before testing the alternative, so both blocks use the same alternative.')
fix('and likewise for $x\',j,u$.',r"""and
\[
 B(x',2j)=\sum_u q^{(2j-u)(s-u)} B(s,u) B(x'-s,2j-u).
\]""")
fix(r'\mathcal{S} f',r'\mathcal{S} f')
fix(r'\mathbf1',r'\mathbf{1}')
fix(r'\textbf{742,576 verified certificates}',r'\textbf{742,576 verified certificates}')
fix('all indices in', 'all indices in')
fix('A mesh sum is',r'Here and in the code a variable above the cap is treated as equal to the cap when forming truncated interval endpoints. A mesh sum is')
fix('below $10^{-8}$. Compact', 'below $10^{-8}$. Compact')
fix(r'\begin{lemma}[Cell enclosures]',r'\begin{lemma}[Cell enclosures]')
fix('a Gaussian binomial, so', 'a Gaussian binomial, so')
(base/'narayana-revised.tex').write_text(t)
