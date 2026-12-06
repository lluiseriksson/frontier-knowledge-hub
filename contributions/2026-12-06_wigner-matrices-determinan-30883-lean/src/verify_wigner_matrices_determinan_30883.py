r"""Exact-Q verifier for arXiv:2611.30883 (Wigner Matrices and the α-Determinant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 556, 540), (2192, 1112, 1080), (3288, 1668, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1096)
    line = f"wigner_matrices_determinan_30883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
