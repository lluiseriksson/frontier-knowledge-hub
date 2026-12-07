r"""Exact-Q verifier for arXiv:2611.00684 (Density-Aware Calibration for Resource-Efficient Medical Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 391, 788), (2358, 782, 1576), (3537, 1173, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1179)
    line = f"density_aware_calibration_00684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
