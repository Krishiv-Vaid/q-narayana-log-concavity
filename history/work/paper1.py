from pathlib import Path
import re
src=Path("work/full/Proof.md").read_text().splitlines()
out=[]
def put(s):
    out.append(s.strip())
def raw(i,j):
    return '\n'.join(src[i-1:j]).strip()
def math(s,i):
    if i<370:
        s=s.replace(r'\mathcal D',r'\mathcal{S}').replace(r'\mathcal A',r'\mathcal{A}')
        s=s.replace(r'D_0',r'\Delta_0').replace('A(w)',r'\alpha(w)').replace(r'A(\min',r'\alpha(\min')
        s=s.replace(r'\rho e',r'\zeta e').replace(r'\sqrt\rho',r'\sqrt{\zeta}')
        if i>=206:s=re.sub(r'(?<![a-zA-Z\\])C(?![a-zA-Z])',r'\\gamma',s)
        if i>=113:s=re.sub(r'(?<![\\a-zA-Z])D(?![A-Z])',r'\\nu ',s)
        if 132<=i<=147 or i==286 or 311<=i<=316:
            s=s.replace("B_t",r'\beta_{\tau}')
            s=re.sub(r'\\[a-zA-Z]+|[ABt]',lambda m:{'A':r'\rho ','B':r'\sigma ','t':r'\tau '}.get(m[0],m[0]),s) if i!=286 else s.replace('A\\le',r'\rho\le').replace('B\\le',r'\sigma\le').replace('1-B',r'1-\sigma').replace('87B',r'87\sigma').replace('+B^',r'+\sigma^')
        s=s.replace(r'\rm lower',r'\mathrm{lo}').replace(r'\rm upper',r'\mathrm{up}').replace(r'\rm actual',r'\mathrm{act}').replace(r'\rm odd',r'\mathrm{odd}')
        if i<=54:s=re.sub(r'\\[a-zA-Z]+|l',lambda m:r'\ell ' if m[0]=='l' else m[0],s)
        if i>=46:
            s=re.sub(r'\\[a-zA-Z]+|h',lambda m:r'\eta ' if m[0]=='h' else m[0],s)
        if 186<=i<=275:
            s=s.replace('H_0','H_{0}').replace('H_{0}','XZERO').replace('H',r'H_*').replace('XZERO','H_0')
    else:
        s=re.sub(r'f\(([^()]+)\)',r'[\1]!',s)
        if 409<=i<=426:
            s=re.sub(r'\\[a-zA-Z]+|[AC]',lambda m:{'A':r'\bar{k}','C':r'\bar{\ell}'}.get(m[0],m[0]),s)
        if i>=504:
            s=re.sub(r'\\mathcal C\(([^)]*(?:\([^)]*\))?[^)]*)\)',r'\\mathcal{C}_{\1}',s) if 'j+1' not in s else s.replace(r'\mathcal C(n_i-2(j+1))',r'\mathcal{C}_{n_i-2(j+1)}')
            s=s.replace(r'\mathcal C(n_i)',r'\mathcal{C}_{n_i}')
            s=re.sub(r'D(?!_)',r'\\delta_y ',s)
        if 536<=i<=543:
            s=re.sub(r'\\[A-Za-z]+|[de]',lambda m:{'d':'{i_1}','e':'{i_2}'}.get(m[0],m[0]),s)
    return s.rstrip()
def md(i,j,*changes):
    s=raw(i,j)
    for a,b in changes:
        assert a in s,(i,a)
        s=s.replace(a,b)
    def replace(m):
        p=i+s[:m.start()].count('\n')
        if m[1]=='$':return '$'+math(m[2],p)+'$'
        f=math(m[2].strip(),p)
        return '\n'+(r'\begin{equation}'+'\n'+f.replace(r'\tag{',r'\lab{')+'\n'+r'\end{equation}' if r'\tag' in f else '\\[\n'+f+'\n\\]')+'\n'
    s=re.sub(r'(\$\$|\$)(.*?)\1',replace,s,flags=re.S)
    s=re.sub(r'\*\*(.*?)\*\*',lambda m:(r'\texttt{' if '.' in m[1] or m[1] in ('pl','pu','env') else r'\textbf{')+m[1]+'}',s)
    s=re.sub(r'\x60(.*?)\x60',lambda m:r'\texttt{'+m[1].replace('_',r'\_')+'}',s)
    s=re.sub(r'Section ([1-8])',lambda m:'Section~'+str(int(m[1])+1),s).replace('Sections 4–7','Sections~5--8')
    s=s.replace('Section A.',r'Appendix~A.').replace('’',"'").replace('–','--')
    s=re.sub(r'(?<![a-zA-Z\\])\((A?[1-8])\)',r'\\eqref{eq:\1}',s)
    s=re.sub(r'\n+\\(begin\{equation\}|\[)',r'\n\\\1',s)
    s=re.sub(r'\\(end\{equation\}|\])\n+',r'\\\1\n',s)
    put(s)
