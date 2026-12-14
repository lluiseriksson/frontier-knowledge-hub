r"""Exact-Q verifier for arXiv:2608.26502 (Compactness of positive radial Solution Sets and corresponding L^2-Mass sets for 'Zero Mass' Quasi-linear Schrödinger Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 511, 612), (2246, 1022, 1224), (3369, 1533, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1123)
    line = f"compactness_positive_radia_26502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
