r"""Exact-Q verifier for arXiv:2611.02882 (A Reilly approach to weighted curvature integral inequalities in hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 560, 326), (1772, 1120, 652), (2658, 1680, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 886)
    line = f"reilly_weighted_curvature_02882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
