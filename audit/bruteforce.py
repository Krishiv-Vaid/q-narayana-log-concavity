#!/usr/bin/env python3
"""Independent coefficient audit. Install python-flint and run with no arguments
for the two paper ranges, or use --all 1 60 and/or --analytic 66 105.
Range endpoints are inclusive. Failures go to stdout and cause exit status 1.
"""
import argparse
from functools import lru_cache
from flint import fmpz_poly


def exact(a, b):
    quotient, remainder = divmod(a, b)
    if remainder != 0:
        raise ArithmeticError("nonzero polynomial remainder")
    return quotient


def audit(kind, lo, hi):
    factorial = [fmpz_poly([1])]
    cases = failures = expected = 0
    for n in range(lo, hi + 1):
        while len(factorial) <= 2 * n:
            j = len(factorial)
            factorial.append(factorial[-1] * fmpz_poly([1] * j))

        @lru_cache(None)
        def gaussian(j, i):
            return exact(factorial[j], factorial[i] * factorial[j-i])

        # Count the requested triples separately, with no symmetry in (a).
        if kind == "all":
            expected += n * (n-1) // 2
        elif n >= 66:
            expected += (n-64)**2 // 4
        for m in range(n + 1):
            r = n - m
            low, high = (1, r-1) if kind == "all" else (33, r//2)
            if low > high:
                continue
            try:
                central = gaussian(2*m, m)
                denominator = gaussian(n, m)

                def narayana(j):
                    a = central * gaussian(n, j) * gaussian(n, j+m)
                    return exact(a, denominator)

                left, middle = narayana(low-1), narayana(low)
                for k in range(low, high+1):
                    right = narayana(k+1)
                    difference = middle * middle - left * right
                    cases += 1
                    for degree, value in enumerate(difference.coeffs()):
                        if value < 0:
                            failures += 1
                            print(f"FAIL {kind} {n=} {m=} {k=} {degree=} {value=}",
                                  flush=True)
                            break
                    left, middle = middle, right
            except ArithmeticError as error:
                raise ArithmeticError(f"{kind} {n=} {m=}: {error}") from error
        gaussian.cache_clear()
    if cases != expected:
        raise RuntimeError(f"wrong coverage: {cases=} {expected=}")
    print(f"{kind} n={lo}..{hi} {cases=} {failures=}", flush=True)
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("all", "analytic"):
        parser.add_argument("--" + name, nargs=2, type=int, metavar=("LO", "HI"))
    args = parser.parse_args()
    jobs = [(kind, interval) for kind, interval in vars(args).items() if interval]
    if not jobs:
        jobs = [("all", (1, 60)), ("analytic", (66, 105))]
    if any(lo < 1 or hi < lo for _, (lo, hi) in jobs):
        parser.error("ranges must satisfy 1 <= LO <= HI")
    return int(sum(audit(kind, *bounds) for kind, bounds in jobs) > 0)


if __name__ == "__main__":
    raise SystemExit(main())
