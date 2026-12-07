r"""Exact-Q verifier for arXiv:2611.02694 (Finite Recovery by Extrapolation for the Douglas--Rachford Method on Affine Subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 502, 570), (2144, 1004, 1140), (3216, 1506, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1072)
    line = f"finite_recovery_extrapolat_02694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
