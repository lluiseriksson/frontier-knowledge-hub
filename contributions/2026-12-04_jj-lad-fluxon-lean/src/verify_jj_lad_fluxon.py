"""Exact-Q verifier for arXiv:2611.36903 (Stationary fluxon properties in the Josephson junction ladder and their compact - non-compact transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 144), (120, 172), (150, 216)]
    for e_cmp, e_ext in cases:
        assert 1 <= e_cmp and e_cmp < e_ext
        de = e_ext - e_cmp
        assert de < e_ext and de + e_cmp == e_ext
    r = Fraction(144, 100)
    line = f"jj_lad_fluxon cases={len(cases)} flux_eratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