put(r"""
% Full standalone draft. Compile twice to resolve cross-references.
\documentclass[11pt,letterpaper]{article}
\usepackage[margin=1in,headheight=15pt]{geometry}
\usepackage{amsmath,amsthm,amssymb,booktabs,xcolor,tikz}
\usepackage{microtype,fancyhdr}
\definecolor{navy}{HTML}{183450}
\definecolor{pine}{HTML}{08685F}
\usepackage[colorlinks=true,linkcolor=navy,citecolor=pine,urlcolor=pine,bookmarksnumbered=true]{hyperref}
\hypersetup{pdftitle={Coefficientwise log-concavity of the q-m-Narayana numbers}}
\newcommand{\TODO}[1]{\textcolor{red!70!black}{\textsf{[TODO\,---\,#1]}}}
\newcommand{\lab}[1]{\tag{#1}\label{eq:#1}}
\newcommand{\lead}[1]{\par\smallskip\noindent\textbf{\color{pine}#1.}\enspace\ignorespaces}
\newtheorem{theorem}{Theorem}[section]
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
\newtheorem*{comparison}{Comparison lemma}
\setlength{\emergencystretch}{2em}
\setlength{\parskip}{2pt plus 1pt}
\raggedbottom
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\footnotesize\scshape\color{navy}Coefficientwise log-concavity}
\fancyhead[R]{\footnotesize\color{pine}Research draft}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{.3pt}
\begin{document}
\thispagestyle{plain}
\noindent{\sffamily\small\color{pine} ALGEBRAIC COMBINATORICS\hfill PROPOSED COMPUTER-ASSISTED PROOF}
\par\smallskip\hrule\bigskip
{\noindent\huge\bfseries\color{navy}Coefficientwise log-concavity of the\\
$\boldsymbol q$-$\boldsymbol m$-Narayana numbers\par}
\medskip
\noindent\TODO{Author name and order}\\
\TODO{Affiliation}\\
\TODO{Corresponding email}
\begin{abstract}
We present a computer-assisted argument for Conjecture~2 of Rodelet--Causse and Tevlin. A finite family of algebraic certificates controls the first 32 positions from either end of every row and an initial segment of every difference polynomial. We handle the remaining coefficients by deforming the contour in Cauchy's formula. The estimates leave a normalized margin of at least $0.123$. The algebraic argument depends essentially on Qin's unimodality theorem.
\end{abstract}
\section{Introduction}
For the indeterminate $q$, define
\[
 [j]=\frac{1-q^j}{1-q},\qquad [j]!=\prod_{v=1}^{j}[v],\qquad [0]!=1,\qquad
 B(j,i)=\frac{[j]!}{[i]!\,[j-i]!}.
\]
We set $B(j,i)=0$ unless $0\le i\le j$. Write $P\succeq Q$ if $P-Q$ has nonnegative coefficients. For integers $0\le m\le n$, put $r=n-m$ and
\[
 N_k=N_{n,k}^{(m)}(q)=\frac{B(2m,m)B(n,k)B(n,k+m)}{B(n,m)}
 \qquad(0\le k\le r).
\]
\begin{theorem}\label{main}
For $1\le k<r$ we have
\[
 \boxed{\quad D_k=N_k^2-N_{k-1}N_{k+1}\succeq0.\quad}
\]
\end{theorem}
This is the coefficientwise interpretation of Conjecture~2 in \cite{RCT}. The constant term of every $N_k$ is 1, so that of $D_k$ vanishes. The proof uses the positive expansion \cite[Eq.~(117)]{RCT} and, essentially, Qin's unimodality theorem \cite[Theorem~1.1]{Qin}. Appendix~A requires symmetric unimodality of $T_i$ for every $m$, even when $i$ is bounded. Qin \cite{Qin} and Tevlin \cite{Tevlin} are recent preprints. Tevlin's row comparison is also derived here.
\begin{remark}[Dependencies and verification]\label{status}
The comparisons in Appendix~A depend on \cite[Theorem~1.1]{Qin} for all $m$. Both \cite{Qin} and \cite{Tevlin} are recent preprints. The present computations do not verify Qin's theorem. OpenAI's Codex reran the supplied C++ programs with notation changes. The earlier extended-precision run changed the numerical routines and acceptance margin but reused the subdivision logic. Neither run is an independent implementation of the analytic argument. The separate Python program in Section~9.2 computes the defining polynomials directly. Its finite comparisons do not certify an infinite family. This manuscript has not been formally verified.
\end{remark}
\lead{Plan}
Appendix~A proves the boundary estimates. Sections~2--4 reduce the remaining problem to estimates on a central arc, a radial segment and an outer arc. Sections~5--8 establish the bounds. Section~9 records the numerical conventions, verification procedures and consistency checks. All decimals in inequalities stand for exact rational numbers.
\section{Reduction to the interior coefficients}
""")
md(21,39,('By the Appendix',r'By Appendix~A'),('Each summand',r'\par Each summand'),('Test the following two polynomials $F=P H$',r'Test $F_-=q^{-k}D_k$ and $F_+=q^{2d}D_k(1/q)$, both of the form $F=P H$'))
md(41,47,('Use the scale and coordinates','For $\\lambda>0$ put'))
put(r"""
\[
 R=\min\{\max(2m,n),2/\lambda\}.
\]
When $\lambda=0$, put $R=\max(2m,n)$. Define
\[
 x=R\lambda,\quad \eta=1/R,\qquad (a,b,c)=(m,k,\ell)/R .
\]
""")
md(54,54,('Take $2/0=\\infty$. ',''))
put(r'\section{The contour and the required estimates}')
md(58,68)
put(r"""
The argument starts at zero and varies continuously along the central arc. Let $\Gamma^+$ be the path in Figure~\ref{path}. Starting at $z=t$, traverse the circle of radius $t$ through angle $4/R$. At that angle continue radially to radius $e^{-2/R}$, then follow the inner circle to angle $\pi$. Complete the closed path by conjugation with reversed orientation. When $x=2$, the radial segment has length zero.
\begin{figure}[htbp]
\centering
\begin{tikzpicture}[x=1cm,y=1cm,>=stealth,font=\small]
\draw[->,gray] (-.15,0)--(9.65,0) node[right] {$w$};
\draw[->,gray] (0,-.12)--(0,3.7) node[above] {$|z|$};
\draw[gray,dashed] (0,1)--(3.65,1) (3.65,0)--(3.65,3) (9,0)--(9,1);
\node[left] at (0,3) {$t=e^{-x/R}$};
\node[left] at (0,1) {$e^{-2/R}$};
\node[below] at (0,0) {$0$};
\node[below] at (3.65,0) {$w=4$};
\node[below] at (9,0) {$w=\pi R$};
\draw[pine,very thick] (0,3)--(3.65,3);
\draw[pine,very thick,->] (0,3)--(2.25,3) node[midway,above,xshift=7mm]{Central arc};
\draw[navy,very thick] (3.65,3)--(3.65,1)--(9,1);
\draw[navy,very thick,->] (3.65,3)--(3.65,1.88);
\node[right,navy] at (3.79,2){Radial segment};
\draw[navy,very thick,->] (3.65,1)--(6.75,1);
\node[above,navy] at (6.3,1.04){Outer arc};
\foreach \a/\b in {0/3,3.65/3,3.65/1,9/1} \fill[navy] (\a,\b) circle (1.6pt);
\end{tikzpicture}
\caption{Upper path in coordinates $(w,|z|)$, where $w=R\arg z$. The arrows indicate orientation. The drawing is schematic for $x<2$, with neither axis to scale.}\label{path}
\end{figure}
By \eqref{eq:2}, $F(t)>0$. Cauchy's formula and conjugate symmetry give
\[
 \frac{\pi R\sqrt V}{F(t)t^{-s}}[q^s]F
 =\Re\int_{\Gamma^+}\frac{F(z)z^{-s}}{F(t)t^{-s}}\,
 \frac{R\sqrt V}{iz}\,dz .
\]
On each circular arc the final differential equals $du$. Section~8 bounds the absolute contribution after $w=4$ by $0.060$.
\section{The multiplier and the central integral}
\subsection{Amplitude of a summand}
""")
md(74,87,('the log of the normalized ratio in absolute complex value','the modulus of the continuous logarithm of the normalized ratio'),('The derivative numerator',r'\par The derivative numerator'))
put(r'\subsection{Phase of a summand}')
md(89,91,('The weighted',r'For $0\le w\le1.6/\sqrt{3.6}$, the weighted'),('At $x=2$',r'\par At $x=2$'),('The preceding ratios',r'\par The preceding ratios'))
put(r"""
\subsection{The central integral}
Let $\omega_j$ be the normalized positive weights, $a_j$ the normalized moduli of the summands and $\psi_j$ the phases including $\arg\Phi$. For $0\le u\le1.6$ the weighted triangle inequality gives
\[
 \left(\sum_j\omega_j\psi_j^2\right)^{1/2}
 \le .33Vw^3+1.04w=(.33u^3+1.04u)/\sqrt V.
\]
Since $.32u^2\le.32(1.6)^2<5.5$, \eqref{eq:3} and $\cos v\ge1-v^2/2$ imply
\[
 |\Phi|\sum_j\omega_j a_j\cos\psi_j
 \ge .999e^{-.63u^2}-.6e^{-.32u^2}\sum_j\omega_j\psi_j^2.
\]
With $V\ge3.6$, the contribution through $u=1.6$ is at least""")
md(95,98)
put(r"""For the remaining central arc use $e^{-\min(v_1,v_2)}\le e^{-v_1}+e^{-v_2}$ and the monotonicity of $\alpha$ on $[0,4]$. Since $w\le\min(u/\sqrt{3.6},4)$, the absolute contribution is at most
\begin{align*}
 &\int_{1.6}^\infty\alpha(\min(u/\sqrt{3.6},4))e^{-.32u^2}\,du\\
 &\quad+\sqrt V e^{-5.5-.03V}\int_0^4 \alpha(w)\,dw<.420+.102 .
\end{align*}""")
md(108,108)
put(r"""
\begin{table}[htbp]\centering
\caption{Contributions to the normalized lower bound.}
\begin{tabular}{lr}\toprule
Contribution & Bound\\\midrule
Initial arc through $u=1.6$ & $+.705$\\
Gaussian tail & $-.420$\\
Second envelope term & $-.102$\\
Radial segment and outer arc & $-.060$\\\midrule
Total & $+.123$\\\bottomrule
\end{tabular}
\end{table}
\section{Local estimates for short factors}
""")

