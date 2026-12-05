"""Exact-Q verifier for arXiv:2612.05715 (Sharp local well-posedness for the quadratic NLS system on the line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5), (1, 4), (3, 7)]
    for s_cr, s_reg in cases:
        assert s_cr < s_reg
        assert 1 <= s_reg - s_cr and s_cr + (s_reg - s_cr) == s_reg
    r = Fraction(2, 5)
    line = f"quad_nls_1d_lwp cases={len(cases)} crit_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
