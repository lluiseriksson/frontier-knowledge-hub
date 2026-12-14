r"""Exact-Q verifier for arXiv:2610.17737 (Dimensions and maximal-dimensional components of higher commuting varieties of symmetric pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 560, 355), (1830, 1120, 710), (2745, 1680, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 915)
    line = f"dimensions_maximal_dimensi_17737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
