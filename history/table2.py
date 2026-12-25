"""Keep the Section 6 introduction and Table 2 together."""
from pathlib import Path
p=Path("outputs/narayana-paper.tex")
s=p.read_text()
i=s.index(r'The program \texttt{local.cpp} checks lower bounds')
j=s.index(r'\caption{Lower bounds for the signed sum',i)
s=s[:i]+r'''For real scales, including variations due to discrete endpoints, \texttt{local.cpp}
checks the bounds on the signed sum \eqref{eq:5} in the order shown in Table~\ref{tab:local}.

\begin{table}[!htbp]\centering\small
'''+s[j:]
p.write_text(s)
