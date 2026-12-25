# Coefficientwise log-concavity of the q-m-Narayana numbers

Research draft by Krishiv Vaid. The archive contains the current University of Waterloo manuscript and source code. The proof is computer-assisted and relies essentially on Qin's Theorem 1.1. It has not undergone independent human verification or formalization.

Author: Krishiv Vaid — University of Waterloo

ORCID: https://orcid.org/0009-0008-0402-5703

Research status: Preprint; not peer-reviewed.

Citation: Please cite the accompanying manuscript using its archived DOI once available.

Numerical verification has not been rerun on this staged copy.

## Source history

See history/README.md for an index of older programs, manuscript generators and supporting inputs. To verify reconstruction of the LaTeX, run sh history/rebuild-paper.sh.

## Manuscript

Read narayana-paper.pdf or build narayana-paper.tex with Tectonic. All figures, tables and references are embedded in the source.

    tectonic narayana-paper.tex

The source uses the article class, geometry, amsmath, amsthm, amssymb, booktabs, xcolor, TikZ, microtype, fancyhdr and hyperref. With XeLaTeX, run at least twice and check the log for unresolved references.

## Reproduce Table 3

Use a POSIX shell, a C++17 compiler supporting __int128 and checked overflow builtins, and FLINT 3 with Arb support, GMP and MPFR, including the development headers. The recorded build used FLINT 3.6.0 on macOS 26.5.2 arm64 with Apple Clang 21.0.0. It used three simultaneous angle workers and six integer workers. The setup here linked a local FLINT 3.6.0 library and matching version headers by setting CPPFLAGS and FLINT_LIBS.

    JOBS=3 sh run.sh > rerun.log 2>&1
    cat rerun.log

The script builds in a temporary directory. It exits nonzero on failure. Check for the final total-time line. It uses pkg-config when available. Set CXX, CPPFLAGS, LDFLAGS and FLINT_LIBS for a custom installation. For example, in a shell with Homebrew dependencies installed, use

    export CPPFLAGS="-I$(brew --prefix flint)/include -I$(brew --prefix gmp)/include -I$(brew --prefix mpfr)/include"
    export FLINT_LIBS="-L$(brew --prefix flint)/lib -L$(brew --prefix gmp)/lib -L$(brew --prefix mpfr)/lib -lflint -lmpfr -lgmp"
    JOBS=3 sh run.sh

The supplied run.log records 339 wall seconds including compilation and excluding optional checks. Concurrent work affected this measurement. Use JOBS=1 to reduce peak memory for the numerical programs. To test higher precision append -DBALL_BITS=128 to CPPFLAGS. The default is 64 bits. A changed precision can change subdivision counts.

| Source | What to inspect | Paper |
| --- | --- | --- |
| ball.hpp | Integer inputs, real ball operations, strict comparisons | §9.1 |
| integrate.cpp | Endpoint choices for the three sums | §4.3 |
| local.cpp | Cell bounds, windows, clipped prefixes, alternatives | §6 |
| proof.cpp | Sine lobes, integral bounds, domains and cutoffs | §§7.1–7.2 |
| verify_layers.cpp | Gaussian products, signed differences, periods, overflow checks | Appendix A.4 |

The main computations are independent of the saved logs. Real numerical comparisons use Arb. An inconclusive comparison cannot accept a box. The angular bands and the layer indices can be processed in different orders. Visit counts are cumulative within each numerical program. The integration log encloses rectangle sums. The analytic tail beyond 15 is bounded separately.

## Exact checks and scalar regressions

Use Python with python-flint. Version 0.9.0 was used here.

    python3 -m pip install python-flint==0.9.0
    python3 audit/bruteforce.py
    python3 audit/constants.py

The first script accepts either or both inclusive ranges.

    python3 audit/bruteforce.py --all 1 60 --analytic 66 105

The default checks include all 35,990 triples in the first range and 5,950 representatives with 33 <= k <= r-k in the second. See brute.log. Each quotient is checked for a zero remainder. The script reports the triple and first negative degree for each failure. The second script checks scalar inequalities at 160 bits, the corrected central variance by exact Gaussian coefficients for m=1 through 40, and the number of certificate parameters for H=64 and 80. See logs/constants.log. These checks do not establish the infinite statement.

## Optional algebraic extension

The default verifier accepts a single integer H between 1 and 64 and defaults to 64. A wide build accepts 1 through 100. It represents signed 256-bit coefficients by two unsigned 128-bit limbs with carry, borrow and checked signed overflow. Run from the archive root.

    c++ -std=c++17 -O3 -pthread -DWIDE verify_layers.cpp -o layers
    ./layers 80

This returned 1,791,740 certificates through h=80. See logs/layers80.log. To explore further use the same wide build.

    ./layers 100

No claim is made for 81 through 100. A nonzero exit requires investigation. Overflow, a failed sufficient certificate and a counterexample to (A4) are distinct. Testing through any finite H cannot prove the proposed all-layer conjecture.

## Historical comparison

    sh audit/binary64/run.sh

The earlier binary64 source and run.log are archived in that directory. They share the subdivision algorithm. Only the ball computation and the checked integer proof through 64 are used for Table 3.

## Review and release

The corrected value in §7.3 is V_B(0)=(2m+1)a²/12 for one central Gaussian. Section 8 uses twice that value. The journal reference for the original conjecture is given at the end of the paper. Equation numbers for that reference use the arXiv version.

The current paper includes the author's affiliation and contact email. No publication or independent review is implied.

## Integrity

Before editing the files run the following command.

    shasum -a 256 -c SHA256SUMS

The checksum file covers the distributed files except itself. Compilers, FLINT, GMP, MPFR, Python packages and the TeX engine are external dependencies.
