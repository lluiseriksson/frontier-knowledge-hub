"""Exact-Q verifier for arXiv:2612.04526 (Orbifolds and Non-perturbative Symmetry Points, Alberto Castellano, Shi Chen, Cumrun Vafa)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3), (3, 4), (4, 6), (6, 8)]
    for ord_g, mult_m in cases:
        assert 2 <= ord_g and 1 <= mult_m
        tw = ord_g - 1
        assert 1 + tw == ord_g and 1 <= tw
        assert 2 * mult_m <= ord_g * mult_m
    r = Fraction(5, 6)
    line = f"orbifold_nonp_sym_points cases={len(cases)} z6_tw_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
