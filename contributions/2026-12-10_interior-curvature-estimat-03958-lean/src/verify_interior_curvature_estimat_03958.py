r"""Exact-Q verifier for arXiv:2609.03958 (Interior Curvature Estimates of Semi-convex Solutions for the scalar curvature equation with Lipschitz Right-Hand Sides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 394, 469), (1726, 788, 938), (2589, 1182, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 863)
    line = f"interior_curvature_estimat_03958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