md(113,123)
put(r"""
\begin{align*}
 v(p)&=\frac{p^2}{4\sinh^2p},\qquad
 G(p,w)=\frac12\log\left(1+\frac{\sin^2(pw/2)}{\sinh^2p}\right),\\
 J_0(p,w)&=\sum_{j\ge1}\frac{e^{-2jp}}{j}(jpw-\sin(jpw)).
\end{align*}""")
md(130,130)
put(r'\subsection{Bounds from the product for the hyperbolic sine}')
md(132,147,('Here is an elementary alternative','We use a product representation'),('Write $A=',r'\par Write $A='))
put(r'\section{Local interval certificate at \texorpdfstring{$x=2$}{x=2}}')
md(151,151)
put(r"""
\begin{table}[htbp]\centering
\caption{The tests on $\mathcal S$ at $x=2$.}
\begin{tabular}{cll}
\toprule Mode & Function & Required lower bound\\\midrule
0 & $v$ & $1.8\eta$\\
1 and 2 & $.33v\mp J_0/w^3$ & $0$ through $.9$\\
3 & $.63v-G/w^2$ & $0$ through $.9$\\
4 & $G/w^2-.32v$ & $0$ through $4$, or mode 5 succeeds\\
5 & $G-.03v$ & $2.75\eta$\\\bottomrule
\end{tabular}
\end{table}""")
md(161,161)
put(r'\subsection{Bounds on a cell}')
md(165,172)
put(r"""
\[
 T_3-W^2T_5\le J_0(p,w_{\mathrm{act}})/w_{\mathrm{act}}^3
 \le T_3-w^2T_5+W^4T_7,\qquad w_{\mathrm{act}}\in[w,W].
\]
The formulas obtained by differentiation of a geometric series are
\begin{align*}
 T_3/v^{3/2}&=\cosh p/3,\\
 T_5/v^{5/2}&=(2\cosh(3p)+22\cosh p)/120,\\
 T_7/v^{7/2}&=(2\cosh(5p)+114\cosh(3p)+604\cosh p)/5040.
\end{align*}""")
md(182,182)
put(r'\subsection{Mesh sums and subdivision}')
md(186,193)
put(r"""
Let
\[
 \mathcal H=\{1,3,6,10,15,20,25,30,36,42,50,60,70,82\},\qquad
 H_*=\min\{v\in\mathcal H:v\ge\nu\eta_0\}.
\]""")
md(195,201,(raw(195,195).split("A mesh sum")[0],''),('The outer intervals',r'\par The outer intervals'),('There are $2k',r'\par There are $2k'),('margin exceeding','margin of at least'))
put(r'\section{Outer estimates for individual factors}')
md(206,218)
put(r'\subsection{Intermediate angles and parameter boxes}')
md(222,234,('**Intermediate angles.** ',''),('the list in Section 5',r'$\mathcal{H}$ of Section 5'),('its square-exponential','the exponential of twice this majorant'),('On the rest',r'\par On the rest'))
put(r'\subsection{Large angles}')
md(236,269,('**Large angles.** ',''),('Summing the resulting',r'\par Summing the resulting'))
put(r"""
\begin{align*}
 &\int_s^t (L(y)+\epsilon\gamma(y))\,dy,\\
 &\int_s^t\left(\tfrac12\log(1+.5/\sinh^2 y)+\epsilon\gamma(y)\right)dy+
 \frac{1/T+\eta_0/2}{\cosh(2s)}.
\end{align*}""")
md(275,275)
put(r'\subsection{The small parameter box}')
md(279,304,('For $z>2',r'\par For $z>2'))
put(r'\section{Transfer of outer bounds to the contour}')
md(309,309)
put(r'\lead{The radial segment}')
md(311,316)
put(r'\lead{Normalization}')
md(318,330)
put(r'\lead{Integration}')
md(332,346,('Indeed the central',r'\par Indeed the central'))
put(r"""
\section{Numerical conventions and verification}
\subsection{Arithmetic and error allowances}
""")
md(350,350)
for i,title in enumerate(['Arithmetic','Elementary functions','Propagation through the tables','Accumulation'],352):
    put(r'\lead{'+title+'}')
    md(i,i,('* ',''), *([('Exponential uses',r'\par The exponential uses'),('Logarithm reduces',r'\par The logarithm reduces')] if i==353 else [('In the local tables',r'\par In the local tables'),('The $T_j$ formulas',r'\par The $T_j$ formulas')] if i==354 else []))
