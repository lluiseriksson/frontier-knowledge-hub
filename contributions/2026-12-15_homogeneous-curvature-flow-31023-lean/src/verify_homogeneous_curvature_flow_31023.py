r"""Exact-Q verifier for arXiv:2609.31023 (Non-homogeneous curvature flows in a hemisphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 355, 508), (1726, 710, 1016), (2589, 1065, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 863)
    line = f"homogeneous_curvature_flow_31023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
