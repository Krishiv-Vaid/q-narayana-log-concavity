from pathlib import Path
import re,textwrap
old=Path("outputs/revision/narayana-revised.tex").read_text()
example=next(Path('work/example').glob('*.txt')).read_text()
head=Path('work/journal-head.tex').read_text()
head=head.replace(r'\newcommand{\Affiliation}',r'\newcommand*{\Affiliation}').replace(r'\newcommand{\AuthorEmail}',r'\newcommand*{\AuthorEmail}').replace(r'\newcommand{\AuthorThanks}',r'\newcommand*{\AuthorThanks}').replace(r'\newcommand{\RepositoryURL}',r'\newcommand*{\RepositoryURL}').replace(r'\newcommand{\ReleaseDOI}',r'\newcommand*{\ReleaseDOI}')
s=head+'\n'+Path('work/journal-intro.tex').read_text().rstrip()+' '+old[old.index('Set $P=N_k^2$'):old.index(r'\bigskip'+'\n'+r'\section*{Acknowledgements}')]
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
for title,tag in zip(re.findall(r'^\\section\{(.+)\}$',s,re.M)[2:],['contour','central','short','local','outer','transfer','checks']):
 sub(r'\section{'+title+'}',r'\section{'+title+r'}\label{sec:'+tag+'}')
