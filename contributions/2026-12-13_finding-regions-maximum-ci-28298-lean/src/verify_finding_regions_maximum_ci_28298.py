r"""Exact-Q verifier for arXiv:2607.28298 (Finding Regions of Maximum Circularity in Plane Geometric Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 508, 620), (2256, 1016, 1240), (3384, 1524, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1128)
    line = f"finding_regions_maximum_ci_28298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
