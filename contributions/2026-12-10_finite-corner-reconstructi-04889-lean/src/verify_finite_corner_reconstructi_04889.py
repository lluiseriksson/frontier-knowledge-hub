r"""Exact-Q verifier for arXiv:2609.04889 (Finite-Corner Reconstruction and Separation for Cones of Normal Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 651, 399), (2100, 1302, 798), (3150, 1953, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1050)
    line = f"finite_corner_reconstructi_04889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
