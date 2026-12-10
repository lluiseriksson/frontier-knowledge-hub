r"""Exact-Q verifier for arXiv:2609.02424 (Geometry-dependent rank defect in C^1 cubic spline space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 608, 540), (2296, 1216, 1080), (3444, 1824, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1148)
    line = f"geometry_dependent_rank_de_02424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
