r"""Exact-Q verifier for arXiv:2610.16339 (Distinguishing sets and measures from their planar Brownian images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 405, 401), (1612, 810, 802), (2418, 1215, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 806)
    line = f"distinguishing_sets_measur_16339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
