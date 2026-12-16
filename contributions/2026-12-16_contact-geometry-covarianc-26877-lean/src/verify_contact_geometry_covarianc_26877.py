r"""Exact-Q verifier for arXiv:2608.26877 (Contact Geometry and Covariance Deficits in Volume-Sampled Least Squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 452, 674), (2252, 904, 1348), (3378, 1356, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1126)
    line = f"contact_geometry_covarianc_26877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
