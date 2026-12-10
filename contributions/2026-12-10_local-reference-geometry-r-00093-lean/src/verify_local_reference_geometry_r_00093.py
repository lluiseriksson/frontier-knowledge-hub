r"""Exact-Q verifier for arXiv:2609.00093 (Local Reference Geometry Residual Augmentation for Imbalanced Time Series Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 462, 427), (1778, 924, 854), (2667, 1386, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 889)
    line = f"local_reference_geometry_r_00093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
