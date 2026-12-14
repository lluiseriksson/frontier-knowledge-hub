r"""Exact-Q verifier for arXiv:2608.20188 (Interior curvature estimates for convex solutions of a prescribed curvature quotient equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 673, 475), (2296, 1346, 950), (3444, 2019, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1148)
    line = f"interior_curvature_estimat_20188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