sub(r'In particular $D_k$ vanishes below $k$. It suffices',r'''
\lead{Low degrees}
In particular $D_k$ vanishes below $k$. It suffices''')
sub(r'Choose $t=e^{-\lambda}$',r'''\lead{Choice of radius}
Choose $t=e^{-\lambda}$''')
sub(r'Here $j(a)$ counts occurrences preceding the indicated occurrence of $a$.', r'Write $b\prec a$ when the indicated occurrence of $b$ precedes that of $a$ in $\mathcal A$, and let $j(a)$ count the preceding entries. Then')
sub(r'\sum_a\frac',r'\sum_{a\in\mathcal A}\frac')
sub(r'For success probability $p_j$,'+'\n'+r'$|1-p_j+p_je^{it}|^2=1-4p_j(1-p_j)\sin^2(t/2)$.',r'''For success probability $p_j$ we have
\[
 |1-p_j+p_je^{it}|^2=1-4p_j(1-p_j)\sin^2(t/2).
\]''')
a=s.index(r'\begin{tikzpicture}')
b=s.index(r'\end{tikzpicture}',a)
s=s[:a]+r'''\begin{tikzpicture}[x=1cm,y=1cm,>=stealth,font=\small]
  % Schematic in (scaled angle, radius). Both axes are unscaled.
  \draw[->,thin] (-.18,0)--(9.65,0) node[right] {$w$};
  \draw[->,thin] (0,-.11)--(0,3.55) node[above] {$|z|$};
  \draw[thin,densely dotted] (0,1)--(3.75,1) (3.75,0)--(3.75,2.85)
                             (9,0)--(9,1);
  \node[left] at (0,2.85) {$t=e^{-x/R}$};
  \node[left] at (0,1) {$e^{-2/R}$};
  \node[below] at (0,0) {$0$};
  \node[below] at (3.75,0) {$w=4$};
  \node[below] at (9,0) {$w=\pi R$};
  \draw[thick] (0,2.85)--(3.75,2.85)--(3.75,1)--(9,1);
  \draw[thick,->] (0,2.85)--(2.15,2.85);
  \draw[thick,->] (3.75,2.85)--(3.75,1.82);
  \draw[thick,->] (3.75,1)--(6.55,1);
  \node[above] at (1.875,2.92) {Central arc};
  \node[right] at (3.83,1.93) {Radial segment};
  \node[above] at (6.375,1.07) {Outer arc};
  \foreach \u/\v in {0/2.85,3.75/2.85,3.75/1,9/1}
    \fill (\u,\v) circle (1.35pt);
'''+s[b:]
sub(r'Upper path in coordinates $(w,|z|)$, where $w=R\arg z$. The arrows indicate orientation. The drawing is schematic for $x<2$, with neither axis to scale.',r'The upper contour $\Gamma^+$ for $x<2$, in coordinates $(R\arg z,|z|)$. Arrows give the direction of integration. Neither axis is to scale.')
sub(r'\caption{Contributions to the normalized lower bound.}',r'\caption{Contributions to the normalized lower bound.}\label{tab:margin}')
sub(r'\caption{The tests on $\mathcal S$ at $x=2$.}',r'\caption{Lower bounds for the signed sum $\mathcal S$ at $x=2$.}\label{tab:local}')
sub(r'Table~1',r'Table~\ref{tab:margin}')
sub(r'Table~2',r'Table~\ref{tab:local}')
sub(r'\begin{tabular}{lr}',r'\begin{tabular*}{.76\linewidth}{@{\extracolsep{\fill}}lr@{}}')
sub(r'\begin{tabular}{cll}',r'\begin{tabular*}{.94\linewidth}{@{\extracolsep{\fill}}cll@{}}')
sub(r'\begin{tabular}{@{}llrr@{}}',r'\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}llrr@{}}')
sub(r'\end{tabular}',r'\end{tabular*}')
sub(r'\begin{minipage}{.93\linewidth}',r'\begin{minipage}{\linewidth}')
sub('Integral bounds are rounded outward.\nTimes are elapsed seconds per executable.',r'Bounds are rounded outwards. Times are in seconds.')
sub('The timed run took 339 seconds including compilation on an Apple',r'\textsc{Note.}\enspace The timed run took 339 seconds including compilation on an Apple')
sub('The tests', 'The tests') if 'The tests' in s else None
sub(r'\lead{Choice of constants}',r'\subsection{Choice of constants}')
sub(r'We use Gaussian unimodality and',r'We use Gaussian unimodality~\cite{OHara} and')
sub(r'\subsection{Consequences}',r'\subsection{Consequences}\label{sec:consequences}'+'\n'+r'\begin{proof}[Proof of Lemma~\ref{lem:boundary}]')
sub(r'Together with the contour argument this gives'+'\n'+r'Theorem~\ref{main}.',r'''\end{proof}
Together with the contour argument, Lemma~\ref{lem:boundary}
completes the proof of Theorem~\ref{main}.''')
sub(r'\begin{remark}[A possible algebraic proof]',r'\begin{remark}[A possible algebraic proof]\label{rem:extension}')
sub(r'\begin{conjecture}',r'\begin{conjecture}\label{conj:layers}')
sub(r'\textnormal{\ttfamily ball.hpp}.',r'\textnormal{\ttfamily ball.hpp}. For background on validated numerics, see Tucker~\cite{Tucker}.')
sub(r'\textbf{742,576 verified certificates}',r'$742\,576$ verified certificates')
sub(r'\par\lead',r'\lead')
sub(r'\textbf{symmetric unimodal}',r'\emph{symmetric unimodal}')
sub(r'\textbf{auxiliary inequality}',r'\emph{auxiliary inequality}')
sub(r'\begin{verbatim}',r'\begingroup\small'+'\n'+r'\begin{verbatim}')
sub(r'\end{verbatim}',r'\end{verbatim}'+'\n'+r'\endgroup')
s+=r'''
\section*{Code and reproducibility}
The accompanying source distribution includes the four programs in
Table~\ref{record}, their supporting files, the independent polynomial
checks and the execution logs.
\ifprovided{\RepositoryURL}{The source repository is
  \href{\RepositoryURL}{\expandafter\nolinkurl\expandafter{\RepositoryURL}}.}
\ifprovided{\ReleaseDOI}{The archived release is available at
  \href{https://doi.org/\ReleaseDOI}{doi:\ReleaseDOI}.}

The main verification requires a POSIX shell, a C++17 compiler with
checked 128-bit integer arithmetic, and development headers and libraries
for FLINT~3, GMP and MPFR. The polynomial audit used
\texttt{python-flint} version 0.9.0. From the distribution root, run
\begingroup\small
\begin{verbatim}
sh run.sh
python3 audit/bruteforce.py
python3 audit/constants.py
\end{verbatim}
\endgroup
The first command generates the certificates without reading saved
results. The second checks both ranges in Section~\ref{checks} and
returns a nonzero exit status on failure. The third checks scalar
estimates, the central variance and the sizes of the certificate
families. The corresponding outputs are \texttt{run.log},
\texttt{brute.log} and \texttt{logs/constants.log}. The separate
run through $h=80$ is recorded in \texttt{logs/layers80.log}.

\section*{Disclosure of assistance}
OpenAI's Codex assisted with the mathematical argument, preparation
and revision of the manuscript, implementation of the verification
programs and execution of the reported checks. Remark~\ref{status}
describes the scope of the verification.

\ifprovided{\AuthorThanks}{\section*{Acknowledgements}
\AuthorThanks\par}

\begingroup
\small
'''
bib=example[example.index(r'\begin{thebibliography}'):example.index(r'\end{document}')].strip()
bib=bib.replace(r'Paper No.~102911;',r'Paper No.~\href{https://doi.org/10.1016/j.aam.2025.102911}{102911}. Numbering follows')
s+=bib+'\n\\endgroup\n\n\\end{document}\n'
s=re.sub(r'\n*(\\section\{)',lambda m:'\n\n% '+'-'*64+'\n'+m[1],s)
s=re.sub(r'\n*(\\subsection\*?\{)',lambda m:'\n\n'+m[1],s)
s=s.replace(r'\par Each', '\n\nEach').replace(r'\par After','\n\nAfter').replace(r'\par If','\n\nIf').replace(r'\par The','\n\nThe')
s=s.replace(r' \end{proof}', '\n'+r'\end{proof}')
out=[]
for line in s.splitlines():
 if len(line)>105 and not line.lstrip().startswith(('%',r'\newcommand',r'\section',r'\subsection')):
  line='\n'.join(textwrap.wrap(line,width=88,break_long_words=False,break_on_hyphens=False,replace_whitespace=False))
 out.append(line.rstrip())
Path('outputs/narayana-paper.tex').write_text('\n'.join(out)+'\n')

