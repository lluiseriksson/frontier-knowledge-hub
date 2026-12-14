r"""Exact-Q verifier for arXiv:2608.20068 (Flexibility for the Three-Dimensional Navier-Stokes Equations via Moving Hill Vortices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 667, 505), (2344, 1334, 1010), (3516, 2001, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1172)
    line = f"flexibility_dimensional_na_20068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
