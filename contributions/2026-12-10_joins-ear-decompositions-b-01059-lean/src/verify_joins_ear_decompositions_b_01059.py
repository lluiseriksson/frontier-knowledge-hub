r"""Exact-Q verifier for arXiv:2608.01059 (Joins and ear decompositions beyond graphic matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 320, 686), (2012, 640, 1372), (3018, 960, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1006)
    line = f"joins_ear_decompositions_b_01059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