put(r"""
\subsection{Exact checks}\label{checks}
The command \texttt{sh run.sh} compiles and executes the three binary64 programs and the integer verifier. It requires a C++17 compiler with checked signed 128-bit arithmetic. Table~\ref{record} gives the output of the rerun. Visits are cumulative within a program. They count subdivision nodes. Each integer certificate is valid simultaneously for all $m$ by Appendix~A.4.
\begin{table}[htbp]\centering\small
\caption{Computational record. The final row counts exact integer certificates.}\label{record}
\begin{tabular}{llr}
\toprule Program & Stage & Rerun\\\midrule
\texttt{integrate.cpp}& Main lower sum & $0.70645360$\\
 & Gaussian upper sum & $0.41786774$\\
 & Envelope upper sum & $10.02223380$\\\midrule
\texttt{local.cpp}& Variance & $63\,921$\\
 & Mode 1 & $75\,734\,715$\\
 & Mode 2 & $79\,435\,620$\\
 & Mode 3 & $113\,836\,959$\\
 & Mode 4 with alternative & $161\,594\,748$\\\midrule
\texttt{proof.cpp}& Noncompact, large angles & $2\,412$\\
 & Noncompact, intermediate & $148\,340$\\
 & Compact, large angles & $150\,692$\\
 & Compact, intermediate & $277\,390$\\\midrule
\texttt{verify\_layers.cpp}& $1\le h\le64$ & $742\,576$\\
\bottomrule
\end{tabular}
\end{table}

\noindent Total wall time for \texttt{sh run.sh}, including compilation, was
\TODO{Insert measured runtime of run.sh}. The machine used was
\TODO{Insert hardware and compiler details for that timed run}.

\lead{Independent polynomial checks}
The program \texttt{audit/bruteforce.py} uses \texttt{python-flint} and \texttt{fmpz\_poly}. It forms $[j]!$ by multiplying $1+q+\cdots+q^{v-1}$ for $1\le v\le j$, computes each $B(j,i)$ by polynomial division, then evaluates $N_k$ from the defining quotient in Section~1. It requires zero remainder at every division. It forms $D_k$ directly and inspects every coefficient. Neither the expansion \eqref{eq:A1} nor the numerical certificate is used.
\begin{enumerate}
\item[(a)] For $1\le n\le60$, $0\le m\le n$, $1\le k<r$, all $35\,990$ triples passed. Both halves of each row were included.
\item[(b)] For $66\le n\le105$, $0\le m\le n$, $33\le k\le r-k$, all $5\,950$ triples passed. Reflection $k\mapsto r-k$ covers the other half.
\end{enumerate}
Among rows with $n\le105$, only the range in (b), up to reflection, can invoke the contour argument in Section~2. Indeed $\min(k,r-k)\ge33$ implies $n\ge r\ge66$. Conversely the two lower bounds on $k,r-k$ give $33\le k\le\lfloor r/2\rfloor$ after reflection. Thus (b) directly checks the coefficient inequalities in the analytic regime, including positions that also admit separate algebraic arguments. It is a consistency check only. It does not validate the contour estimates or enter the proof. Reproduce the checks with
\begin{verbatim}
python3 audit/bruteforce.py --all 1 60 --analytic 66 105
\end{verbatim}

\lead{Other consistency checks}
In the earlier run with extended precision and a margin of $2\cdot10^{-5}$, the local and outer programs reached $161\,611\,605$ and $277\,439$ visits respectively. Separate 60-digit quadrature gave approximately $0.70744456$, $0.41754620$ and $10.01911120$ for the integrals in table order. Earlier exact evaluations also compared \eqref{eq:A1} to the defining quotient and \eqref{eq:A6} to direct products at $q=2,\ldots,1026$ for $2\le n\le8$, $r\ge2$, with 420 tests of \eqref{eq:A6} per point. These diagnostics are separate from the rerun in Table~\ref{record}.

\appendix
\section{Exact reduction for the first 32 positions}\label{app}
Here $h$ indexes a group in the algebraic expansion. The analytic mesh $\eta$ is no longer used. We prove the bounds needed in Section~2 simultaneously in $m,r$. We only require \eqref{eq:A4} for $0\le h\le64$.
\subsection{Ingredients}
""")
md(377,383,('the theorem of [Qin, Theorem 1.1](https://arxiv.org/abs/2611.38062)',r"Qin's theorem~\cite[Theorem~1.1]{Qin}"))
put(r"""This is the full unimodality assertion for arbitrary $m$, not the stricter statement about a subinterval of the coefficients. Qin's proof combines a recurrence, uniform Fourier estimates and exact finite computations. We use the theorem as an external input.
\begin{comparison}""")
md(385,386,('**Comparison lemma.** ',''),(' Indeed,',''))
put(r'\end{comparison}'+'\n'+r'\begin{proof}We have')
md(388,392)
put(r'\end{proof}')
md(394,394)
put(r'By Rodelet--Causse and Tevlin~\cite[Eq.~(117)]{RCT},')
md(398,405,('in [Tevlin, Corollary 2](https://arxiv.org/abs/2611.15811)',r'by Tevlin~\cite[Corollary~2]{Tevlin}'))
put(r'\subsection{A comparison valid at all indices}')
md(409,426,('After multiplication',r'\par After multiplication'))
put(r'\subsection{A sufficient inequality without denominators}')
md(430,452)
put(r'\lead{Two cases of \eqref{eq:A4} for arbitrary size}')
md(454,454,('**Two cases of (A4) for arbitrary size.** ',''),('If $U=0',r'\par If $U=0'))
put(r'\subsection*{Why the auxiliary inequality suffices}')
md(458,473)
put(r"""and likewise for $x',j,u$. Set $c=t+u$, $N=2h-c$, $b=p-2s-N$. Factorial cancellation gives
\begin{align*}
 &B(p-2s,x-s)B(x-s,2i-t)B(x'-s,2j-u)\\
 &\qquad=B(p-2s,N)B(N,2i-t)B(b,x-s-2i+t).
\end{align*}""")
md(477,482)
put(r"""
Solving for $t$ gives $2t=2i-h+c-y$, hence
\[
 t-v=\frac{U+2i-h-y}{2},\quad
 2i-t=\frac{N+2i-h+y}{2},\quad
 x-s-2i+t=\frac{b-y}{2}+e .
\]
Since $c=U+2v$, integrality of $t$ is equivalent to $y\equiv h-U\pmod 2$. Collecting the sum in \eqref{eq:A3} gives
\begin{equation}
\begin{aligned}
P_h(e)&=\sum_{s,c,v} q^{mh+s(r-p+s)+v(s-c+v)}
 B(r,p-s)B(p-s,s)\\
 &\qquad{}\times B(p-2s,N)B(s,c-v)B(c-v,v)\\
 &\qquad{}\times\sum_{y\equiv h-U\pmod 2}
 q^{(h^2+N(2s-c)+y^2)/2}M_y
 B\left(b,\frac{b-y}{2}+e\right).
\end{aligned}
\lab{A6}
\end{equation}
The ranges are
\begin{align*}
 \max(0,p-r)&\le s\le\lfloor p/2\rfloor,\\
 \max(0,2h-p+2s)&\le c\le\min(2s,2h),\\
 \max(0,c-s)&\le v\le\lfloor c/2\rfloor .
\end{align*}""")
md(500,500)
put(r'\subsection{Certificates simultaneous in \texorpdfstring{$m$}{m}}')
md(504,532)
put(r'\subsection*{Finite construction and reproducibility}')
md(536,547,('The program continues',r'\par The program continues'))
put(r"""{\small
\begin{verbatim}
c++ -std=c++17 -O3 -pthread verify_layers.cpp -o verify_layers
./verify_layers 64
\end{verbatim}
}""")
md(554,554)
put(r'\subsection{Consequences}')
md(558,561)
put(r"""
\section*{Acknowledgements}
\TODO{Supply acknowledgements, funding and contribution disclosures.}

\section*{Code availability}
The distribution contains the source files for Table~\ref{record}, \texttt{run.sh}, and the independent polynomial check in \texttt{audit/bruteforce.py}.\\
GitHub repository\quad\TODO{Insert public GitHub URL}\\
Archived release\quad\TODO{Insert Zenodo DOI}

\begin{thebibliography}{11}
\bibitem[7]{Qin} C.~Qin.
\emph{Unimodality of the $q$-super Catalan polynomials}.
Preprint, \href{https://arxiv.org/abs/2611.38062}{arXiv:2611.38062} (2026).
\bibitem[RCT]{RCT} A.~Rodelet--Causse and L.~Tevlin.
\emph{$q$-Super Catalan Numbers: Combinatorial Identities, Generating Functions, and Narayana Refinements}.
\href{https://arxiv.org/abs/2505.09821}{arXiv:2505.09821} (2025).
\bibitem[11]{Tevlin} L.~Tevlin.
\emph{$q$-$\gamma$-positivity of two $q$-Narayana polynomials}.
Preprint, \href{https://arxiv.org/abs/2611.15811}{arXiv:2611.15811} (2026).
\end{thebibliography}
\end{document}""")
t='\n\n'.join(out)
t=t.replace(r'\lead{Arithmetic}'+'\n\n',r'\lead{Arithmetic} ')
t=re.sub(r'(\\lead\{[^\n]+\})\n\n',r'\1 ',t)
t=re.sub(r'\n\n(\\\[|\\begin\{equation\})',r'\n\1',t)
Path('outputs/stage1/narayana-stage1.tex').write_text(t+'\n')

