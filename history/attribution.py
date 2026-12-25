"""Apply the author's contribution statement and verification wording."""
from pathlib import Path
p=Path('outputs/narayana-paper.tex')
s=p.read_text()
i=s.index("OpenAI's Codex reran the original numerical programs")
j=s.index("The direct polynomial", i)
s=s[:i]+r"""The author reran the original numerical programs, ported the subdivision algorithm to FLINT ball arithmetic, and ran both the port and the checked integer verifier. OpenAI's Codex was used to assist with software implementation and the execution of computational verification checks. """+s[j:]
i=s.index("OpenAI's Codex assisted with the mathematical argument")
j=s.index(r"\ifprovided{\AuthorThanks}",i)
s=s[:i]+r"""The author used OpenAI's Codex to help develop and check the mathematical arguments and proofs, draft and edit the manuscript, format it in \LaTeX{}, implement the verification software, and run the computational checks. The author takes full responsibility for the mathematical and computational content of this manuscript.

"""+s[j:]
s=s.replace(r'\setlength{\itemsep}{3pt plus 1pt minus 1pt}',r'\setlength{\itemsep}{2pt plus 1pt minus 1pt}')
assert s.count(r'For an indeterminate $q$, set') == 1
s=s.replace(r'For an indeterminate $q$, set','Green~\\cite{Green} presents a proof of the same\nconjecture using a different approach.\n\nFor an indeterminate $q$, set')
assert s.count(r'\bibitem{Krattenthaler}') == 1
s=s.replace(r'\bibitem{Krattenthaler}','\\bibitem{Green}\nH.~Green,\n\\emph{Coefficientwise log-concavity of the $q$-analogue of\nthe $m$-Narayana numbers},\npreprint (2026),\n\\href{https://hexagonmath.org/2612.04778v1}{hexagon:2612.04778v1}.\n\n\\bibitem{Krattenthaler}')
s=s.rstrip('\n')
p.write_text(s)
