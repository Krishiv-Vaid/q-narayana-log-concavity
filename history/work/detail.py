from pathlib import Path
import re
p=Path('outputs/narayana-paper.tex')
s=p.read_text()
i=s.index(r'\begin{figure}')
j=s.index(r'\end{figure}',i)+len(r'\end{figure}')
k=s.index('% ----',j)
s=s[:i]+s[j:k].lstrip()+'\n'+s[i:j]+'\n\n'+s[k:]
a=s.index('Since $|(j-(2m-1)/2)/R|')
b=s.index('Using $1-y',a)
s=s[:a]+r'''Write $p_j=\mathbb P(X_j=1)$ and $\xi_j=(j-(2m-1)/2)/R$.
The odds are $e^{-2\xi_j}$. Since $|\xi_j|\le a<.225$,
\[
 p_j(1-p_j)=\frac{e^{-2\xi_j}}{(1+e^{-2\xi_j})^2}
 =\frac{1}{4\cosh^2\xi_j}\ge\frac{1}{4\cosh^2(.225)}>.23.
\]
The squared modulus of the $j$th factor is
\[
 |1-p_j+p_je^{it}|^2=1-4p_j(1-p_j)\sin^2(t/2).
\]
'''+s[b:]
s=s.replace(r'\textit{2020 Mathematics Subject Classification.}',r'\textit{MSC 2020.}')
s=s.replace(r'\begin{figure}[htbp]',r'\begin{figure}[!htbp]')
s=s.replace(r'\thispagestyle{plain}',r'\thispagestyle{plain}')
s=s.replace(r'\newcommand*{\AuthorEmail}{}',r'\newcommand*{\AuthorEmail}{}')
s=s.replace(r'\href{mailto:\AuthorEmail}{\texttt{\AuthorEmail}}',r'\href{mailto:\AuthorEmail}{\expandafter\nolinkurl\expandafter{\AuthorEmail}}')
s=s.replace('the sizes of the certificate\nfamilies.', 'the numbers of certificates.')
s=s.replace(r'\begin{thebibliography}{99}',r'\begin{thebibliography}{99}'+'\n'+r'\setlength{\itemsep}{3pt plus 1pt minus 1pt}')
s=s.replace('the first $32$ positions at either end of every row', 'the first $32$ positions at either end of each row')
s=s.replace(r'\textit{Keywords.}',r'\textit{Keywords.}')
s=s.replace('Its finite comparisons do not certify an infinite family.', 'It checks only finite ranges.')
s=s.replace('In particular $D_k$ vanishes below $k$.',r'Equation~\eqref{eq:2} shows that $D_k$ vanishes below degree $k$.')
s=s.replace('This gives the middle case or cases by multiplication.', 'Multiplying the two comparisons with the adjacent entries proves the claim at the middle position or positions.')
s=s.replace(r'\section*{Code and reproducibility}',r'\section*{Code and reproducibility}'+'\n'+r'\phantomsection\addcontentsline{toc}{section}{Code and reproducibility}')
s=s.replace(r'\section*{Disclosure of assistance}',r'\section*{Disclosure of assistance}'+'\n'+r'\phantomsection\addcontentsline{toc}{section}{Disclosure of assistance}')
s=s.replace(r'\begin{thebibliography}{99}',r'\phantomsection\addcontentsline{toc}{section}{References}'+'\n'+r'\begin{thebibliography}{99}')
s=s.replace(r'\begin{theorem}\label{main}',r'\begin{theorem}\label{main}')
s=s.replace(r'\begin{proof}[Proof of Lemma~\ref{lem:boundary}]'+'\n\n',r'\begin{proof}[Proof of Lemma~\ref{lem:boundary}]'+'\n')
s=s.replace(r'\begin{table}[htbp]',r'\begin{table}[!htbp]')
s=s.replace('the verification materials.', 'the verification materials.')
s=s.replace('Coefficientwise log-concavity of the q-m-Narayana numbers\n% Standalone','Coefficientwise log-concavity of the q-m-Narayana numbers\n% Standalone')
s=s.replace(r'\emph{Advances in Applied Mathematics}',r'\emph{Advances in Applied Mathematics}')
s=s.replace(r'\label{sec:local}',r'\label{sec:local}')
s=re.sub(r'\n{3,}', '\n\n',s)
p.write_text(s)

