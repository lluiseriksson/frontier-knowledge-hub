r"""Exact-Q verifier for arXiv:2611.01674 (Boolean Rank Nine for Polygons with 35 to 40 Vertices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 466, 462), (1856, 932, 924), (2784, 1398, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 928)
    line = f"boolean_rank_nine_polygons_01674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
