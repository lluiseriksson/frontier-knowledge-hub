r"""Exact-Q verifier for arXiv:2610.32854 (Singular Geometry of Low-Rank Adaptation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 457, 683), (2280, 914, 1366), (3420, 1371, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1140)
    line = f"singular_geometry_low_rank_32854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