for a,b in [(r'a\ell igned','aligned'),(r'atan\eta ','atanh'),(r'\lab{\bar{k}2}',r'\lab{A2}'),(r'\mathcal{H_*}',r'\mathcal{H}'),(r'\frac \eta 2',r'\frac{\eta}{2}'),(r'\begin{thebibliography}{11}',r'\begin{thebibliography}{RCT}'),('The program continues', 'The program continues')]:
    t=t.replace(a,b)
Path('outputs/stage1/narayana-stage1.tex').write_text(t+'\n')

t=t.replace('colorlinks=true','hypertexnames=false,colorlinks=true')
t=t.replace(r'For a prefix ending at $p$, the omitted cosine tail has absolute scaled sum at most $\eta  L(p)/(2\sin(\theta/2))$ by the geometric series in the expansion of $L$, using'+'\n'+r'$|1-\zeta e^{i\theta}|\ge2\sqrt{\zeta}\,\sin(\theta/2)$.',r"""For a prefix ending at $p$, the scaled cosine tail is bounded in modulus by
$\eta L(p)/(2\sin(\theta/2))$. In the geometric series for each odd $d$, take $\zeta=e^{-2d\eta}$. Then
\[
 |1-\zeta e^{i\theta}|^2=(1-\zeta)^2+4\zeta\sin^2(\theta/2)
 \ge4\zeta\sin^2(\theta/2).
\]
The tail of the geometric series has modulus at most $e^{-2dp}\zeta/(2\sqrt{\zeta}\sin(\theta/2))$. Multiply by $2\eta/d$, use $\sqrt{\zeta}\le1$ and sum over odd $d$ to obtain the stated bound.""")
t=t.replace('Both integrands decrease on the range in use, as is seen directly by differentiation. Use left rectangles, with the first cell bounded by','Both integrands decrease on the range in use. We use left rectangles. The first cell contributes at most')
t=t.replace('This is the full unimodality assertion for arbitrary $m$, not the stricter statement about a subinterval of the coefficients.',"We need full unimodality for arbitrary $m$. We do not require strict growth on a subinterval.")
t=t.replace('For the second, write','For the second sum, write')
t=t.replace('For $H_+$ use $F=(1-q^4)P+q^4D_k$.',r'For $H_+$ use $F_+=(1-q^4)P+q^4D_k$.')
t=t.replace(r'$P$ is increasing through',r'$P$ is nondecreasing through')
t=t.replace('We have $R\\ge25$',r'Since $2/\lambda\ge\sqrt{6\cdot1056}/\pi>25$ when $\lambda>0$ and $n\ge66$, we have $R\ge25$')
t=t.replace(r'The two indices sum to',r'The two indices sum to')
t=t.replace(r'$\mathcal{H}$ of Section~6',r'the ordered set $\mathcal H$ of Section~6')
t=t.replace(r'All quotients at zero use limits.',r'All quotients at zero use limits.')
t=t.replace('The two Gaussian factors', 'The two Gaussian factors')
t=t.replace(r'For the sign this',r'For the sign this')
t=t.replace(r'\newtheorem*{comparison}',r'\theoremstyle{plain}'+'\n'+r'\newtheorem*{comparison}')
t=t.replace(r'\begin{comparison}'+'\n\n',r'\begin{comparison}'+'\n')
t=t.replace(r'$$',r'$$')
t=t.replace(r'For $w\le1.6',r'For $0\le w\le1.6')
t=t.replace(r'Here $j(a)$',r'In particular $[q^s]F_-=[q^{s+k}]D_k$ and $[q^s]F_+=[q^{2d-s}]D_k$. Here $j(a)$')
t=t.replace(r'The program also checks one further whole period with zero new coefficients of $W_i$.',r"""The program also checks one further whole period with zero new coefficients of $W_i$.

After cancelling $1-q$, the numerator degree in $R_i/(1-q)$ is $(i+1)+(2i+1)-1=3i+1$. The denominator degree is $j+(2j-1)=3j-1$. Subtracting gives $3(i-j)+2=3v_i-1$. Thus the polynomial part after multiplication by $W_{i+1}$ has degree at most $\deg W_{i+1}+3v_i-1$. If the proper fraction is $A_0(q)/B_0(q)$ and $P=2j(2j-1)$, its numerator over $1-q^P$ is $A_0(q)(1-q^P)/B_0(q)$, of degree less than $P$ because $\deg A_0<\deg B_0$. Multiplication by $\sum_{v\ge0}q^{Pv}$ repeats that block from degree zero.""")
t=t.replace(r'The final row counts exact integer certificates.',r'The final row counts exact integer certificates.')
t=t.replace(r'\begin{tabular}{llr}'+'\n'+r'\toprule Program & Stage & Rerun\\\midrule',r'\begin{tabular}{llrr}'+'\n'+r'\toprule Program & Stage & Rerun & Earlier extended run\\\midrule')
for a,b in zip(['0.70645360','0.41786774','10.02223380',r'63\,921',r'75\,734\,715',r'79\,435\,620',r'113\,836\,959',r'161\,594\,748',r'2\,412',r'148\,340',r'150\,692',r'277\,390',r'742\,576'],['0.7064535998','0.4178677373','10.0222338049',r'63\,975',r'75\,735\,111',r'79\,437\,478',r'113\,847\,719',r'161\,611\,605',r'2\,412',r'148\,347',r'150\,699',r'277\,439',r'\text{---}']):
    old='& $'+a+r'$\\'
    assert old in t
    t=t.replace(old,'& $'+a+'$ & $'+b+r'$\\')
