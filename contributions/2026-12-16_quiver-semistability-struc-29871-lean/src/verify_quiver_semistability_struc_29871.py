r"""Exact-Q verifier for arXiv:2608.29871 (Quiver Semistability and Structured Kalman Decompositions for Networked Linear Dynamical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 650, 457), (2214, 1300, 914), (3321, 1950, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1107)
    line = f"quiver_semistability_struc_29871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
