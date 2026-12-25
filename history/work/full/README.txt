Coefficientwise log-concavity of the q-m-Narayana numbers
Computer-assisted proof draft

Read Proof.md with a Markdown viewer supporting LaTeX mathematics.

To reproduce the checks on an IEEE binary64 system with Clang or GCC,
open a terminal in this directory and run

    sh run.sh

The script compiles all four checks into a temporary directory and removes
the temporary executables when it exits. No external packages are needed.
The CXX environment variable may specify the compiler executable.

integrate.cpp    Endpoint bounds used in Section 3.
local.cpp        Local inequalities, Section 5.
proof.cpp        Intermediate and outer angle inequalities, Section 6.
elementary.hpp   Series used in the three real arithmetic checks.
verify_layers.cpp   Integer certificates for the Appendix.

Section 8 reports the reference outputs. A failure or overflow stops the run.
The code verifies auxiliary inequalities. The mathematical reduction and
error estimates in Proof.md are also required to support the conclusion.
Independent checking is welcome.
