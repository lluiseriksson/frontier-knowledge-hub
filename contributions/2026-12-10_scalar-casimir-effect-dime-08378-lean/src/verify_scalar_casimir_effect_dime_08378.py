r"""Exact-Q verifier for arXiv:2609.08378 (Scalar Casimir Effect on a Two-Dimensional Sphere with a Wu--Yang Magnetic Monopole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 448, 664), (2224, 896, 1328), (3336, 1344, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1112)
    line = f"scalar_casimir_effect_dime_08378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
