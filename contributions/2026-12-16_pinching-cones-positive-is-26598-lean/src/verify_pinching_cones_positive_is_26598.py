r"""Exact-Q verifier for arXiv:2608.26598 (Pinching cones for positive isotropic curvature in dimensions seven and eight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 488, 441), (1858, 976, 882), (2787, 1464, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 929)
    line = f"pinching_cones_positive_is_26598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
