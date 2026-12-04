"""Exact-Q verifier for arXiv:2612.01609 (PRISM stated vs revealed preference personalization lift)."""
import hashlib
from fractions import Fraction

def main():
    # True revealed score y=8, population default d=5, stated prediction p=7 -> personalization beats default
    y, d, p = Fraction(8, 1), Fraction(5, 1), Fraction(7, 1)
    diff = (y - p) ** 2 - (y - d) ** 2
    assert diff == (d - p) * (2 * y - p - d) == Fraction(-8, 1) < 0
    # When stated prediction overshoots (p=12), default beats stated!
    p_bad = Fraction(12, 1)
    assert (y - p_bad) ** 2 > (y - d) ** 2
    line = f"good_diff={diff} bad_err={(y-p_bad)**2} def_err={(y-d)**2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
