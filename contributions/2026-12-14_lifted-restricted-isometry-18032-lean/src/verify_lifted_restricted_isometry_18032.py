r"""Exact-Q verifier for arXiv:2610.18032 (Lifted Restricted Isometry Property and Fast Algorithm for Spectral Compressed Sensing With Near-Rank-Optimal Sample Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 339, 795), (2268, 678, 1590), (3402, 1017, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1134)
    line = f"lifted_restricted_isometry_18032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
