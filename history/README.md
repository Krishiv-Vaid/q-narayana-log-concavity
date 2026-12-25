# Historical programs and inputs

Use the parent directory for current verification. These archived programs include experimental methods, earlier cutoffs and obsolete drafts with the older variance formula. In particular, exploratory-proof.log used a different compact table cap. The parent's run.log is the record used for Table 3.

## Research programs

| Path | Purpose |
| --- | --- |
| outputs/verify_narayana.py | Early pure Python coefficient checks |
| outputs/narayana_certificates.py | Exact comparisons for the earlier proof note |
| outputs/verify_layers.cpp | Early integer implementation |
| work/check.py | Seeded numerical checks of the layer expansion |
| work/edges.py | Checks of shifted lower and upper coefficients |
| work/inner.py, work/pairs.py, work/simpler.py | Experiments with inner sums and paired terms |
| work/greed.py | Python certificate prototype |
| work/sc.py, work/hi.py, work/far.py | Experiments with the contour bounds |
| work/local0.cpp, work/local.cpp, work/high0.cpp, work/proof.cpp | Early subdivision programs |
| work/med.txt | Intermediate-angle C++ fragment |
| work/full/ | Original binary64 kit and draft |
| outputs/stage1/ | Notation revision, polynomial audit and preliminary paper |
| work/env | Original local build flags with workspace-specific paths. Use the parent README for installation. |

Some experiments run when imported. Inspect their bounds before running.

## Paper programs

From the parent directory run the following optional replay with Python 3 and a POSIX shell. It compares the generated TeX byte for byte with the current paper without overwriting the historical files.

    sh history/rebuild-paper.sh

The original scripts expect the history directory as their working directory. Use a disposable copy when running them manually, as some write at fixed paths.

- work/paper1.py and work/stage1code.py produced the stage 1 draft and updated notation.
- work/build.py and work/polish.py use the initial manuscript and work/expand to assemble the intermediate revision. The saved revision is the input to the final layout.
- work/journal.py uses the revision, journal-head.tex, journal-intro.tex and the supplied example. work/detail.py refines the typesetting. The added byline.py saves the final author edit. The new rebuild-paper.sh runs these final steps.
- clarifications.py updates the degree and strict positivity statements, the low-degree argument, the phase notation and the central binomial estimate. It runs after byline.py.
- table2.py shortens the introduction to Table 2 and adjusts its type size to keep it with the surrounding text. It runs after clarifications.py.
- attribution.py applies the author-supplied wording for Remark 1.2 and the disclosure of assistance after table2.py, and adds the Green citation and reference.
- work/look1.py, work/checkpdf.py and work/visual.py inspect the three successive PDFs. They use PyMuPDF and Pillow. Place compiled PDFs in work/tex using the names in the scripts. The file work/tex/test.tex is a typesetting sample.

This archive includes project sources available in the current workspace. It excludes platform utilities, third-party binaries, transient command sessions and earlier cloud-only scratch files.

The work/ scripts preserve intermediate historical wording. The final attribution.py step applies the current manuscript wording; earlier stages are not current disclosures.
