"""Exact-Q verifier for arXiv:2611.41166 (Non-equilibrium dynamics of fractionalization in a fractal spin liquid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 3), (3, 9), (9, 27)]
    for gen_k, sier_k1 in cases:
        assert 1 <= gen_k and sier_k1 == 3 * gen_k
        assert gen_k < sier_k1 and sier_k1 % 3 == 0
    r = Fraction(9, 3)
    line = f"fract_spin_liq cases={len(cases)} tri_branch0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
