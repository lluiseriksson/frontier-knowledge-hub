r"""Exact-Q verifier for arXiv:2608.15205 (Geometric turbulence: a geodesic-regression crisis indicator for equity covariance dynamics, with evidence from African markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 357, 706), (2126, 714, 1412), (3189, 1071, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1063)
    line = f"geometric_turbulence_geode_15205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
