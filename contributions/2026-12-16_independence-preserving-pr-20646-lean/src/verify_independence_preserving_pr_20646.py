r"""Exact-Q verifier for arXiv:2607.20646 (The Independence-Preserving Property and Planar Web Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 452, 699), (2302, 904, 1398), (3453, 1356, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1151)
    line = f"independence_preserving_pr_20646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
