"""Replay the last author-field edit."""
from pathlib import Path
p=Path("outputs/narayana-paper.tex")
s=p.read_text().replace('Fill the five empty fields as appropriate.', 'Fill the remaining three fields as appropriate.')
s=s.replace(r'\newcommand*{\Affiliation}{}     % TODO: institutional affiliation or address',r'\newcommand*{\Affiliation}{University of Waterloo}')
s=s.replace(r'\newcommand*{\AuthorEmail}{}     % TODO: correspondence address',r'\newcommand*{\AuthorEmail}{kvaid@uwaterloo.ca}')
p.write_text(s)
