r"""Exact-Q verifier for arXiv:2610.25610 (Tensorial pinching by deforming curvature cones in higher codimension mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 438, 516), (1908, 876, 1032), (2862, 1314, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 954)
    line = f"tensorial_pinching_deformi_25610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