t=t.replace(r'\begin{tabular}{llrr}',r'\setlength{\tabcolsep}{4pt}'+'\n'+r'\begin{tabular}{@{}llrr@{}}')
t=t.replace('Earlier extended run','Extended run')
t=t.replace(r'\text{---}',r'\text{\textemdash}')
t=re.sub(r'\\(eta|rho|sigma|tau|nu|ell|delta_y) +(?=[,()\]\}^_+\-/=])',r'\\\1',t)
t=t.replace(r'\eta  ',r'\eta ')
Path('outputs/stage1/narayana-stage1.tex').write_text(t+'\n')

t=t.replace('**elementary.hpp*uses',r'\texttt{elementary.hpp} uses')
t=t.replace(r'The second follows by the tangent line at sine-square $1/2$, whose oscillating term is $-\cos(j\theta)/(2\cosh(2j\eta))$, and summation by parts on that interval.',r"""For the second bound take the tangent line as a function of the squared sine at $1/2$. Its oscillating part is $-\cos(j\theta)/(2\cosh(2j\eta))$. Apply summation by parts on the interval.""")
t=t.replace(r'Among rows with $n\le105$, only the range in (b), up to reflection, can invoke the contour argument in Section~2.',r'For $n\le105$, (b) is exactly the range, up to reflection, sent to the contour argument by the cutoff in Section~2.')
t=t.replace(r'\section*{Acknowledgements}',r'\clearpage'+'\n'+r'\section*{Acknowledgements}')
t=t.replace(r'\section*{Code availability}',r'\section*{Code availability}')
t=t.replace(r'\begin{thebibliography}{RCT}',r"""\lead{Reproduction}
Use a C++17 compiler and a POSIX shell for the main checks. For the independent polynomial check the rerun used \texttt{python-flint} version 0.9.0. In a Python environment with this package installed, run the following commands from the distribution root.
\begin{verbatim}
sh run.sh
python3 audit/bruteforce.py
\end{verbatim}
The first command reads no precomputed certificates. The second defaults to the two ranges in Section~9.2 and exits with a nonzero status on failure. The files \texttt{run.log} and \texttt{brute.log} contain the output of these two runs.
\begin{thebibliography}{RCT}""")
t=t.replace(r'\texttt{python-flint} version 0.9.0',r'\texttt{python-flint} version 0.9.0')
t=t.replace(r'$\mathcal{A}',r'$\mathcal{A}')
t=t.replace(r'For the negative intervals $[s,t]$ use the smaller of the two upper bounds',r'For a subtracted interval $[s_1,s_2]$ take the smaller of the following two upper bounds.')
t=t.replace(r'\int_s^t',r'\int_{s_1}^{s_2}').replace(r'\cosh(2s)}',r'\cosh(2s_1)}')
t=t.replace('This is at most $L(p)',r'The bound on the tail is at most $L(p)')
t=t.replace(r'$[r]!^2',r'$([r]!)^2').replace(r'\frac{[r]!^2}',r'\frac{([r]!)^2}')
t=t.replace(r'\begin{figure}[htbp]',r'\begin{figure}[htbp]')
t=t.replace(r'For the first',r'For the first')
t=t.replace(r'All three are symmetric',r'All three are symmetric')
t=t.replace('the first three Gaussian factors','the three Gaussian factors')
assert '**' not in t
Path('outputs/stage1/narayana-stage1.tex').write_text(t+'\n')
