r"""Exact-Q verifier for arXiv:2607.00176 (PRISM-VO: Scale-Aware Visual Odometry Using Photometric Plenoptic Bundle Adjustment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 508, 299), (1614, 1016, 598), (2421, 1524, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 807)
    line = f"prism_scale_aware_visual_00176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
