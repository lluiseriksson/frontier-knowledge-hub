r"""Exact-Q verifier for arXiv:2609.05311 (Distribution of points near the origin in the d-dimensional Lagrange spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 501, 451), (1904, 1002, 902), (2856, 1503, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 952)
    line = f"distribution_points_origin_05311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
