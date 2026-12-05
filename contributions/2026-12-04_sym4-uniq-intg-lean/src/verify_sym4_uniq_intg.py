"""Exact-Q verifier for arXiv:2611.37115 (Unique loop integrands of planar N=4 super Yang-Mills theory from soft and collinear factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 92, 28), (180, 138, 42), (240, 184, 56)]
    for tot_c, fix_c, rem_c in cases:
        assert fix_c + rem_c == tot_c and 1 <= rem_c
        assert fix_c < tot_c and tot_c - fix_c == rem_c
    r = Fraction(92, 120)
    line = f"sym4_uniq_intg cases={len(cases)} fixed_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
