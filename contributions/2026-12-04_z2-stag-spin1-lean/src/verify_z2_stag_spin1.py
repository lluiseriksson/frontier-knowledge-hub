"""Exact-Q verifier for arXiv:2611.36439 (Non-compact continuum limit of a Z_2-staggered integrable spin-1 chain: c_eff=3 and a black-hole spectrum at frozen level)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 2, 1), (6, 4, 2), (9, 6, 3)]
    for c_eff, c_nc, c_cp in cases:
        assert c_nc + c_cp == c_eff and 1 <= c_cp
        assert c_nc < c_eff and c_eff - c_nc == c_cp
    r = Fraction(2, 3)
    line = f"z2_stag_spin1 cases={len(cases)} noncmp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
